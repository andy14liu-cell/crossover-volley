# 跨界排球 Crossover Volley

2 對 2 的瀏覽器排球遊戲：排球規則，加上各種運動的招式（足球倒鉤、籃球灌籃、高爾夫、桌球…）。
網站：https://andy14liu-cell.github.io/crossover-volley/

## 給其他 AI 的說明（先看這段）

- **整個遊戲只有一個檔案：`crossover-volley.html`。** HTML、CSS、JavaScript 全部都在裡面，沒有框架、沒有打包工具、沒有其他程式檔。
- 要改遊戲，只改 `crossover-volley.html`。
- `index.html` 是用 `python build-site.py` 從 `crossover-volley.html` 自動產生的網站版，**不要手動改**，改了下次會被蓋掉。
- 畫面全部用 `<canvas>` 2D 一筆一筆畫出來，沒有圖片檔。
- 內部座標：遊戲世界寬 1140、高 620；`X()`、`Y()` 把世界座標換成畫面座標，`y` 往上是正的。

### 不能改的東西

- 存檔的 localStorage 名稱：`crossover-volley-save`（存檔）、`crossover-volley-opts`（開關設定）。改了玩家的存檔會不見。
- 網站網址和 GitHub repo 名稱（`andy14liu-cell/crossover-volley`）。
- 登入用的 Firebase 設定（`FB_CFG`）。這是公開的網頁金鑰，安全是靠 `firestore.rules`。

## 資料夾裡每個檔案是做什麼的

| 檔案 | 用途 |
|---|---|
| `crossover-volley.html` | **遊戲本體，全部程式都在這裡。** |
| `index.html` | 網站版，由 `build-site.py` 產生，不要手動改。 |
| `build-site.py` | 把遊戲加上網站需要的標頭（手機畫面、主畫面圖示），做出 `index.html`。 |
| `manifest.webmanifest` | 讓手機「加入主畫面」後可以全螢幕打開。 |
| `icon.svg`、`icon-180.png`、`icon-192.png`、`icon-512.png` | 遊戲圖示（瀏覽器分頁、手機主畫面）。 |
| `firestore.rules` | 雲端存檔的安全規則：每個玩家只能讀寫自己的存檔。改了要貼到 Firebase 主控台才會生效。 |
| `README.md` | 就是這份說明。 |
| `.gitignore` | 告訴 git 哪些檔案不用上傳。 |
| `.claude/` | 本機測試用的設定（開一個本機網站），不會上傳。 |
| `.git/` | 版本紀錄，不要動。 |

## `crossover-volley.html` 裡面的程式地圖

程式在 `<script>` 裡，依照下面這些註解標題分段，搜尋標題就能找到。

| 區段標題（搜尋這個） | 內容 |
|---|---|
| `world` | 場地大小、重力、隊伍、運動顏色、全部招式清單 `MOVES` |
| `skeleton poses` | 角色骨架 `fk()`、姿勢 `POSE`、每個招式的動作時間軸 `TL` |
| `input`、`state` | 鍵盤輸入、遊戲狀態 `S`、開新比賽 `newMatch()`、球員 `makePlayer()` |
| `physics helpers`、`serve` | 球的拋物線計算、發球 |
| `contact` | **擊球的核心**：`registerTouch()`、`doContact()` 決定接球、舉球、扣球的結果 |
| `scene event`、`items`、`block`、`watermelon decoy`、`golf`、`dunk` | 特殊玩法：停電、道具、攔網、西瓜假球、高爾夫、灌籃 |
| `scoring` | 得分、犯規、換發球 |
| `players` | 玩家和電腦的移動、跳躍、出招判斷（電腦 AI 也在這裡） |
| `ball`、`step` | 球每一幀怎麼飛、碰網、落地 |
| `audio` | 用 Web Audio 即時合成的音效 |
| `render` | 畫背景、觀眾、球場、球、特效、分數 |
| `characters (comic style)` | 漫畫風角色：`CHARS` 角色清單、`drawCharC()` 畫角色 |
| `spike effects` | 扣球特效：`FXS` 清單、`drawSpikeTrail()` 球後面的尾巴、`drawSpikeBurst()` 擊球瞬間的爆開 |
| `loop`、`UI` | 主迴圈、選單、暫停、結束畫面 |
| `online match by room code` | 線上對戰：開房間、輸入房號加入、傳送按鍵和比賽畫面 |
| `move encyclopedia` | 招式圖鑑的小動畫卡片 |
| `mobile` | 手機搖桿和按鈕 |
| `controllers` | PS5／Xbox 手把 |
| `looks, gacha and cheering pets` | 抽獎機率、配件 `ACCS`、寵物 `PETS`、存檔 `SAVE`／`loadSave()`／`persist()` |
| `accessories`、`pets` | 畫帽子、眼鏡、頭帶、觀眾席上的寵物 |
| `tickets` | 每打完 10 場給 1 張入場券 |
| `the looks & gacha screen` | 「外觀・抽獎」視窗：換裝、抽獎、收藏 |
| `sign-in` | Google 登入／訪客、暱稱、Firebase 雲端存檔同步 |

### 抽獎和外觀怎麼運作

- 四個扭蛋：配件（`ACCS`）、寵物（`PETS`）、角色（`CHAR_POOL`）、扣球特效（`FXS`）。機率 N 60%、R 28%、SR 10%、SSR 2%，10 連抽保證一個 SR 以上。
- 玩家擁有的東西存在 `SAVE.acc`、`SAVE.pet`、`SAVE.chr`、`SAVE.fx`（物品 id → 數量）。
- 穿搭存在 `SAVE.look.p1`／`SAVE.look.p2`：`char`、`jersey`、`hat`、`glasses`、`band`、`pet`、`fx`。
- 一開始只有「熱血球員」，其他角色要抽。任何角色都能戴任何配件。
- 每個角色都有一個地方固定是隊伍顏色（頭帶、圍巾、領帶、天線…），用來分辨兩隊。

### 線上對戰怎麼運作

- 開房間的人拿到 4 位數房號，朋友輸入同一個房號（或打開 `?room=房號` 的邀請連結）就會連上。
- 配對用 PeerJS 的免費伺服器（程式裡的 `PEER_JS`、`ROOM_PREFIX`），連上之後兩台直接傳資料。
- 房主的瀏覽器跑整場比賽；加入的人只把按鍵傳過去，再把房主傳回來的比賽狀態畫出來。
- 房主是左邊的珊瑚隊（`p1`），加入的人是右邊的鈷藍隊（`net`），各帶一名電腦隊友。
- 兩邊的程式版本要一樣（`NET_VER`）。改了傳送的資料格式，就把 `NET_VER` 加 1。
- 目前沒有積分，房主理論上可以作弊，所以這個模式不能直接拿來算排名。

### 怎麼新增一個角色

1. 在 `CHARS` 加一筆資料（名字、稀有度、衣服顏色、頭的樣式）。
2. 如果頭的樣式是新的，在 `drawCharC()` 的頭部區段加一個 `else if(h==='新名字')`。
3. 不用改別的地方，抽獎和外觀畫面會自動出現。

### 怎麼新增一個扣球特效

1. 在 `FXS` 加一筆資料。
2. 在 `drawSpikeTrail()` 和 `drawSpikeBurst()` 各加一段 `else if(id==='新名字')`。

## 改完之後怎麼發布

1. 改 `crossover-volley.html`。
2. 執行 `python build-site.py` 產生新的 `index.html`。
3. `git add`、`git commit`、`git push`，GitHub Pages 一兩分鐘後就會更新。
