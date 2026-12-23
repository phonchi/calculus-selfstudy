#!/usr/bin/env bash
# 審過的頁上線：publish.sh <頁>… 。只加入這些頁的檔案；檢查沒過就停。
set -eo pipefail; cd "$(dirname "$0")/.."; PY=.venv/bin/python
PAT=tools/test-runs/private_patterns.txt; [ -s $PAT ] || { echo "缺 $PAT（不公開的敏感字樣，一行一個）"; exit 1; }
$PY - "$@" <<'P'
import json,pathlib,sys,re
p=pathlib.Path('tools/published.json');d=json.loads(p.read_text());d+=[x for x in sys.argv[1:] if x not in d];p.write_text(json.dumps(d)+'\n')
q=pathlib.Path('PROGRESS.md');s=q.read_text()
for x in sys.argv[1:]: s=re.sub(rf'^(\| {x} \| [^|]+ \|) [^|]+ \|',r'\1 完成 |',s,flags=re.M)
q.write_text(s)
P
D=$($PY -c "import json;print(*[p for p in json.load(open('tools/published.json')) if p!='index'],'index')")
$PY tools/build.py $D; $PY tools/check.py $D; pids=()
for p in "$@"; do $PY checks/${p}_check.py | tail -1 & pids+=($!); node checks/${p}_widgets.js | tail -1 & pids+=($!); done; node tools/mobile_check.js "$@" & pids+=($!); for i in "${pids[@]}"; do wait $i; done
for p in "$@"; do for f in content/$p.md content/hero/$p.svg content/hero/gen_$p.py data/timecodes/$p.json checks/${p}_check.py checks/${p}_widgets.js; do [ -e $f ] && git add $f; done; git add content/widgets/${p}_*.html; done
for p in $D; do git add $p.html; done; git add -u tools; git add tools/*.py tools/*.js tools/*.css tools/*.sh; git add tools/published.json tools/publish.sh PROGRESS.md README.md data content/index.md .gitignore
git diff --cached --name-only --diff-filter=d | xargs -r grep -lsE -f "$PAT" && { echo '含敏感字樣，停止'; exit 1; }
git commit -qm "$(printf '上線：%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>' "$*")"; git push -q; git log -1 --format='%h %s'
