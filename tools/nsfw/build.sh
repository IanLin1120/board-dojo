#!/usr/bin/env bash
# nsfw.c → web/wasm/nsfw.wasm
cd "$(dirname "$0")" && clang --target=wasm32 -O3 -nostdlib -ffreestanding -fno-builtin -ffast-math -msimd128 -mbulk-memory -Wl,--no-entry -Wl,-z,stack-size=262144 -Wl,--strip-all -w -o ../../web/wasm/nsfw.wasm nsfw.c && ls -la ../../web/wasm/nsfw.wasm
