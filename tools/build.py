#!/usr/bin/env python3
"""content/*.md -> *.html　　.venv/bin/python tools/build.py [頁名 ...]
語法見 tools/AUTHORING.md。講義例題、考古題、影片一律用清冊編號引用；清冊查不到就建置失敗。"""
import html, json, pathlib, re, sys
from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin

ROOT = pathlib.Path(__file__).resolve().parent.parent; T = ROOT/'tools'; D = ROOT/'data'
load = lambda p, d: json.loads(p.read_text()) if p.exists() else d
SITE = json.loads((T/'pages.json').read_text()); PAGES = SITE['pages']; DONE = load(ROOT/'tools/published.json', [])   # 已審過、可公開連結的頁
ORDER = ['index'] + [p for g in SITE['groups'] for p in g['pages']]
DECKS = load(D/'decks.json', {}); EXAMS = {x['id']: x for x in load(D/'exams.json', [])}
VIDEOS = load(D/'videos.json', {}); CODES = load(D/'timecodes.json', {})
SEEN = set(load(D/'videos_checked.json', []))   # 影格看過的影片；其餘只嵌入，不放起點與例題時間點
VIDEOS = {k: [v if v['id'] in SEEN else {**v, 'start': 0, 'untimed': True} for v in x] for k, x in VIDEOS.items()}
CODES = {k: [c for c in x if c[0] in SEEN] for k, x in CODES.items()}
INV = {}
for f in (D/'examples').glob('*.json'):
    for x in json.loads(f.read_text()): INV.setdefault((f.stem, x['kind'], x['sec'], str(x['n'])), x)
esc = lambda s: html.escape(str(s), quote=True)
mmss = lambda t: f'{t//3600}:{t%3600//60:02d}:{t%60:02d}' if t >= 3600 else f'{t//60}:{t%60:02d}'
plain = lambda h: html.unescape(re.sub(r'<[^>]+>', '', h)).strip()

class Page:
    def __init__(s, stem):
        s.stem, s.meta = stem, PAGES[stem]; s.md = (ROOT/f'content/{stem}.md').read_text()
        s.n = dict(quiz=0, widget=0, tabs=0, example=0, exam=0, steps=0); s.toc = []; s.cards = []; s.ids = set(); s.used = []; s.libs = set()
        m = s.m = MarkdownIt('commonmark', {'html': True}).enable('table').use(dollarmath_plugin, allow_space=False, double_inline=True)
        r = m.renderer.rules
        s.disp = False; r['math_inline'] = lambda t, i, *_: '$' + (r'\displaystyle ' if s.disp else '') + esc(t[i].content) + '$'
        r['math_inline_double'] = r['math_block'] = lambda t, i, *_: '<div class="math">$$' + esc(t[i].content.strip()) + '$$</div>'
        r['table_open'] = lambda *_: '<div class="x-scroll" tabindex="0"><table class="cmp-table">'; r['table_close'] = lambda *_: '</table></div>'
        r['link_open'] = lambda t, i, *_: f'<a href="{esc(t[i].attrs["href"])}"' + (' target="_blank" rel="noopener"' if str(t[i].attrs['href']).startswith('http') else '') + '>'
    def die(s, m): raise SystemExit(f'{s.stem}: {m}')
    def il(s, x): return s.m.renderInline(x.strip())
    def render(s, md):
        """切出 ::: 容器（外層用較多冒號即可巢狀），其餘照 Markdown 轉。"""
        L = md.split('\n'); r = ''; buf = []; i = 0
        def flush():
            nonlocal r, buf
            if any(b.strip() for b in buf): r += s.m.render('\n'.join(buf))
            buf = []
        while i < len(L):
            m = re.match(r'^(:{3,})\s*([a-z]+)\s*(.*)$', L[i])
            if not m: buf.append(L[i]); i += 1; continue
            j = i + 1
            while j < len(L) and L[j].strip() != m[1]: j += 1
            if j == len(L): s.die(f'容器沒有關閉：{L[i]}')
            flush(); r += getattr(s, 'c_' + m[2], s.box)(m[2], m[3].strip(), '\n'.join(L[i+1:j])); i = j + 1
        flush(); return r
    # ---- 說明框 ----
    BOX = dict(why=('info-box purple', '為什麼要學'), key=('info-box green', '重點'), warn=('info-box warm', '常見錯誤'), note=('info-box', '說明'),
               recall=('info-box', '先備回顧'), theorem=('thm-box', '定理'), definition=('thm-box def', '定義'), proof=('thm-box proof', '證明'), strategy=('info-box green', '解題策略'))
    def box(s, k, a, b):
        if k not in s.BOX: s.die(f'不認得的容器 :::{k}')
        c, l = s.BOX[k]
        if 'thm-box' in c: return f'<div class="{c}"><div class="thm-label">{l}{" " + s.il(a) if a else ""}</div>{s.render(b)}</div>'
        return f'<div class="{c}"><div class="info-label">{l}</div>' + (f'<p class="box-title">{s.il(a)}</p>' if a else '') + s.render(b) + '</div>'
    def fold(s, cls, tag, a, b, hint=''): return f'<details class="reveal {cls}"><summary><span class="rv-tag">{tag}</span><span class="rv-t">{s.il(a)}</span>{hint}</summary><div class="rv-body">{s.render(b)}</div></details>'
    def c_predict(s, k, a, b): return s.fold('predict', '先猜猜看', a, b, '<span class="rv-hint">先想好答案再打開</span>')
    def c_supp(s, k, a, b): return s.fold('supp', '講義補充', a, b)
    def c_qa(s, k, a, b): return s.fold('qa', '問答', a, b)
    def big(s, f, x):
        s.disp = True; h = f(x); s.disp = False; return h
    # ---- 解題步驟 ----
    def steps(s, b):
        out, items = '', []
        def close():
            nonlocal out, items
            if items: s.n['steps'] += len(items); out += '<ol class="steps">' + ''.join(items) + '</ol>'; items = []
        cur = []
        for l in b.split('\n') + ['- ']:
            if l.startswith('- '):
                if cur:
                    t, d, why = ' '.join(cur)[2:].partition(' :: ')
                    if not why.strip(): s.die(f'步驟缺理由（用 " :: " 接理由）：{t[:80]}')
                    items.append(f'<li class="step"><div class="st-do">{s.big(s.il, t)}</div><div class="st-why">{s.il(why)}</div></li>')
                cur = [l] if l != '- ' else []
            elif cur and l.startswith('  '): cur.append(l.strip())
            elif l.strip():
                if cur: s.die(f'步驟清單後要空一行，或續行縮兩格：{l[:60]}')
                close(); out += s.m.render(l)
            elif cur:
                t, d, why = ' '.join(cur)[2:].partition(' :: ')
                if not why.strip(): s.die(f'步驟缺理由：{t[:80]}')
                items.append(f'<li class="step"><div class="st-do">{s.big(s.il, t)}</div><div class="st-why">{s.il(why)}</div></li>'); cur = []
        close(); return out
    TABS = {'解題': 'steps', '步驟': 'steps'}
    def solution(s, b):
        """題目之後用「== 分頁名」分段；「步驟／解題」段用逐步格式。"""
        q, *P = re.split(r'^==\s*(.+?)\s*$', b, flags=re.M); names, bodies = P[::2], P[1::2]
        if not any(n in s.TABS for n in names): s.die(f'缺「== 步驟」：{q.strip()[:60]}')
        if not any('驗算' in n for n in names): s.die(f'缺「== 驗算…」：{q.strip()[:60]}')
        R = []
        for n, x in zip(names, bodies):
            if n in s.TABS: x = '<div class="st-bar"><button type="button" class="btn btn-step" data-st="hide">遮住，自己先算</button><button type="button" class="btn btn-play" data-st="next" hidden>下一步</button><button type="button" class="btn btn-reset" data-st="all" hidden>全部顯示</button><span class="st-count" aria-live="polite"></span></div>' + s.steps(x)
            else: x = s.render(x)
            R.append(x)
        s.n['tabs'] += 1; g = f't{s.n["tabs"]}'
        bar = ''.join(f'<button type="button" role="tab" id="{g}-b{i}" aria-controls="{g}-p{i}" aria-selected="{str(i==0).lower()}" class="ct-btn{" active" if i==0 else ""}">{esc(n)}</button>' for i, n in enumerate(names))
        return s.big(s.render, q), f'<div class="code-tabs" id="{g}"><div class="ct-bar" role="tablist">{bar}</div>' + ''.join(f'<div class="ct-panel{" active" if i==0 else ""}" id="{g}-p{i}" role="tabpanel" aria-labelledby="{g}-b{i}">{x}</div>' for i, x in enumerate(R)) + '</div>'
    def orig(s, t): return f'<details class="orig"><summary>英文原題</summary><div>{s.big(s.m.render, t)}</div></details>'
    def c_example(s, k, a, b):
        """:::example ch1/1.3/6 中文標題 [fold]"""
        m = re.match(r'(\w+)/([\dP.]+)/(\S+)\s+(.*?)(\s+\[fold\])?$', a) or s.die(f'例題標頭格式：:::example ch1/1.3/6 標題 —— {a}')
        key = (m[1], 'example', m[2], m[3]); x = INV.get(key) or s.die(f'清冊沒有這題：{key}'); dk = DECKS[m[1]]
        s.n['example'] += 1; s.used.append(key); q, sol = s.solution(b); year = dk.get('year')
        src = f'<a href="{esc(dk["url"])}#page={x["page"]}" target="_blank" rel="noopener">講義 p.{x["page"]}</a>' if dk.get('url') else f'講義 p.{x["page"]}'
        vid = ''.join(f'<a class="vt" href="https://youtu.be/{v}?t={t}" data-v="{v}" data-t="{t}" target="_blank" rel="noopener">▶ 看老師講這題 {mmss(t)}</a>' for v, t in CODES.get('/'.join((m[1], m[2], m[3])), []))
        head = f'<div class="ex-head"><span class="ex-tag{" past" if year else ""}">講義例題 {esc(m[3])}{"（" + year + "）" if year else ""}</span><h4>{s.il(m[4])}</h4><span class="ex-src">§{m[2]}・{src}</span></div>'
        body = f'<div class="ex-q">{q}{s.orig(x["statement"])}{vid}</div>'
        i = f'ex-{m[1]}-{m[2]}-{m[3]}'.replace('.', '_')
        return f'<div class="example" id="{i}">{head}{body}' + (f'<details class="sol"><summary>看完整解答</summary>{sol}</details>' if m[5] else sol) + '</div>'
    def c_exam(s, k, a, b):
        """:::exam c1-2025-mid-1a（題目取自清冊，內文只寫解答）"""
        i, _, t = a.partition(' '); x = EXAMS.get(i) or s.die(f'考古題清冊沒有 {i}'); s.n['exam'] += 1; s.used.append(('exam', i))
        q, sol = s.solution(b)
        return f'<div class="example exam" id="exam-{i}"><div class="ex-head"><span class="ex-tag exam">考古題</span><h4>{s.il(t) if t else ""}</h4><span class="ex-src">{esc(x["term"])} {esc(x["exam"])} 第 {esc(x["q"])} 題・§{"、".join(x["sec"])}</span></div><div class="ex-q">{s.big(s.m.render, x["statement"])}{q}</div><details class="sol"><summary>看完整解答</summary>{sol}</details></div>'
    # ---- 影片 ----
    def c_video(s, k, a, b):
        L = VIDEOS.get(a, []); h = ''
        if not L: return f'<p class="no-video">§{esc(a)} 沒有課堂錄影，請直接讀本節內容。</p>'
        for v in L:
            st = v.get('start', 0); h += f'<div class="video" data-v="{v["id"]}" data-t="{st}"><button type="button" class="vd-play" aria-label="播放：{esc(v["title"])}"><img loading="lazy" src="https://i.ytimg.com/vi/{v["id"]}/mqdefault.jpg" alt="" width="320" height="180"><span class="vd-ic">▶</span></button><div class="vd-info"><div class="vd-tag">課堂錄影{"・" + v["term"] if v.get("term") else ""}</div><p class="vd-title">{esc(v["title"])}</p><p class="vd-meta">{"" if v.get("untimed") else f"本節從 {mmss(st)} 開始・"}全長 {mmss(v["dur"])}　<a href="https://youtu.be/{v["id"]}?t={st}" target="_blank" rel="noopener">在 YouTube 開啟</a></p></div></div>'
        return h + (s.render(b) if b.strip() else '')
    # ---- 互動、測驗、詞彙卡、速查 ----
    def c_widget(s, k, a, b):
        s.n['widget'] += 1; name, _, title = a.partition(' '); t = (ROOT/f'content/widgets/{name}.html').read_text()
        if re.search(r'\bCG3\.', t): s.libs.add('three')
        if 'Plotly.' in t: s.libs.add('plotly')
        return f'<div class="viz-panel" id="w-{name}"><div class="viz-head"><span class="viz-tag">互動</span><h4>{s.il(title)}</h4></div>{t}<div class="viz-cap">{s.render(b)}</div></div>'
    def c_quiz(s, k, a, b):
        s.n['quiz'] += 1; n = s.n['quiz']; q, *o = re.split(r'^- \[([ xX])\]\s*', b, flags=re.M); O = list(zip(o[::2], o[1::2]))
        if sum(c != ' ' for c, _ in O) != 1 or len(O) < 3: s.die(f'第 {n} 題 quiz 要 3 個以上選項且恰一個 [x]：{q[:60]}')
        h = f'<div class="quiz-box" id="quiz{n}"><div class="quiz-label">QUIZ {n}{"・" + esc(a) if a else ""}</div><div class="quiz-q">{s.render(q)}</div><div class="quiz-options">'
        for i, (c, x) in enumerate(O):
            t, d, fb = ' '.join(x.split()).partition(' :: ')
            if not fb.strip(): s.die(f'第 {n} 題 quiz 選項 {i+1} 沒有 " :: 回饋"')
            h += f'<button type="button" class="quiz-opt" data-correct="{str(c != " ").lower()}"><span class="opt-letter">({"ABCDEF"[i]})</span><span class="opt-text">{s.il(t)}</span></button><template>{s.il(fb)}</template>'
        return h + '</div><div class="quiz-feedback" aria-live="polite"></div></div>'
    def c_cards(s, k, a, b):
        for l in filter(str.strip, b.split('\n')):
            x, d, y = l.lstrip('- ').partition(' :: ')
            if not d: s.die(f'詞彙卡缺 " :: "：{l}')
            s.cards.append((x, y))
        return '<div class="fc-controls"><button type="button" data-fc="shuffle">洗牌</button><button type="button" data-fc="all">全部翻面</button><button type="button" data-fc="none">全部翻回</button></div><div class="fc-grid">' + ''.join(f'<button type="button" class="fc-card" aria-pressed="false"><span class="fc-inner"><span class="fc-face fc-front"><span>{s.il(x)}</span><span class="fc-hint">點一下翻面</span></span><span class="fc-face fc-back" aria-hidden="true"><span>{s.il(y)}</span></span></span></button>' for x, y in s.cards) + '</div>'
    def c_html(s, k, a, b): return b
    # ---- 組頁 ----
    def course_map(s):
        h = ''
        for k, g in enumerate(SITE['groups'], 1):
            c = ''
            for p in g['pages']:
                if p == 'index': continue
                M = PAGES[p]; f = T/f'test-runs/{p}.json'; ok = p in DONE and f.exists()
                r = json.loads(f.read_text()) if ok else {}
                rg, _, tag = M['range'].partition(' '); tag = f'<span class="cm-tag">{esc(tag)}</span>' if tag else ''
                num = f'{r.get("example", 0)} 題講義例題・{r.get("exam", 0)} 題考古題・{r.get("quiz", 0)} 題測驗' if ok else '製作中'
                inner = f'<span class="cm-sec">{esc(rg)}{tag}</span><span class="cm-title">{esc(M["title"])}</span><span class="cm-sub">{esc(M["subtitle"])}</span><span class="cm-num">{num}</span>'
                c += f'<a class="cm-card" href="{p}.html">{inner}</a>' if ok else f'<div class="cm-card off">{inner}</div>'
            h += f'<section id="course{k}"><h2>{esc(g["title"])}</h2><div class="cm-grid">{c}</div></section>'
        return h
    def build(s):
        P = re.split(r'^## +(.+)$', s.md, flags=re.M); lead = re.sub(r'^# .+\n', '', P[0].lstrip()); body = ''; M = s.meta; home = s.stem == 'index'; after = s.course_map() if home else ''
        for h, c in zip(P[1::2], P[2::2]):
            m = re.match(r'(.*?)\s*\{#([\w-]+)(?:\s+(\S+))?\}\s*$', h) or s.die(f'節標題要有 {{#id 節號}}：{h}'); t, i, no = m[1], m[2], m[3] or ''
            if i in s.ids: s.die(f'id 重複 {i}')
            s.ids.add(i); s.toc.append((i, t, no)); badge = '<span class="sec-badge">選讀</span>' if no.endswith('*') else ''; no = no.rstrip('*')
            body += f'<section id="{i}">' + (f'<div class="section-number">{"§ " + esc(no) if no[:1].isdigit() or no[:2] == "P." else esc(no)}</div>' if no else '') + f'<h2>{s.il(t)}{badge}</h2>{s.render(c)}</section>\n'
        idx = ORDER.index(s.stem); pv, nx = (ORDER[idx-1] if idx else None), (ORDER[idx+1] if idx+1 < len(ORDER) else None); live = lambda p: p in DONE
        num = lambda n, no: esc(no.rstrip('*') or f'{n:02d}')
        toc = '' if home else '<nav class="toc" aria-label="本頁目錄"><div class="toc-title">本頁目錄</div><div class="toc-grid">' + ''.join(f'<a href="#{i}"><span class="toc-num">{num(n, no)}</span>{s.il(t)}</a>' for n, (i, t, no) in enumerate(s.toc, 1)) + '</div></nav>'
        side = '' if home else '<nav class="float-nav" id="floatNav" aria-label="章節導覽"><div class="fn-title">章節導覽</div>' + ''.join(f'<a href="#{i}" data-target="{i}"><span class="fn-num">{num(n, no)}</span><span class="fn-name">{s.il(t)}</span></a>' for n, (i, t, no) in enumerate(s.toc, 1)) + '<a href="#top" class="fn-top"><span class="fn-num">↑ 頂端</span></a></nav>'
        cell = lambda p, d, c: f'<a class="{c}" href="{p}.html"><div class="nav-dir">{d}</div><div class="nav-title">{esc(PAGES[p]["title"])}</div></a>' if live(p) and p != 'index' else '<span></span>'
        pager = '' if home else f'<nav class="chapter-nav" aria-label="前後章">{cell(pv, "← 上一頁", "prev")}<a class="home" href="index.html"><div class="nav-title">課程地圖</div></a>{cell(nx, "下一頁 →", "next")}</nav>'
        art = ROOT/f'content/hero/{s.stem}.svg'; tint = M.get('tint', ['#2c3e7a', '#1a6b4a'])
        hero = f'<header class="hero{" has-art" if art.exists() else ""}" id="top" style="--hero-a:{tint[0]};--hero-b:{tint[1]}"><div class="hero-grid"></div><div class="hero-content"><div class="hero-kicker">{esc(M["kicker"])}</div><h1>{M["h1"]}</h1><p class="subtitle">{esc(M["subtitle"])}</p>' + (f'<div class="big-formula">{re.sub(r"\^∞", "<sup>∞</sup>", re.sub(r"_([a-zA-Z0-9])", r"<sub>\1</sub>", esc(M["formula"])))}</div>' if M.get('formula') else '') + f'</div>{art.read_text() if art.exists() else ""}</header>'
        lib = {'three': '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>', 'plotly': '<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>'}
        js = (T/'site.js').read_text() + ((T/'site3d.js').read_text() if 'three' in s.libs else '')
        doc = f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(M["title"])}｜微積分互動自學網站</title><meta name="description" content="{esc(M["subtitle"])}">
<meta property="og:title" content="{esc(M["title"])}"><meta property="og:description" content="{esc(M["subtitle"])}"><meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%232c3e7a'/%3E%3Cpath d='M20 7c-4-1-5 2-5.500 5l-1.500 9c-.5 3-2 5-5 4' stroke='%23f5b041' stroke-width='3' fill='none' stroke-linecap='round'/%3E%3C/svg%3E">
<script>MathJax={{tex:{{inlineMath:[['$','$']],displayMath:[['$$','$$']],processEscapes:true}},options:{{skipHtmlTags:['script','noscript','style','textarea','pre','code','template']}}}};</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js"></script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@400;700;900&family=Noto+Sans+TC:wght@300;400;500;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>{(T/"style_base.css").read_text()}{(T/"style.css").read_text()}</style>{"".join(lib[x] for x in sorted(s.libs))}</head><body><script>{js}</script>
{hero}{side}<main class="container" id="main">{'<div class="study-guide">' + s.render(lead) + '</div>' if lead.strip() and not home else s.render(lead)}{toc}{after}{body}{pager}</main>
<footer>{SITE["footer"]}</footer></body></html>
'''
        (ROOT/f'{s.stem}.html').write_text(re.sub(r'[ \t]+\n', '\n', doc))
        t = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style|svg|template).*?</\1>', '', doc, flags=re.S)); fb = ' '.join(re.findall(r'<template>(.*?)</template>', doc, re.S))
        cj = lambda x: len(re.findall(r'[\u4e00-\u9fff]', x))
        r = dict(page=s.stem, cjk=cj(t), cjk_feedback=cj(fb), **s.n, cards=len(s.cards), supp=doc.count('class="reveal supp"'), used=['/'.join(u) if u[0] == 'exam' else f'{u[0]}/{u[2]}/{u[3]}' for u in s.used])
        (T/'test-runs').mkdir(exist_ok=True); (T/f'test-runs/{s.stem}.json').write_text(json.dumps(r, ensure_ascii=False))
        print(f'{s.stem:14}{len(doc)//1024:4} KB 中文 {r["cjk"]:6}（回饋另 {r["cjk_feedback"]}） quiz {s.n["quiz"]:3} 互動 {s.n["widget"]:2} 例題 {s.n["example"]:3} 步驟 {s.n["steps"]:4} 考古題 {s.n["exam"]:2} 補充 {r["supp"]:2} 詞卡 {len(s.cards):2}')

if __name__ == '__main__':
    for p in sys.argv[1:] or [p for p in ORDER[1:] + ORDER[:1] if (ROOT/f'content/{p}.md').exists()]: Page(p).build()
