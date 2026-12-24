---
output: index-ja.html
layout: home
extra_stylesheet: home.css
title: このギーができるまで · AIギー
description: 生クリームをヨーグルトに仕込み、それが一瓶のギーになる。ヨーグルトの撹拌とバターの色づけは、台所の機械 Beast 2 の仕事。それ以外はすべて手作業。
og_type: website
og_title: このギーができるまで
og_description: 始まりは、生クリームから仕込んだヨーグルト。撹拌とバターの色づけは Beast 2 が受け持ち、残りは手作業。
schema_image: images/howmade/brown.jpg
og_image: images/card-ja.jpg
og_image_alt: できあがったギーの鍋。深く澄んだ琥珀色で、片側に少し泡が残っている
og_url: https://mindtensorml.github.io/ai-ghee/index-ja.html
skip_text: 作り方へ飛ぶ
lang: ja
stem: index
locale: ja_JP
lang_label: 言語
mark: AIギー
nav_text: Beast たち
nav_href: beasts-ja.html
nav_review: https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1
main_id: made
credit: 写真はすべて台所で撮ったもの。撹拌、バター、撹拌の動画は2026年11月21日、コンロと色づけのタイムラプスは11月22日、瓶は9月の二回目の分。グラフは二つとも Beast 2 のログから描いた。ログはサイトと一緒に GitHub に置いてある。
contact_text: 質問、間違いの指摘、あるいは自分でも作ってみたという話。
review_text: 瓶のレビュー
footer_links: [瓶をお持ちですか？感想を聞かせてください](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [プライバシー](privacy.html) · [利用規約](terms.html)
follow_text: Beast 3 をフォロー
---

::: section.how aria-labelledby=h-how
::: div.how-text
{.kicker} 本物の機械が作る、本物の食べもの。次は Beast 3。

# このギーができるまで {#h-how}

{.lede} 始まりはヨーグルト。生クリームから仕込むので、どの鍋にも脂肪がたっぷり入っている。時間のかかる二つの工程は、台所の機械 Beast 2 が受け持つ。止めどきも、自分でわかっている。
:::
::: div.film role=group "aria-label=四枚の写真で見る仕込み"
!loop[撹拌](images/howmade/churn-fly "ヨーグルトが分離する瞬間、全速で回る赤いスタンドミキサー。はね防止リングの下から白いヨーグルトが筋になって飛び出し、ミキサーのヘッドに飛び散る" images/howmade/churn.jpg)
!loop[バター](images/howmade/churn-loop "ミキサーのボウルの中。薄いバターミルクの中で、泡立て器のまわりに黄色いバターが固まっている" images/howmade/butter.jpg)
!loop[色づけ](images/howmade/browning-timelapse "鍋を真上からのぞいたところ。バターが溶け、白く泡立ち、澄んだ金色になってから茶色く色づいていく。赤いかき混ぜ器がその上を回っている" images/howmade/brown-done.jpg)
![瓶詰め](images/howmade/jar.jpg "木の手すりに置いた、淡い黄色に固まったギーのクリップ蓋の瓶。ラベルには QR コードと घ्यू という文字")
:::
:::

::: section.steps-wrap "aria-label=五つの工程"
::: ol.steps
- **ヨーグルト** 生クリームを固めてヨーグルトに。脂肪が多いぶん、バターも多くとれる。
- **撹拌** バターがバターミルクから分かれたら、Beast 2 が自分でミキサーを止める。
- **バター** 手で洗う。
- **色づけ** Beast 2 が泡を見て火力を決める。最後はプレートも自分で切る。
- **瓶詰め** 手で注ぐ。
:::
:::

::: aside.jar aria-labelledby=h-jar
## 僕の瓶を手にしている人へ {#h-jar}

ありがとう。8月と9月の瓶は、ドリルでできた Beast 1 が撹拌したもの。それより後の瓶は Beast 2 が作った。

[味の感想を聞かせてほしい](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1)
:::

::: section.proof aria-labelledby=h-proof
## ログに残った二つの瞬間 {#h-proof}

{.lede} 一秒に一回読み取った値を、記録のとおりに描いている。

::: div.proofs
::: div.card
### バターの分離を感じ取った {#h-break}

![ヨーグルトが重くなるにつれて、ミキサーの負荷は上がっていく。バターが分離した瞬間に線が跳ね上がり、11月21日23:15:16、Beast 2 がミキサーを止めた。](images/howmade/churn-watts.svg "11月21日23:08から23:15までのミキサーの消費電力のグラフ。200ワット前後で動き、ヨーグルトがもったりするにつれて320ほどまで上がって少し戻り、それからピークの562ワットまで跳ね上がる。23:15:16に Beast 2 がミキサーを切ると、ゼロに落ちる"){.draw}
:::
::: div.card
### 自分で火を切った {#h-off}

![11月22日、バターが色づいていくあいだの鍋の温度。その下で、プレートが入ったり切れたりしている。11:48、プローブが229.6 °F(約110 °C)を示したところで、Beast 2 がプレートを切った。](images/howmade/brown-temp.svg "11月22日11:09から11:48までの鍋の温度のグラフ。215から約232 °F まで上がり、プレートが入ったり切れたりするあいだは230付近で落ち着く。11:48、プローブが229.6 °F のところでプレートが切れる"){.draw}
:::
:::

{.local} 色づけのプログラムは、コンロの横の小さなコンピューターで動いていた。インターネットとは一度も通信していない。
:::

::: section.next aria-labelledby=h-next
## 次は Beast 3 {#h-next}

{.lede} コンロの上に、カメラが一台。同じ台所でいま作っているところで、料理する様子を見ながらコンロのことを覚えていく。

!follow
:::

::: section.more aria-labelledby=h-more
::: a.trio href=beasts.html aria-hidden=true tabindex=-1
![](images/beasts/beast1.jpg ""){.bare}
![](images/beasts/beast15.jpg ""){.bare}
![](images/beasts/beast2.jpg ""){.bare}
:::
## [Beast たちに会う](beasts-ja.html) {#h-more}

8月のドリルから、11月のコンロまで。物語のすべてと、部品と配線。
:::
