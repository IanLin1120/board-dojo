#!/bin/sh
# 重新打包 web/vendor/three.js（只含用到的名稱）。用法：tools/three.sh <three.module.js 路徑> <esbuild 路徑>
cd "$(dirname "$0")/.."; T=$(mktemp -d); N=$(cat web/parts/*.js | grep -o "THREE\.[A-Za-z0-9]*" | sort -u | sed 's/THREE\.//' | paste -sd,)
echo "export {$N,LinearMipmapLinearFilter,ACESFilmicToneMapping,PointLight,MeshStandardMaterial as _s} from '$1'" > $T/e.js
"$2" $T/e.js --bundle --minify --format=iife --global-name=THREE --target=es2018 --outfile=$T/o.js --legal-comments=none && { echo '/* three.js r170（MIT，https://github.com/mrdoob/three.js）：只把需要的名稱掛到 THREE；用 esbuild 打包 */'; cat $T/o.js; } > web/vendor/three.js; rm -r $T
