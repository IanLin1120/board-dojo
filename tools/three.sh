#!/bin/sh
# 重新打包 three.js：npm i three@0.170.0 esbuild，把 tools/three/entry.mjs 需要的類別打包成 web/vendor/three.js
cd "$(mktemp -d)" && npm init -y >/dev/null && npm i three@0.170.0 esbuild >/dev/null && cp "$OLDPWD/tools/three/entry.mjs" e.mjs && npx esbuild e.mjs --bundle --minify --format=iife --global-name=THREE --outfile=three.js && { echo '/* three.js r170（MIT，https://github.com/mrdoob/three.js）：只打包用到的類別 */'; cat three.js; } > "$OLDPWD/web/vendor/three.js"
