# 可頌倒數 🥐 Croissant Countdown

為跨年松做的倒數頁：一顆 27 層的可頌，一層一層烤熟，出爐就是 2027。

A New Year countdown where a 27-layer croissant bakes one layer at a time. One HTML file, no dependencies, works offline.

**[打開來看 / Live demo](https://croissant-countdown.pages.dev)**

![倒數中的可頌，左半邊已經烤成金黃色](docs/countdown.png)

| 最後 10 秒 | 出爐 |
|---|---|
| ![數字被可頌圍住](docs/final-ten.png) | ![2027 與噴飛的酥皮](docs/new-year.png) |

## 怎麼用

打開 `index.html` 就可以。開頁後點一下畫面，瀏覽器才會准許出聲。

| 按鍵 | 功能 |
|---|---|
| `F` | 全螢幕 |
| `T` | 設定倒數時間 |
| `O` | 平常的背景聲：烤箱底噪與和弦，越接近終點越熱鬧 |
| `S` | 打開設定：聽哪裡的音樂、曲風、烤箱聲、設定時間、彩排 |
| `B` | 換麵包：可頌、法國麵包、吐司、甜甜圈、菠蘿麵包 |
| `C` | 聽電腦：直接用電腦正在播的音樂抓拍子，比麥克風準。瀏覽器會請你選來源，記得勾「分享音訊」 |
| `M` | 聽現場：用麥克風抓拍子，可頌跟著跳。`↑` `↓` 調靈敏度，`←` `→` 延後或提早，覺得不準時跟著拍子連按 8 下空白鍵，會校正速度、正拍和延遲。聲音只在你的電腦上分析，不錄音、不上傳 |
| `G` | 曲風：平常自動判斷是抒情、嘻哈、舞曲還是搖滾，各有四種舞步；按一下可以鎖定其中一種。它是聽音色和鼓點猜的，不是認歌，會有猜錯的時候 |
| `1` `2` `4` `0` | 一小節跳幾下。`0` 是自動：依曲風和這首歌的速度決定 |
| `D` | 彩排最後 13 秒，再按一次結束 |

也可以用網址設定：`?to=2027-12-31T22:00` 指定終點，`?demo=15` 從倒數 15 秒開始。

## 怎麼改

改 `src.html`，再執行 `python3 build.py`，會把用到的字做成子集字型，內嵌進 `index.html`。這一步需要網路和 `curl`。

明年要用的話，改 `src.html` 裡的 `DEFAULT_TO`，以及畫面上的 2027 字樣。

可頌是 WebGL 2 即時算出來的，聲音和配樂用 Web Audio 合成，沒有圖檔也沒有音檔。

## 授權

程式碼、配樂與畫面採 [MIT](LICENSE)。

`index.html` 內嵌的字型子集不在 MIT 範圍內，依 SIL Open Font License 1.1 授權：

- [Bagel Fat One](licenses/OFL-Bagel-Fat-One.txt)
- [Noto Sans TC](licenses/OFL-Noto-Sans-TC.txt)

曲風判斷的權重是用 [GTZAN](https://huggingface.co/datasets/sanchit-gandhi/gtzan) 資料集的歌曲算出來的，本專案不包含任何歌曲。
