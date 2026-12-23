#!/usr/bin/env bash
# 資源現況：負載、記憶體、磁碟、本專案大小、chrome 數；可用記憶體 < 3 GB 或磁碟 > 90% 時回傳 1
echo "load $(cut -d' ' -f1-3 /proc/loadavg) / $(nproc) 核"; free -g | awk 'NR==2{print "RAM 可用 "$7" GB / "$2" GB"}'; df -h . | awk 'NR==2{print "磁碟 已用 "$5"，剩 "$4}'
echo "專案 $(du -sh . 2>/dev/null | cut -f1)（影片 $(du -sh sources/video 2>/dev/null | cut -f1)）　chrome $(pgrep -c chrome)"; ps -eo pcpu,pmem,comm --sort=-pcpu | sed -n 2,5p
[ "$(free -m | awk 'NR==2{print $7}')" -gt 3000 ] && [ "$(df . | awk 'NR==2{print $5+0}')" -lt 90 ]
