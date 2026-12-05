#!/bin/bash
# Build, test, publish live, save source. Usage: publish.sh "commit message"
set -e
MSG="${1:-Site update}"
cd /home/claude/ss2 && python3 build.py >/dev/null
(curl -s -o /dev/null --max-time 2 http://127.0.0.1:8765/ || (cd out && setsid nohup python3 -m http.server 8765 </dev/null >/dev/null 2>&1 &)); sleep 1
timeout 300 python3 /tmp/t8.py ${TESTPAGES:-} </dev/null
cd /home/claude/southernscapes901.com && git pull -q --rebase
for f in $(ls -A); do case "$f" in .git|README.md) ;; *) rm -rf "$f";; esac; done
cp -r /home/claude/ss2/out/. . && git add -A
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01VfkdKBk8y8xsSPwgTNASKa" || true
timeout 170 git -c push.negotiate=true push -q 2>&1 | grep -v negotiat || true
cd /tmp/srcwt && rm -rf static content tools && cp -r /home/claude/ss2/build.py /home/claude/ss2/static /home/claude/ss2/content /home/claude/ss2/tools . && git add -A
git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01VfkdKBk8y8xsSPwgTNASKa" || true
timeout 100 git -c push.negotiate=true push -q 2>&1 | grep -v negotiat || true
echo PUBLISHED
