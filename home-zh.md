---
output: index-zh.html
layout: home
extra_stylesheet: home.css
title: 你的酥油是怎么做出来的 · AI 酥油
description: 先把奶油发成酸奶，最后得到一罐酥油。厨房机器 Beast 2 负责搅酸奶、熬黄油，其余的全靠手。
og_type: website
og_title: 你的酥油是怎么做出来的
og_description: 起点是用奶油发成的酸奶。Beast 2 把它搅开、把黄油熬好，剩下的都是手工。
schema_image: images/howmade/brown.jpg
og_image: images/card-zh.jpg
og_image_alt: 一锅做好的酥油，深而清亮的琥珀色，一边留着一点泡沫
og_url: https://mindtensorml.github.io/ai-ghee/index-zh.html
skip_text: 跳到制作过程
lang: zh
stem: index
locale: zh_CN
lang_label: 语言
mark: AI 酥油
nav_text: 三台 Beast
nav_href: beasts-zh.html
nav_review: https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1
main_id: made
credit: 照片都拍于厨房。搅酸奶、黄油和那段搅拌短片拍于 2026 年 11 月 21 日，灶台和变褐的延时视频拍于 11 月 22 日，那罐酥油来自 9 月的第二批。两张图都按 Beast 2 的日志画出，日志和网站一起放在 GitHub 上。
contact_text: 有问题，有指正，或者你自己也做了一台。
review_text: 评价一罐
footer_links: [手里有一罐？告诉我味道如何](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [隐私](privacy.html) · [条款](terms.html)
follow_text: 关注 Beast 3
---

::: section.how aria-labelledby=h-how
::: div.how-text
{.kicker} 真正的食物，出自一台真正的机器。下一台是 Beast 3。

# 你的酥油是怎么做出来的 {#h-how}

{.lede} 起点是酸奶。它用奶油发成，所以每一锅里的油脂都更多。一台叫 Beast 2 的厨房机器包下了最费时的两道活，而且它知道什么时候该停。
:::
::: div.film role=group "aria-label=四张照片，看完一锅"
!loop[搅拌](images/howmade/churn-fly "酸奶搅到破乳的那一刻，红色厨师机开到最大挡，一道道白色的酸奶从防溅罩下面飞出来，溅满了机头" images/howmade/churn.jpg)
!loop[黄油](images/howmade/churn-loop "厨师机的碗里，黄色的黄油团裹在打蛋头周围，泡在稀稀的酪乳里" images/howmade/butter.jpg)
!loop[变褐](images/howmade/browning-timelapse "从上往下看锅里，黄油化开，冒出白沫，再清成金色，然后变褐，一个红色搅拌器在锅面上转着" images/howmade/brown-done.jpg)
![装罐](images/howmade/jar.jpg "木栏杆上一个卡扣盖玻璃罐，装着凝固的淡黄色酥油，标签上印着二维码和 घ्यू 这个词")
:::
:::

::: section.steps-wrap "aria-label=五个步骤"
::: ol.steps
- **酸奶** 用奶油发成的酸奶。油脂更多，黄油也更多。
- **搅拌** 黄油一从酪乳里分出来，Beast 2 就自己把厨师机停下。
- **黄油** 用手洗。
- **变褐** Beast 2 盯着泡沫调火力。熬好了，它再把电热板关掉。
- **装罐** 用手倒。
:::
:::

::: aside.jar aria-labelledby=h-jar
## 手里拿着我的一罐？ {#h-jar}

谢谢你。8 月和 9 月的那几罐是 Beast 1 搅出来的，它其实是一把电钻。后来的几罐都出自 Beast 2。

[告诉我它是什么味道](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1)
:::

::: section.proof aria-labelledby=h-proof
## 日志里的两个瞬间 {#h-proof}

{.lede} 每秒读一次数，原样画出来。

::: div.proofs
::: div.card
### 它感觉到了黄油破乳 {#h-break}

![酸奶越来越稠，厨师机也越转越吃力。黄油一破乳，曲线猛地一跳。11 月 21 日 23:15:16，Beast 2 切断了厨师机。](images/howmade/churn-watts.svg "11 月 21 日 23:08 到 23:15 的厨师机功率图。功率先在 200 瓦附近，酸奶变稠时升到大约 320，又回落一些，然后跳到 562 瓦的峰值。23:15:16 Beast 2 关掉厨师机，功率降到零"){.draw}
:::
::: div.card
### 它自己把火关了 {#h-off}

![11 月 22 日黄油变褐时的锅温，下面是一开一关的电热板。11:48，Beast 2 关掉了电热板，那时探头读数是 229.6 °F，约 110 °C。](images/howmade/brown-temp.svg "11 月 22 日 11:09 到 11:48 的锅温图。温度从 215 升到大约 232 °F，然后在 230 附近稳住，电热板一开一关。11:48 电热板关闭，探头读数 229.6 °F"){.draw}
:::
:::

{.local} 变褐的程序跑在灶边的一台小电脑上，全程没有连互联网。
:::

::: section.next aria-labelledby=h-next
## 下一台，Beast 3 {#h-next}

{.lede} 灶台上方，一个摄像头。它正在同一间厨房里造着，要看着灶上做饭，自己学会一口灶。

!follow
:::

::: section.more aria-labelledby=h-more
::: a.trio href=beasts.html aria-hidden=true tabindex=-1
![](images/beasts/beast1.jpg ""){.bare}
![](images/beasts/beast15.jpg ""){.bare}
![](images/beasts/beast2.jpg ""){.bare}
:::
## [来认识这三台 Beast](beasts-zh.html) {#h-more}

从 8 月的一把电钻，到 11 月管起灶台。完整的故事、零件和接线都在这里。
:::
