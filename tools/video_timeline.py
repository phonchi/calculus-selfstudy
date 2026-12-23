#!/usr/bin/env python3
"""Align sampled lecture video frames with rendered slide pages."""
import argparse
import json
import math
import os
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import av
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
cv2.setNumThreads(1)


def slide_crop(image):
    """Locate the centered 4:3 slide using the vertical gray margins."""
    h, w = image.shape[:2]
    width = round(h * 4 / 3)
    if width >= w:
        return image
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    profile = np.median(gray[h // 5:4 * h // 5], axis=0)
    center = (w - width) // 2
    radius = max(3, round(w * .025))
    left = max(1, center - radius)
    right = min(w - width - 1, center + radius)
    contrast = profile[1:] - profile[:-1]
    candidates = np.arange(left, right + 1)
    quality = contrast[candidates - 1] - contrast[candidates + width - 1]
    x = int(candidates[np.argmax(quality)])
    if quality.max() < 15:
        x = center
    return image[:, x:x + width]


def features(rgb):
    rgb = cv2.resize(rgb, (404, 303), interpolation=cv2.INTER_AREA)
    r, g, b = rgb.astype(np.int16).transpose(2, 0, 1)
    red = (r > g + 12) & (r > b + 12)
    red = cv2.dilate(red.astype(np.uint8), np.ones((7, 7), np.uint8))
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    # Remove thin handwriting by disregarding its local neighborhood.
    detail = gray - cv2.GaussianBlur(gray, (0, 0), 2)
    energy = np.abs(detail)
    energy[red != 0] = 0
    energy = cv2.resize(energy[:282], (202, 141), interpolation=cv2.INTER_AREA)
    energy = np.clip(energy / 22, 0, 1)
    # The upper title and colored theorem/example headers are informative.
    weight = np.ones_like(energy)
    weight[:35] = 1.5
    color = (g > r + 25) | (b > r + 25)
    weight += .5 * cv2.resize(color[:282].astype(np.float32), (202, 141))
    energy *= weight
    energy[:, :2] = energy[:, -2:] = energy[:2] = 0
    footer = gray[292:303, 365:403]
    footer = footer - cv2.GaussianBlur(footer, (0, 0), 1.5)
    chapter = gray[291:303, 130:275]
    chapter = chapter - cv2.GaussianBlur(chapter, (0, 0), 1.5)
    return energy, footer, chapter


class Matcher:
    def __init__(self, paths):
        self.pages = np.array([int(re.search(r'p-(\d+)\.png$', str(p))[1]) for p in paths])
        pairs = [features(cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2RGB)) for p in paths]
        self.refs = np.stack([p[0].ravel() for p in pairs])
        self.near = np.stack([cv2.dilate(p[0], np.ones((3, 3), np.uint8)).ravel() for p in pairs])
        self.mass = self.refs.sum(axis=1)
        self.footers = np.stack([p[1] for p in pairs])
        self.chapter = np.median(np.stack([p[2] for p in pairs]), axis=0)

    def match(self, rgb):
        energy, footer, chapter = features(slide_crop(rgb))
        flat = energy.ravel()
        mass = flat.sum()
        near = cv2.dilate(energy, np.ones((3, 3), np.uint8)).ravel()
        # Asymmetric overlap allows incremental reveals of a slide.
        precision = (0.5 * np.minimum(self.near, flat).sum(axis=1)
                     + 0.5 * np.minimum(self.refs, flat).sum(axis=1)) / max(mass, 1)
        recall = np.minimum(self.refs, near).sum(axis=1) / np.maximum(self.mass, 1)
        content = .78 * precision + .22 * recall
        # The middle footer carries the chapter label. Reject other decks
        # and off-slide views unless the content match is exceptionally strong.
        a = chapter[2:10, 3:-3]
        chapter_corr = 0.0
        for dy in (-1, 0, 1):
            for dx in (-2, -1, 0, 1, 2):
                b = self.chapter[2+dy:10+dy, 3+dx:142+dx]
                corr = (a*b).sum() / max(1, np.sqrt((a*a).sum() * (b*b).sum()))
                chapter_corr = max(chapter_corr, corr)
        if np.std(self.chapter) > 2 and chapter_corr < .25 and content.max() < .985:
            return None, 0.0
        # Footer is a weak tie-breaker, including for near-identical blank slides.
        footer_scores = np.zeros(len(self.pages), dtype=np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                a = footer[2:9, 2:22]
                b = self.footers[:, 2+dy:9+dy, 2+dx:22+dx]
                corr = (b * a).sum(axis=(1, 2)) / np.maximum(
                    np.sqrt((b*b).sum(axis=(1, 2)) * (a*a).sum()), 1)
                footer_scores = np.maximum(footer_scores, corr)
        combined = content + .25 * footer_scores
        footer_best = int(np.argmax(footer_scores))
        best = int(np.argmax(combined))
        other = np.max(np.delete(combined, best)) if len(combined) > 1 else 0
        gap = combined[best] - other
        if mass < 500:
            best = footer_best
            others = np.delete(footer_scores, best)
            if (self.mass[best] < 150 and footer_scores[best] > .7
                    and (not len(others) or footer_scores[best] - max(others) > .01)):
                return int(self.pages[best]), float(footer_scores[best])
            return None, 0.0
        # Sparse reveals can match unrelated text blocks. A clearly readable
        # footer resolves such cases only when its candidate also matches.
        footer_gap = footer_scores[footer_best] - footer_scores[best]
        if (content[best] < .86 and footer_gap > .18
                and footer_scores[footer_best] > .8
                and content[footer_best] >= content[best] - .12
                and precision[footer_best] >= .48):
            return int(self.pages[footer_best]), float(content[footer_best])
        if precision[best] < .48 or content[best] < .48 or gap < .012:
            return None, float(content[best])
        return int(self.pages[best]), float(min(1, content[best]))


def sample(job):
    video, paths, times = job
    matcher = Matcher(paths)
    results = []
    with av.open(str(video)) as container:
        stream = container.streams.video[0]
        stream.codec_context.thread_count = 1
        for t in times:
            container.seek(int(t / stream.time_base), stream=stream)
            for frame in container.decode(stream):
                if frame.time >= t - .05:
                    results.append((t, *matcher.match(frame.to_ndarray(format='rgb24'))))
                    break
            else:
                results.append((t, None, 0.0))
    return results


def parallel_sample(pool, video, paths, times):
    chunks = np.array_split(times, min(8, len(times)))
    jobs = [(video, paths, chunk.tolist()) for chunk in chunks]
    return [row for chunk in pool.map(sample, jobs) for row in chunk]


def smooth(rows):
    labels = [r[1] for r in rows]
    for i in range(1, len(rows)-1):
        if labels[i-1] == labels[i+1] and labels[i] != labels[i-1]:
            rows[i] = (rows[i][0], labels[i-1], min(rows[i-1][2], rows[i+1][2]))
        elif labels[i] not in (labels[i-1], labels[i+1]):
            rows[i] = (rows[i][0], None, 0.0)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video_id')
    parser.add_argument('deck')
    parser.add_argument('--from', dest='first_page', type=int, default=1)
    parser.add_argument('--to', dest='last_page', type=int, default=100000)
    parser.add_argument('--step', type=int, default=5)
    parser.add_argument('--tag', default='')
    args = parser.parse_args()
    if args.step < 1:
        parser.error('--step must be positive')
    video = ROOT / 'sources/video' / f'{args.video_id}.v.mp4'
    paths = sorted(p for p in (ROOT / 'sources/png' / args.deck).glob('p-*.png')
                   if re.fullmatch(r'p-\d+\.png', p.name)
                   and args.first_page <= int(p.stem[2:]) <= args.last_page)
    if not paths:
        parser.error('no candidate slide pages')
    with av.open(str(video)) as container:
        duration = math.ceil(container.duration / av.time_base)
    times = list(range(0, duration, args.step))
    with ProcessPoolExecutor(max_workers=min(7, os.cpu_count() or 1)) as pool:
        rows = smooth(parallel_sample(pool, video, paths, times))
        boundaries = [i for i in range(1, len(rows)) if rows[i][1] != rows[i-1][1]]
        refine = sorted({t for i in boundaries for t in range(rows[i-1][0]+1, rows[i][0])})
        detailed = dict((t, p) for t, p, _ in parallel_sample(pool, video, paths, refine)) if refine else {}
    segments = []
    for t, page, score in rows:
        if not segments or segments[-1]['page'] != page:
            start = t
            if segments:
                # Earliest second of a consecutive run leading to the new label.
                while start > t - args.step + 1 and detailed.get(start-1, object()) == page:
                    start -= 1
                segments[-1]['end'] = start
            segments.append(dict(page=page, start=start, end=duration, score=score, samples=1))
        else:
            seg = segments[-1]
            seg['score'] += score
            seg['samples'] += 1
    first = {}
    for seg in segments:
        seg['score'] = round(seg['score'] / seg.pop('samples'), 3)
        if seg['page'] is not None:
            first.setdefault(str(seg['page']), seg['start'])
    output = ROOT / 'data/timeline' / f'{args.video_id}{args.tag}.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(dict(video=args.video_id, deck=args.deck, step=args.step,
                                      segments=segments, first=first), indent=2) + '\n')
    print(output)


if __name__ == '__main__':
    main()
