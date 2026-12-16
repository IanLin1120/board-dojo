# 棋樂無窮（BoardDojo）

圍棋、象棋、西洋棋、台灣麻將的教學、實戰、AI 分析與殘局，加上五子棋、暗棋、跳棋和多種牌桌遊戲。Android APK（WebView 外殼＋單檔網頁介面）＋網頁版，介面與「版本與更新」系統沿用日日帳本。

- 網頁版：https://ianlin1120.github.io/board-dojo/
- 下載頁（永遠是最新版 APK）：https://ianlin1120.github.io/board-dojo/download.html

## 一次性設定
1. 建立公開儲存庫 `board-dojo`，把這個資料夾的內容推到 `main`。
2. Settings → Pages → Source: Deploy from a branch → `main` / root。
3. Settings → Secrets and variables → Actions：`KEYSTORE_B64`（金鑰檔轉 base64）、`KEYSTORE_PASSWORD`、`KEY_ALIAS`（boarddojo）、`KEY_PASSWORD`。

## 發新版
1. 改 `VERSION`，寫 `RELEASE_NOTES.txt`，push 到 `main`，GitHub Actions 會自動建置、簽章、發布。
2. 只改 `web/`：手機自動收到線上更新（AI 引擎也包在網頁裡，一起更新）；改了 `app/`：把 `version.json` 的 `minApk` 調到新版號。

## 外部引擎
- 由 `.github/workflows/engines.yml` 從官方原始碼編譯 ARM64 版，放在 `app/src/main/jniLibs/`；神經網路檔在 `engines/`，App 內選用時才下載。授權與原始碼位置見 `NOTICE.md`。
- `EngineHost.java` 負責啟動與收發指令；`web/parts/c_native.js` 把各引擎的輸出轉成同一種格式。

## 結構
- `web/eng/`：自製引擎（西洋棋、象棋 alpha-beta；圍棋 MCTS＋死活窮舉；麻將向聽與台數），在 Web Worker 執行
- `web/parts/`：介面、解說、教學（`l_data_*`）、定石（`l_data_joseki.js`）、題庫（`m_pz_data.js`）
- 五子棋：`web/eng/e10_gomoku.js`（規則、禁手、AI）＋`web/parts/s_gomoku.js`（畫面）
- 網頁版離線與安裝：`web/sw.js`（另外放一份在根目錄 `sw.js`，兩份要一致）、`u_pwa.js`
- App 圖示：`tools/look/make.py` 產生 `web/look.json` 與 Android 資源；舊版的桌面捷徑別名（`L00`～`L44`）不能刪，否則已安裝的人桌面圖示會消失
- 線上功能：`o_net.js`（房間、旁觀）、`u_lobby.js`（大廳、好友、私訊）、`u_safe.js`（發言審核字詞）、`u_inv.js`（邀請卡、QR Code、掃描）；訊息經公開 MQTT 中繼站，沒有自己的伺服器，也沒有管理員權限
- `tools/gen/`：題庫產生與驗證；`test/`：自動測試；`tools/voice/`：角色台詞與語音合成；`voices/`：App 下載的語音包；`tools/look/chess3d.py`：西洋棋子算圖
- 本機建置：`ANDROID_JAR=… KS=… KS_PASS=… KEY_ALIAS=boarddojo KEY_PASS=… tools/build_apk.sh`
