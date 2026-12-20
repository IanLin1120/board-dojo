#!/bin/sh
# 把 C 引擎編成 WebAssembly：sh tools/eng/build.sh（需要 pip install ziglang）
cd "$(dirname "$0")"; for n in othello checkers gomoku; do python3 -m ziglang cc -target wasm32-freestanding -O3 -nostdlib -fno-builtin -msimd128 -Wl,--no-entry -Wl,--export-dynamic -Wl,-z,stack-size=1048576 -Wl,--strip-all -w -o ../../web/wasm/$n.wasm $n.c || exit 1; done; ls -l ../../web/wasm
