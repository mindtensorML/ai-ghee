---
output: index-fil.html
layout: home
extra_stylesheet: home.css
title: Paano ginagawa ang ghee mo · Ghee ng AI
description: Krema na pinamuo para maging yogurt, saka isang garapon ng ghee. Ang Beast 2, isang makina sa kusina, ang nagbabati ng yogurt at nagpapakayumanggi ng mantekilya. Kamay ang gumagawa ng lahat ng iba pa.
og_type: website
og_title: Paano ginagawa ang ghee mo
og_description: Nagsisimula ito bilang yogurt na pinamuo mula sa krema. Binabati ito ng Beast 2 at pinakakayumanggi ang mantekilya, at kamay ang gumagawa ng iba pa.
schema_image: images/howmade/brown.jpg
og_image: images/card-fil.jpg
og_image_alt: Isang kalderong tapos nang ghee, malalim at malinaw na ambar na may kaunting bula sa isang gilid
og_url: https://mindtensorml.github.io/ai-ghee/index-fil.html
skip_text: Dumiretso sa kung paano ito ginagawa
lang: fil
stem: index
locale: fil_PH
lang_label: Wika
mark: Ghee ng AI
nav_text: Ang mga Beast
nav_href: beasts-fil.html
nav_review: https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1
main_id: made
credit: Mula sa kusina ang mga larawan. Ang pagbati, ang mantekilya at ang maikling video ng pagbati ay mula 21 Nobyembre 2026, ang kalan at ang time-lapse ng pagkakayumanggi ay mula 22 Nobyembre, at ang garapon ay mula sa ikalawang batch noong Setyembre. Parehong iginuhit ang dalawang chart mula sa mga log ng Beast 2, na nasa GitHub kasama ng site.
contact_text: Mga tanong, mga pagwawasto, o kung may ganito ka na ring naitayo.
review_text: Mag-review ng garapon
footer_links: [May hawak kang garapon? Sabihin mo kung kumusta](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Privacy](privacy.html) · [Mga Tuntunin](terms.html)
follow_text: Sundan ang Beast 3
---

::: section.how aria-labelledby=h-how
::: div.how-text
{.kicker} Totoong pagkain mula sa totoong makina. Susunod ang Beast 3.

# Paano ginagawa ang ghee mo {#h-how}

{.lede} Nagsisimula ito bilang yogurt na pinamuo mula sa krema, kaya mas marami ang taba sa bawat kaldero. Isang makina sa kusina na tinatawag na Beast 2 ang gumagawa ng dalawang mahahabang trabaho, at alam nito kung kailan titigil.
:::
::: div.film role=group "aria-label=Ang luto sa apat na larawan"
!loop[Pagbati](images/howmade/churn-fly "Ang pulang stand mixer sa pinakamabilis na takbo habang naghihiwalay ang yogurt. Tumatalsik ang mapuputing guhit ng yogurt mula sa ilalim ng splash ring at tumatama sa ulo ng mixer" images/howmade/churn.jpg)
!loop[Mantekilya](images/howmade/churn-loop "Sa loob ng mangkok ng mixer, dilaw na mantekilyang nagkumpol sa palibot ng whisk sa manipis na buttermilk" images/howmade/butter.jpg)
!loop[Kayumanggi](images/howmade/browning-timelapse "Nakatanaw pababa sa kaldero habang natutunaw ang mantekilya, bumubula nang puti, lumilinaw hanggang maging ginto at nagiging kayumanggi, may pulang panghalo na umiikot sa ibabaw nito" images/howmade/brown-done.jpg)
![Garapon](images/howmade/jar.jpg "Isang de-klip na garapon ng maputlang dilaw at namuong ghee sa kahoy na barandilya, may QR code sa etiketa at ang salitang घ्यू")
:::
:::

::: section.steps-wrap "aria-label=Ang limang hakbang"
::: ol.steps
- **Yogurt** Krema na pinamuo para maging yogurt. Mas maraming taba, mas maraming mantekilya.
- **Pagbati** Ang Beast 2 mismo ang pumapatay sa mixer kapag humiwalay na ang mantekilya sa buttermilk.
- **Mantekilya** Hinuhugasan ng kamay.
- **Kayumanggi** Binabantayan ng Beast 2 ang bula at ito ang nagtatakda ng init. Pagkatapos ay pinapatay nito ang plate.
- **Garapon** Ibinubuhos ng kamay.
:::
:::

::: aside.jar aria-labelledby=h-jar
## Hawak mo ba ang isa sa mga garapon ko? {#h-jar}

Salamat. Ang mga garapon noong Agosto at Setyembre ay binati ng Beast 1, isang drill. Galing na sa Beast 2 ang mga sumunod.

[Sabihin mo sa akin kung ano ang lasa](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1)
:::

::: section.proof aria-labelledby=h-proof
## Dalawang sandali mula sa mga log {#h-proof}

{.lede} Binasa kada segundo, iginuhit nang eksakto ayon sa pagkakatala.

::: div.proofs
::: div.card
### Naramdaman nito ang paghiwalay ng mantekilya {#h-break}

![Lumalakas ang hila ng mixer habang lumalapot ang yogurt. Nang humiwalay ang mantekilya ay tumalon ang linya, at pinatay ng Beast 2 ang mixer nang 23:15:16 noong 21 Nobyembre.](images/howmade/churn-watts.svg "Chart ng lakas ng mixer mula 23:08 hanggang 23:15 noong 21 Nobyembre. Nasa mga 200 watts ito, umaakyat hanggang mga 320 habang lumalapot ang yogurt, humuhupa, saka tumatalon sa pinakamataas na 562 watts, at bumabagsak sa zero nang 23:15:16 nang patayin ng Beast 2 ang mixer"){.draw}
:::
::: div.card
### Ito mismo ang pumatay sa init {#h-off}

![Ang temperatura ng kaldero habang nagiging kayumanggi ang mantekilya noong 22 Nobyembre, habang pumipintig ang plate sa ilalim. Pinatay ng Beast 2 ang plate nang 11:48, at 229.6 °F (109.8 °C) ang basa ng probe.](images/howmade/brown-temp.svg "Chart ng temperatura ng kaldero mula 11:09 hanggang 11:48 noong 22 Nobyembre. Umaakyat ito mula 215 hanggang mga 232 °F at pumipirmi malapit sa 230 habang sumisindi at namamatay ang plate, at pagkatapos ay namamatay ang plate nang 11:48, 229.6 °F ang basa ng probe"){.draw}
:::
:::

{.local} Umandar ang program ng pagkakayumanggi sa isang maliit na computer sa tabi ng kalan. Hindi ito kumonekta sa internet kahit minsan.
:::

::: section.next aria-labelledby=h-next
## Susunod, ang Beast 3 {#h-next}

{.lede} Iisang kamera sa ibabaw ng kalan. Ginagawa na ito ngayon, sa parehong kusina, para matutunan ang isang kalan sa panonood dito habang nagluluto.

!follow
:::

::: section.more aria-labelledby=h-more
::: a.trio href=beasts.html aria-hidden=true tabindex=-1
![](images/beasts/beast1.jpg ""){.bare}
![](images/beasts/beast15.jpg ""){.bare}
![](images/beasts/beast2.jpg ""){.bare}
:::
## [Kilalanin ang mga Beast](beasts-fil.html) {#h-more}

Mula sa isang drill noong Agosto hanggang sa kalan noong Nobyembre. Ang buong kuwento, ang mga piyesa at ang wiring.
:::
