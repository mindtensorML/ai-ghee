---
output: beast-yue.html
layout: v3
title: 零件同接線 · AI 印度酥油
description: Beast 1、Beast 1.5 同 Beast 2 用咩砌成，第一部點接線，同埋每部感應到啲乜。
og_type: website
og_title: 零件同接線
og_description: 砧板上一把電鑽，之後係一部裝咗電錶、繼電器同鏡頭嘅座檯攪拌機。零件、接線，同埋點樣停機。
schema_image: images/beast.jpg
og_image: images/card-yue.jpg
og_image_alt: 第一部做酥油嘅機器，一把電鑽夾喺木板上，隔籬係一盒電子零件
og_url: https://mindtensorml.github.io/ai-ghee/beast-yue.html
skip_text: 跳去零件
lang: yue
lang_label: 語言
stem: beast
locale: yue_HK
mark: AI 印度酥油
nav_text: 個故事
nav_href: beasts-yue.html
main_id: parts
credit: 接線圖係由本網站自己嘅電路圖 script 按實際用咗嘅零件畫出嚟，零件嘅相就拎走咗。
contact_text: 有問題，有錯要指正，或者你自己都砌過一部。
review_text: 評下呢樽
footer_links: [手上有樽？話我知點樣](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [私隱](privacy.html) · [條款](terms.html)
follow_text: 追蹤 Beast 3
---

::: div.opening
::: div.intro
# 零件同接線

呢度每樣嘢唔係嚟自五金舖，就係嚟自廚房抽屜。下面係每部機用咩砌成、第一部點接線，同埋每部感應到啲乜。
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## 每部機感應到啲乜 {#h-senses}
:::
::: div.wide-table
::: table.senses
| 感覺 | Beast 1 {8 月砌好} | Beast 2 {11 月 17 日砌好} | Beast 1.5 {10 月 28 日至 11 月 17 日} |
| 馬達有幾吃力 | 馬達電流，12 V 嗰邊 | 市電電錶 | 市電電錶 |
| 鍋嘅溫度 | 一支探針，煮嘅時候用 | 熱電偶同一支探針 | 先係一支探針，之後係熱電偶 |
| 表面溫度 | {.no} 冇 | 紅外線點溫感應器 | 紅外線點溫感應器 |
| 視覺 | {.no} 冇 | 擺喺細三腳架上嘅鏡頭 | 鏡頭 |
| 聽覺 | {.no} 冇 | 咪 | 咪 |
:::
:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1，2026 年 8 月

## 電鑽、砧板、盒、掣 {#h-b1}

![Beast 1 全貌。](images/beast-wide.jpg "Beast 1 喺廚房枱面上，電鑽夾喺木板上嘅夾鉗入面，旁邊係裝電子零件嘅透明盒，底部有一部 Raspberry Pi"){.fig-r}

轉嘅工由一把充電電鑽做。佢夾喺一個夾鉗入面，夾鉗用螺絲上喺一塊砧板上，靠塊板令所有嘢喺鍋上面對正。電子零件擺喺一個透明食物盒入面。

::: dl.parts
馬達 | 充電電鑽，夾住，轉速遠低過全速
驅動 | BTS7960 H 橋，接 Pi 嘅四隻腳
感應器 | INA260 電流感應器，經 I2C 讀數
攪棒 | 硬木臂同不鏽鋼箍，裝喺鋼軸上，全部用螺絲擰埋
供電 | 12 V 開關電源，加一個 15 A 保險絲
腦 | Raspberry Pi，記錄落一個 CSV 檔
加熱 | 一個電爐，用佢自己嘅 250 °F 檔，即大約 121 °C
探針 | 煮嘅時候插喺鍋入面嘅溫度探針
停 | 一個大黃掣，硬線接死
:::

個掣根本冇接去 Pi。佢串喺馬達迴路入面，一撳就斷開成個迴路，所以冇任何軟件出錯可以勸佢唔好停。Pi 淨係察覺得到。如果佢要三成輸出，而感應器回報嘅電流唔夠兩百毫安，佢就推斷迴路斷咗，唔再要。
:::
![粗線係馬達迴路。由電源開始，經過保險絲、黃色掣同電流感應器，再到 H 橋同電鑽，行一個圈。Pi 只同 H 橋同感應器溝通，所以就算 Pi 死機，撳個掣一樣有效。](images/schematic-plain.svg "Beast 1 嘅接線。一部 Raspberry Pi 經四條訊號線驅動一塊 BTS7960 H 橋，再經 I2C 讀一個 INA260 電流感應器。12 V 電源、15 A 保險絲、停止掣同感應器串聯喺馬達迴路入面，Pi 從來唔掂呢個迴路"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2，2026 年 10 月至 11 月

## 先有計劃，後有膠盒 {#h-b2}

計劃入面冇咗電鑽，換成一部 690 W 嘅 KitchenAid，接喺一個 Pi 開關得到嘅市電繼電器上面。Beast 1 唯一感覺得到嘅，係 12 V 迴路上嘅馬達電流，所以改由市電上面嘅電錶頂替。同一條曲線會由佢度返嚟，旁邊仲多咗電壓同功率因數。

計劃入面冇紅掣。繼電器嘅插座平時冇電，要 Pi 開口先會通電，而攪拌機自己支桿就係一個軟件點都掂唔到嘅停止掣。砌機計劃寫住 10 月 22 日。Beast 2 最後都砌咗出嚟，係一件一件咁裝。啲零件先裝上攪拌機，嗰陣叫 Beast 1.5。到 11 月 17 日，我將成套裝置搬入一個大膠盒，再逐件重新接線。到 11 月 22 日，佢有一個電錶、一個繼電器、一支熱電偶同一支插喺鍋入面嘅探針、一個同鏡頭裝喺同一塊板上嘅紅外線點溫感應器，仲有一支咪。
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5，2026 年 10 月 28 日至 11 月 17 日

## 攪拌機，一次加一件 {#h-b15}

我冇一次過砌 Beast 2，而係將佢嘅零件逐件加落本身擺喺枱面嗰部攪拌機度，一次一件。

::: dl.parts
攪乳 | 同一部 KitchenAid，接喺繼電器上
加熱 | 一個 1100 W 電熱圈爐，接喺繼電器上
感應 | 市電電錶、一支插喺鍋入面嘅探針，後來加多支熱電偶、紅外線點溫感應器、鏡頭、咪
腦 | Raspberry Pi 3
攪鍋 | 喺廚具舖買嘅夾邊攪拌器
:::

最先裝嘅係看門狗。電爐自己個掣扭到盡，如果程式死咗，火就可能一直開住。所以爐頭程式會不停更新一個心跳檔，而同一部 Pi 上面另一個程式一見心跳停咗 10 秒，就強制關繼電器，連爐頭程式都停埋。測試嘅時候，佢每次都喺十一秒之內切斷繼電器。如果 Pi 自己重新開機，開機設定入面有一行會由第一刻起將繼電器嗰隻腳拉低，所以電爐會一直熄住，等有嘢叫佢先開。

攪乳停機靠瓦數。乳酪越稠，攪拌機就越食力，所以佢等功率升上去再拉平，然後先熄攪拌機。之後用四批我靠耳仔停手嘅牛油對照，佢同我停手嘅時間相差 2 至 11 秒，平均差 4.8 秒。

酥油停機會用時間同溫度一齊計，不停累計變褐嘅程度，去到 7.5 就熄電爐。單位係喺 248 °F 煮嘅分鐘數，248 °F 即大約 120 °C，所以溫度低啲嘅一分鐘計少啲。7.5 係我最好嗰幾批收工嘅位。11 月 22 日，成套裝置已經搬咗入 Beast 2 個膠盒，佢喺 11:48:28 自己做到呢樣。

以上全部都喺廚房嗰部 Pi 上面行，Wi-Fi 斷咗都照行。Claude 唔同。佢喺 Anthropic 嘅伺服器上面行，所以 11 月 22 日佢寫程式、開程式嗰部分要靠上網。佢留低喺 Pi 上面嘅程式就唔使，感應、停機同看門狗都唔使。
:::
:::
