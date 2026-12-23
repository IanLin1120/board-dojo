#!/bin/bash
# 把 out/ 推到 ios-out-主機 分支。push.sh 主機 token 儲存庫
mkdir -p out; [ -f out/build.log ] && tail -c 60000 out/build.log > out/b.log && mv out/b.log out/build.log
rm -rf /tmp/po && cp -R out /tmp/po && cd /tmp/po && rm -rf .git && git init -q && git checkout -q -b r && git config user.name github-actions && git config user.email actions@users.noreply.github.com
git add -A && git commit -qm "iOS $1" && git push -qf "https://x-access-token:$2@github.com/$3.git" "HEAD:refs/heads/ios-out-$1"
