# 第三方元件

引擎都是獨立的執行檔，App 以文字指令和它們溝通；原始碼未經修改，由 `.github/workflows/engines.yml`、`engines_nb.yml` 編譯。

| 元件 | 版本 | 授權 | 原始碼 |
|---|---|---|---|
| Stockfish | sf_17.1 | GPL-3.0 | https://github.com/official-stockfish/Stockfish/tree/sf_17.1 |
| Pikafish | f1b2208ba7fb92f72d5e36f40e17ccf1187fbde0 | GPL-3.0 | https://github.com/official-pikafish/Pikafish |
| pikafish.nnue | master-net | 僅限非商業使用，見官方說明 | https://github.com/official-pikafish/Networks |
| Fairy-Stockfish | 4779441312a5ddfbee5e340ce46a6b95d23cd421（2026-12-15 的 master） | GPL-3.0 | https://github.com/fairy-stockfish/Fairy-Stockfish |
| KataGo | v1.18.2 | MIT | https://github.com/lightvector/KataGo/tree/v1.18.2 |
| KataGo 網路 g170 b6c96、b10c128 | 隨 KataGo 原始碼提供 | 見 KataGo 專案 | https://github.com/lightvector/KataGo |
| Edax | 4.7，786421f355219ade872ce7285c1cab1eaf67836a | GPL-3.0 | https://github.com/abulmo/edax-reversi |
| Edax 評估檔 eval.dat（engines/edax-eval.dat） | 官方 v4.4 發布檔 | GPL-3.0，隨 Edax 提供 | https://github.com/abulmo/edax-reversi/releases/tag/v4.4 |
| Rapfi | 1387d11312190ec66665d361ff07a7c70221b78a | GPL-3.0 | https://github.com/dhbloo/rapfi |
| Rapfi 網路檔（engines/rapfi-*） | 7eeb19b55219a48138756293f92211a1539bab4d | CC0-1.0 | https://github.com/dhbloo/rapfi-networks |
| Kokoro-82M v1.1-zh（合成華語角色語音，App 只含合成後的聲音） | v1.1-zh | Apache-2.0 | https://github.com/hexgrad/kokoro |
| ZipVoice distill zh-en（合成華語角色語音，App 只含合成後的聲音；訓練資料 Emilia 為 CC-BY-NC-4.0） | zh-en-emilia | Apache-2.0 | https://github.com/k2-fsa/ZipVoice |
| Meta MMS-TTS nan（合成台語角色語音，App 只含合成後的聲音） | facebook/mms-tts-nan | CC-BY-NC-4.0，僅限非商業使用 | https://github.com/facebookresearch/fairseq/tree/main/examples/mms |
| OpenVoice V2 tone color converter（把台語句子換成各角色的音色，App 只含合成後的聲音） | V2 | MIT | https://github.com/myshell-ai/OpenVoice |
| WORLD／pyworld（調整語調的工具，不含在 App 裡） | — | BSD／MIT | https://github.com/JeremyCCHsu/Python-Wrapper-for-World-Vocoder |
| sherpa-onnx（執行語音合成的工具，不含在 App 裡） | — | Apache-2.0 | https://github.com/k2-fsa/sherpa-onnx |
| ML Kit GenAI Prompt API（呼叫手機內建的離線 Gemini Nano；模型由系統下載，不含在 App 裡） | genai-prompt 1.0.0 | Google ML Kit 服務條款 | https://developers.google.com/ml-kit/terms |
| jsQR（讀取 QR Code，包在網頁介面裡） | 1.4.0 | Apache-2.0 | https://github.com/cozmo/jsQR |
| QR Code Generator for JavaScript（產生 QR Code，包在網頁介面裡） | — | MIT | https://github.com/kazuhikoarase/qrcode-generator |
| three.js（3D 繪圖，包在網頁介面裡） | r170 | MIT | https://github.com/mrdoob/three.js |
| mp4-muxer（在手機上把高光短片包成 MP4，包在網頁介面裡） | 5.2.2 | MIT | https://github.com/Vanilagy/mp4-muxer |
| NSFWJS（色情圖片檢查的模型權重 web/nsfw.bin，由 tools/nsfw/pack.js 轉檔；運算程式 tools/nsfw/nsfw.c 為本專案自製） | 4.3.0，mobilenet_v2 | MIT，全文見 web/nsfw-LICENSE.txt | https://github.com/infinitered/nsfwjs |
| Lucide 圖示（介面的線條圖示，取一部分做成字型 web/icon.woff2.b64） | 1.95.0 | ISC，全文見 web/icon-LICENSE.txt | https://github.com/lucide-icons/lucide |

GPL-3.0 全文：https://www.gnu.org/licenses/gpl-3.0.txt
