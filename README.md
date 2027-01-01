# 可頌倒數 🥐 Croissant Countdown

為跨年松做的倒數頁：一顆可頌從麵團開始發酵、膨脹、烤上色，出爐就是 2027。不倒數的時候，它是一個會跟著音樂跳舞的時鐘。

A New Year countdown where a croissant proofs, rises and browns until midnight. The rest of the year it is a clock that dances to your music. One HTML file, no dependencies, works offline.

**[打開來看 / Live demo](https://croissant-countdown.pages.dev)**

![倒數中的可頌，正在上色](docs/countdown.png)

| 最後 10 秒 | 出爐 |
|---|---|
| ![數字被可頌圍住](docs/final-ten.png) | ![2027 與噴飛的酥皮](docs/new-year.png) |

不倒數的時候，它是時鐘：

![時鐘畫面，甜甜圈陪在旁邊](docs/clock.png)

想安靜一點，可以換風格：日系、無印、侘寂、北歐，每種麵包都能搭。

![四種安靜的風格](docs/looks.png)

也可以縮成子母畫面，放在螢幕角落陪你：

![子母畫面](docs/pip.png)

## 怎麼用

打開 `index.html` 就可以。開頁後點一下畫面，瀏覽器才會准許出聲。

| 按鍵 | 功能 |
|---|---|
| `F` | 全螢幕 |
| `T` | 設定倒數時間 |
| `K` | 切換倒數與時鐘。時鐘會顯示現在時間和日期，白天奶油黃、晚上藍色，沒放音樂也會輕輕動。背後有倒數的話，最後 13 秒會自己切過去，播完再回來 |
| `R` | 番茄鐘：專注 25 或 50 分鐘，剛好烤好一顆；休息時麵包會問你要不要再烤一顆 |
| `W` | 子母畫面：甜點和時間搬到一個浮在最上層的小視窗，切到別的分頁或程式也看得到，音樂照樣跟著跳；時間旁邊有小音柱，代表正在聽音樂。需要電腦版 Chrome 或 Edge，不支援的瀏覽器不會出現這個按鈕 |
| `P` | 換風格：活力、日系、無印、侘寂、北歐。顏色、字體、光線和跳動幅度都不一樣，會記住你的選擇 |
| `O` | 平常的背景聲：烤箱底噪與和弦，越接近終點越熱鬧 |
| `S` | 打開設定，分成「陪伴」（你的名字、喝水與起身提醒、烤箱聲）、「時間」（時鐘、倒數、結束時要顯示的字、番茄鐘）、「外觀」（風格、甜點）和「音樂」（聽哪裡、曲風、跳幾下、時機）四頁 |
| `B` | 換甜點：可頌、法國麵包、吐司、甜甜圈、菠蘿麵包。烘焙的步驟和掉下來的屑都不一樣 |
| `C` | 聽電腦：直接用電腦正在播的音樂抓拍子，比麥克風準。瀏覽器會請你選來源，記得勾「分享音訊」 |
| `M` | 聽現場：用麥克風抓拍子，可頌跟著跳。`↑` `↓` 調靈敏度，`←` `→` 延後或提早，覺得不準時跟著拍子連按 8 下空白鍵，會校正速度、正拍和延遲。聲音只在你的電腦上分析，不錄音、不上傳 |
| `G` | 曲風：平常自動判斷是抒情、爵士、流行、嘻哈、舞曲、搖滾、雷鬼還是鄉村，各有四種舞步；按一下可以鎖定其中一種。它是聽音色和鼓點猜的，不是認歌，會有猜錯的時候 |
| `1` `2` `4` `0` | 一小節跳幾下。`0` 是自動：依曲風和這首歌的速度決定 |
| `D` | 彩排最後 13 秒，再按一次結束 |

也可以用網址設定：`?to=2027-12-31T22:00` 指定終點，`?demo=15` 從倒數 15 秒開始，`?look=wabi` 指定風格（`pop`、`japan`、`plain`、`wabi`、`nordic`）。

點一下甜點，它會回應你。提醒跳出來時可以回答「喝了」或「等一下」（10 分鐘後再問），番茄鐘專注期間不會打擾。名字、次數和設定都只存在你的瀏覽器裡，不會上傳。

## 怎麼改

改 `src.html`，再執行 `python3 build.py`，會把用到的字做成子集字型，內嵌進 `index.html`；聽拍子的模型 `ear.b64` 也會一起放進去。這一步需要網路和 `curl`。

明年要用的話，改 `src.html` 裡的 `DEFAULT_TO`，以及畫面上的 2027 字樣。

可頌是 WebGL 2 即時算出來的，聲音和配樂用 Web Audio 合成，沒有圖檔也沒有音檔。

抓拍子和猜曲風的是一個很小的神經網路（五萬多個權重，約 75 KB），直接在瀏覽器裡跑，聲音不會離開你的電腦。

## 授權

程式碼、配樂與畫面採 [MIT](LICENSE)。

`index.html` 內嵌的字型子集不在 MIT 範圍內，依 SIL Open Font License 1.1 授權：

- [Bagel Fat One](licenses/OFL-Bagel-Fat-One.txt)
- [Noto Sans TC](licenses/OFL-Noto-Sans-TC.txt)
- [Noto Serif TC](licenses/OFL-Noto-Serif-TC.txt)
- [Zen Maru Gothic](licenses/OFL-Zen-Maru-Gothic.txt)
- [Inter](licenses/OFL-Inter.txt)
- [Shippori Mincho](licenses/OFL-Shippori-Mincho.txt)
- [Jost](licenses/OFL-Jost.txt)

`ear.b64` 的權重是用 [GTZAN](https://huggingface.co/datasets/sanchit-gandhi/gtzan) 資料集的歌曲，加上 [gtzan_tempo_beat](https://github.com/TempoBeatDownbeat/gtzan_tempo_beat) 的人工拍點標註訓練出來的。本專案不包含任何歌曲或標註。
