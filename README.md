# 棋樂無窮（BoardDojo）

圍棋、象棋、西洋棋、日本將棋、黑白棋、西洋跳棋、五子棋、暗棋、台灣麻將的教學、實戰、AI 分析與殘局，加上多種牌桌遊戲。Android APK（WebView 外殼＋單檔網頁介面）＋網頁版，介面與「版本與更新」系統沿用日日帳本。

- 網頁版：https://ianlin1120.github.io/board-dojo/
- 下載頁（永遠是最新版 APK）：https://ianlin1120.github.io/board-dojo/download.html

## 這套軟體是誰做的
- 開發者是 GitHub 帳號 IanLin1120，2026 年 12 月 15 日首次發布，完整開發紀錄就是這個專案的提交歷史。
- 原版 APK 的簽章憑證 SHA-256：`EBBF3889C04F07B7E7952923F94DAB668D69956C30B7419E7EE80393DCE4885E`。別人改過再包裝的安裝檔，這串一定不一樣（`apksigner verify --print-certs 檔名.apk`）。
- 核對開發者簽名：https://ianlin1120.github.io/board-dojo/proof.html
- 角色大頭貼裡有隱形浮水印，只有開發者的金鑰讀得出來。重做大頭貼之後，要在自己的電腦跑 `tools/mark.py img` 和 `own`（金鑰不能放進這個專案）。

## 一次性設定
1. 建立公開儲存庫 `board-dojo`，把這個資料夾的內容推到 `main`。
2. Settings → Pages → Source: Deploy from a branch → `main` / root。
3. Settings → Secrets and variables → Actions：`KEYSTORE_B64`（金鑰檔轉 base64）、`KEYSTORE_PASSWORD`、`KEY_ALIAS`（boarddojo）、`KEY_PASSWORD`。

## 發新版
1. 改 `VERSION`，寫 `RELEASE_NOTES.txt`，push 到 `main`，GitHub Actions 會自動建置、簽章、發布。
2. 每個版本手機都會提醒下載安裝新的 APK（`minApk` 由建置流程自動設成新版號）；不再只線上替換介面。

## 外部引擎
- 由 `.github/workflows/engines.yml` 從官方原始碼編譯 ARM64 版，放在 `app/src/main/jniLibs/`；神經網路檔在 `engines/`，App 內選用時才下載。授權與原始碼位置見 `NOTICE.md`。
- `EngineHost.java` 負責啟動與收發指令；`web/parts/c_native.js` 把各引擎的輸出轉成同一種格式。

## 結構
- `web/eng/`：自製引擎（西洋棋、象棋 alpha-beta；圍棋 MCTS＋死活窮舉；麻將向聽與台數），在 Web Worker 執行
- `web/parts/`：介面、解說、教學（`l_data_*`）、定石（`l_data_joseki.js`）、題庫（`m_pz_data.js`）
- 五子棋：`web/eng/e10_gomoku.js`（規則、禁手、AI）＋`web/parts/s_gomoku.js`（畫面）
- 將棋、黑白棋、西洋跳棋：規則 `web/eng/e13_boards.js`、出題 `e14_gen.js`、課程 `l_data_nb.js`、題庫 `m_pz_nb.js`；黑白棋與西洋跳棋的搜尋是 C 寫的（`tools/eng/`，用 `build.sh` 編成 `web/wasm/`），黑白棋評估權重 `othello.bin` 由自我對局訓練。將棋在 App 內用 Fairy-Stockfish，網頁版用內建引擎
- 籌碼桌的獎懲與上頭：`web/eng/e12_bonus.js`、`s_hx.js`
- 3D 角色：`r_3d.js`（三十位，程式產生的模型，沒有外部美術檔）；`tools/three.sh` 重新打包 three.js
- 角色大頭貼：`tools/face/bake.py` 先把每種表情拍成立體小圖，存成 `web/parts/r_face.js`；改了角色造型要重跑
- 加新角色的語音：台詞寫在 `tools/voice/lines.py`，推到 `voices-add` 分支會自動合成，只多放新角色的檔案
- 暗棋：規則沿用牌桌（`e8_dark.js`），`web/eng/e15_dark.js` 轉成棋類共用介面並負責分析與出題；測試 `test/t_dc.js`、`test/b25.py`
- 禁止重複走：棋類在 `d_games.js` 的 `REP`，牌桌版在 `e8_dark.js` 的 `RPT`；測試 `test/t_rep.js`
- Edax、Rapfi：`.github/workflows/engines_nb.yml` 編譯，`c_native.js` 的 `EdaxProc`、`RapfiProc` 溝通；`test/eng/app.js` 在 CI 用模擬器實際對局
- 五子棋引擎：`tools/eng/gomoku.c`（PVS＋連續衝四＋連續進攻），編成 `web/wasm/gomoku.wasm`
- 分析紀錄：`j_ana.js` 的 `ANC`，用起始局面＋棋譜當鑰匙存在 IndexedDB
- 語音：`tools/voice/`，推到 `voices-build` 分支會在 GitHub Actions 合成並打包成 `voices/v5`
- 網頁版離線與安裝：`web/sw.js`（另外放一份在根目錄 `sw.js`，兩份要一致）、`u_pwa.js`
- App 圖示：`tools/look/make.py` 產生 `web/look.json` 與 Android 資源；舊版的桌面捷徑別名（`L00`～`L44`）不能刪，否則已安裝的人桌面圖示會消失
- 線上安全：`o_sec.js`（簽章、清洗、限流、入場計算、公平亂數）；每支手機自己檢查收到的東西，測試在 `test/sec25.py`、`test/sec25b.py`
- 線上功能：`o_net.js`（房間、旁觀）、`u_lobby.js`（大廳、好友、私訊）、`u_safe.js`（發言審核字詞）、`u_inv.js`（邀請卡、QR Code、掃描）；訊息經公開 MQTT 中繼站，沒有自己的伺服器，也沒有管理員權限
- `tools/gen/`：題庫產生與驗證；`test/`：自動測試；`tools/voice/`：角色台詞與語音合成；`voices/`：App 下載的語音包；`tools/look/chess3d.py`：西洋棋子算圖
- 本機建置：`ANDROID_JAR=… KS=… KS_PASS=… KEY_ALIAS=boarddojo KEY_PASS=… tools/build_apk.sh`
