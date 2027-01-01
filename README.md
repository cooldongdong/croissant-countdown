# 可頌倒數 🥐 Croissant Countdown

一顆陪你過日子的甜點。平常是時鐘，放音樂會跟著跳舞；要倒數的時候，從麵團開始發酵、膨脹、烤上色，時間到就出爐。

A pastry that keeps you company. It tells the time, dances to your music, runs your pomodoros, and bakes from dough to golden while you count down. One HTML file, no dependencies, works offline. The interface is in Traditional Chinese.

**[打開來看 / Live demo](https://croissant-countdown.pages.dev)**

![四種安靜的風格：日系、無印、侘寂、北歐](docs/looks.png)

第一次打開會有簡短的導覽，之後按 `H` 可以再看一次。

## 它會做什麼

### 陪你看時間

四十五種甜點：可頌、法國麵包、吐司、甜甜圈、菠蘿麵包、肉桂捲、可麗露、馬卡龍、布丁、草莓蛋糕、蛋塔、鬆餅、杯子蛋糕、月餅、閃電泡芙、巧克力豆餅乾、格子鬆餅、蘋果派、年輪蛋糕、起司蛋糕、鳳梨酥、鯛魚燒、薑餅人、三色丸子、霜淇淋、貝果、司康、泡芙、瑪德蓮、吉拿棒、蛋糕捲、抹茶千層、提拉米蘇、水果塔、聖代、可麗餅、車輪餅、銅鑼燒、草莓大福、糖葫蘆、棉花糖、棒棒糖、布朗尼、冰棒、生日蛋糕。每一種的製作步驟和掉下來的屑都不一樣。

![四十五種甜點](docs/desserts.png)

設定裡分成烘焙、蛋糕、點心三頁。常用的可以在「設定 → 外觀」釘選，會有自己的一頁；釘了兩種以上，「換甜點」就只在釘選的裡面輪流。

五種風格：活力、日系、無印、侘寂、北歐，可以任意搭配。白天淺色，晚上深色。點它一下，它會回應你。

![活力風格的時鐘，甜甜圈陪在旁邊](docs/clock.png)

### 倒數與番茄鐘

倒數可以設多久，也可以設幾點，都能細到秒，最短 15 秒。結束時要顯示什麼字，自己決定。番茄鐘專注 25 或 50 分鐘，剛好烤好一顆。

![選時間，以及設定裡的時間頁](docs/timer.png)

最後 10 秒一定有演出：

| 倒數中 | 最後 10 秒 | 出爐 |
|---|---|---|
| ![正在上色的可頌](docs/countdown.png) | ![數字被可頌圍住](docs/final-ten.png) | ![酥皮噴飛](docs/new-year.png) |

### 跟著音樂跳

它會自己抓拍子、猜曲風，換成不同的舞步：抒情、爵士、流行、嘻哈、舞曲、搖滾、雷鬼、鄉村。

- **聽電腦**：最準。瀏覽器會請你選來源，記得勾「分享音訊」。需要電腦版 Chrome 或 Edge。
- **聽現場**：用麥克風。戴耳機時聽不到，請改用「聽電腦」。

曲風是聽音色和鼓點猜的，不是認歌。它會累積整首歌的印象，所以一首歌通常只有一種曲風，除非歌真的變了樣。換歌時它會自己聽出來，重新判斷，通常要十幾秒，兩首歌很像時會更久。猜錯的時候，可以自己鎖定一種。拍子也不是每首都準，覺得跑掉時，跟著音樂連按 8 下空白鍵，它會重新對準。

### 縮成小視窗陪你工作

子母畫面會浮在其他程式上面，音樂、番茄鐘和提醒都照常。需要電腦版 Chrome 或 Edge，不支援的瀏覽器看不到這個按鈕。

![子母畫面：提醒喝水，以及跟著音樂跳](docs/pip.png)

### 提醒你休息

可以開喝水和起身提醒，每 30、60 或 90 分鐘一次。番茄鐘專注的時候不會吵你。

## 隱私

聲音只在你的瀏覽器裡分析，不錄音、不上傳。名字、次數和設定也只存在你的瀏覽器裡。

## 快捷鍵

滑鼠停下來，按鈕會自己收起來；設定開著 20 秒沒動作，也會自己關。除了靈敏度，下面的功能在畫面上也都找得到。

| 按鍵 | 功能 |
|---|---|
| `S` | 設定 |
| `T` | 設定倒數時間 |
| `K` | 切換時鐘與倒數 |
| `R` | 開始或停止番茄鐘 |
| `W` | 子母畫面 |
| `F` | 全螢幕 |
| `B` / `P` | 換甜點 / 換風格 |
| `O` | 烤箱聲：底噪與和弦，越接近終點越熱鬧 |
| `D` | 彩排最後 13 秒，再按一次結束 |
| `H` | 新手導覽；在小視窗裡按，會介紹那三顆按鈕 |

聽音樂的時候：

| 按鍵 | 功能 |
|---|---|
| `C` / `M` | 聽電腦 / 聽現場 |
| `G` | 換曲風，或回到自動 |
| `1` `2` `4` / `0` | 一小節跳幾下 / 自動 |
| 空白鍵 | 跟著拍子連按 8 下，校正速度與時機 |
| `←` `→` | 跳晚一點 / 早一點 |
| `↑` `↓` | 靈敏度 |

## 用網址設定

想讓大家看到同一個倒數，把終點放進網址就好：

| 參數 | 例子 |
|---|---|
| `to` | `?to=2027-12-31T22:00` 倒數到這個時間 |
| `look` | `?look=wabi` 指定風格：`pop`、`japan`、`plain`、`wabi`、`nordic` |
| `bread` | `?bread=3` 指定甜點，`0` 到 `44`，照上面介紹的順序 |
| `demo` | `?demo=15` 從最後 15 秒開始看 |

可以用 `&` 接在一起，例如 `?to=2027-12-31T22:00&look=nordic`。

## 自己改

下載 `index.html` 打開就能用。要改的話，改 `src.html`，再執行：

```
python3 build.py
```

它會把用到的字做成子集字型，和聽拍子的模型 `ear.b64` 一起放進 `index.html`。這一步需要網路和 `curl`。

甜點是用 WebGL 2 即時算出來的，聲音和配樂用 Web Audio 合成，沒有圖檔也沒有音檔。聽拍子和猜曲風的是一個很小的神經網路，五萬多個權重，直接在瀏覽器裡跑。

## 從哪裡來

原本是 2026 年底跨年松的倒數頁，可頌在午夜出爐，就是 2027。跨完年捨不得收起來，就留下來當日常的陪伴了。

## 授權

程式碼、配樂與畫面採 [MIT](LICENSE)。

`index.html` 內嵌的字型子集不在 MIT 範圍內，依 SIL Open Font License 1.1 授權：
[Bagel Fat One](licenses/OFL-Bagel-Fat-One.txt)、[Noto Sans TC](licenses/OFL-Noto-Sans-TC.txt)、[Noto Serif TC](licenses/OFL-Noto-Serif-TC.txt)、[Zen Maru Gothic](licenses/OFL-Zen-Maru-Gothic.txt)、[Inter](licenses/OFL-Inter.txt)、[Shippori Mincho](licenses/OFL-Shippori-Mincho.txt)、[Jost](licenses/OFL-Jost.txt)。

`ear.b64` 的權重是用 [GTZAN](https://huggingface.co/datasets/sanchit-gandhi/gtzan) 資料集的歌曲，加上 [gtzan_tempo_beat](https://github.com/TempoBeatDownbeat/gtzan_tempo_beat) 的人工拍點標註訓練出來的。本專案不包含任何歌曲或標註。
