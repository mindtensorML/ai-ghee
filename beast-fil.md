---
output: beast-fil.html
layout: v3
title: Mga piyesa at wiring · Ghee ng AI
description: Kung saan gawa ang Beast 1, Beast 1.5 at Beast 2, paano ikinabit ang una, at ano ang kayang maramdaman ng bawat isa.
og_type: website
og_title: Mga piyesa at wiring
og_description: Isang drill sa sangkalan, at pagkatapos ay isang stand mixer na may power meter, relay at kamera. Ang mga piyesa, ang wiring at ang mga hinto.
schema_image: images/beast.jpg
og_image: images/card-fil.jpg
og_image_alt: Ang unang makina ng ghee, isang drill na nakaipit sa kahoy na tabla sa tabi ng kahon ng electronics
og_url: https://mindtensorml.github.io/ai-ghee/beast-fil.html
skip_text: Dumiretso sa mga piyesa
lang: fil
stem: beast
locale: fil_PH
lang_label: Wika
mark: Ghee ng AI
nav_text: Ang kuwento
nav_href: beasts-fil.html
main_id: parts
credit: Ang wiring diagram ay iginuhit ng sariling schematic script ng site mula sa mga piyesang talagang ginamit, at inalis dito ang mga larawan ng mga piyesa.
contact_text: Mga tanong, mga pagwawasto, o kung may ganito ka na ring naitayo.
review_text: Mag-review ng garapon
footer_links: [May hawak kang garapon? Sabihin mo kung kumusta](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Privacy](privacy.html) · [Mga Tuntunin](terms.html)
follow_text: Sundan ang Beast 3
---

::: div.opening
::: div.intro
# Mga piyesa at wiring

Lahat ng narito ay galing sa hardware o sa drawer ng kusina. Nasa ibaba kung saan gawa ang bawat makina, paano ikinabit ang una, at ano ang kayang maramdaman ng bawat isa.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Ang kayang maramdaman ng bawat isa {#h-senses}
:::
::: div.wide-table
::: table.senses
| Pandama | Beast 1 {nabuo Ago} | Beast 2 {nabuo 17 Nob} | Beast 1.5 {28 Okt hanggang 17 Nob} |
| Gaano kalakas humila ang motor | kuryente ng motor, sa 12 V | power meter sa saksakan | power meter sa saksakan |
| Temperatura ng kaldero | isang probe, habang nagluluto | thermocouple at isang probe | isang probe, saka isang thermocouple |
| Temperatura ng ibabaw | {.no} wala | infrared spot sensor | infrared spot sensor |
| Paningin | {.no} wala | kamera sa maliit na tripod | kamera |
| Pandinig | {.no} wala | mikropono | mikropono |
:::

:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, Agosto 2026

## Drill, sangkalan, kahon, pindutan {#h-b1}

![Ang buong Beast 1.](images/beast-wide.jpg "Ang Beast 1 sa counter ng kusina, ang drill sa clamp nito sa kahoy na tabla, ang malinaw na kahon ng electronics at isang Raspberry Pi sa ilalim"){.fig-r}

Isang cordless drill ang nagpapaikot. Hawak ito ng clamp na nakabolt sa isang sangkalan, at ang sangkalan ang nagpapanatiling nakahanay ang lahat sa ibabaw ng kaldero. Nasa malinaw na plastik na lalagyan ng pagkain ang electronics.

::: dl.parts
Motor | Cordless drill, nakaipit, pinaaandar nang mas mabagal sa buong bilis
Driver | BTS7960 H bridge sa apat na pin ng Pi
Sensor | INA260 current sensor, binabasa sa I2C
Pambati | Mga brasong matigas na kahoy at singsing na stainless sa bakal na shaft, pinagturnilyo
Kuryente | 12 V switch mode supply at 15 A na fuse
Utak | Raspberry Pi, nagtatala sa isang CSV file
Init | Hotplate sa sarili nitong setting na 250 °F (121 °C)
Probe | Probe ng temperatura sa kaldero habang nagluluto
Hinto | Isang malaking dilaw na pindutan, nakakabit nang tuwiran
:::

Hindi nakakabit sa Pi ang pindutan. Nasa loop ito ng motor at pinapatid ito, kaya walang depekto sa software ang makakakumbinsi ritong huwag tumigil. Ang kaya lang ng Pi ay makapansin. Kapag humihingi ito ng tatlumpung porsiyento at mas mababa sa dalawang daang milliamp ang iniuulat ng sensor, nalalaman nitong bukas ang loop at tumitigil na ito sa paghingi.
:::
![Ang makapal na linya ang loop ng motor. Magsimula sa supply at umikot sa fuse, sa dilaw na pindutan at sa current sensor, pagkatapos ay sa H bridge at sa drill. Ang H bridge at ang sensor lang ang kinakausap ng Pi, kaya gumagana ang pindutan kahit nag-crash ang Pi.](images/schematic-plain.svg "Wiring ng Beast 1. Isang Raspberry Pi ang nagpapaandar sa BTS7960 H bridge sa apat na signal wire at nagbabasa ng INA260 current sensor sa I2C. Ang 12 volt na supply, ang 15 amp na fuse, ang stop button at ang sensor ay magkakasunod sa loop ng motor, na hindi kailanman hinihipo ng Pi"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, Oktubre hanggang Nobyembre 2026

## Ang plano, saka ang kahon {#h-b2}

Sa plano ay wala na ang drill, at isang 690 W na KitchenAid ang nakakabit sa relay sa saksakan na kayang sindihan at patayin ng Pi. Ang kuryente ng motor sa 12 V na loop ang tanging naramdaman ng Beast 1, kaya isang power meter sa saksakan ang papalit dito. Bumabalik mula rito ang parehong kurba, kasama ang boltahe at power factor sa tabi nito.

Walang pulang pindutan sa plano. Nananatiling patay ang mga saksakan ng relay hanggang hingin ng Pi, at ang sariling lever ng mixer ang hintong hindi maaabot ng anumang software. May petsang 22 Oktubre ang plano ng pagbuo. Nabuo rin ang Beast 2 sa huli, isang piyesa sa bawat pagkakataon. Sa mixer muna ikinabit ang mga piyesa, bilang Beast 1.5. Noong 17 Nobyembre ay inilipat ko ang rig sa isang malaking plastik na kahon at pinalitan ang wiring nito, isang device sa bawat pagkakataon. Pagsapit ng 22 Nobyembre ay may power meter na ito, isang relay, isang thermocouple at isang probe sa kaldero, isang infrared spot sensor na kasama ng kamera sa iisang plate, at isang mikropono.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, 28 Oktubre hanggang 17 Nobyembre 2026

## Ang mixer, dinagdagan nang isa-isa {#h-b15}

Sa halip na buuin ang Beast 2 nang minsanan, ikinabit ko ang mga piyesa nito sa mixer na nasa counter na, isang device sa bawat pagkakataon.

::: dl.parts
Pambati | Ang parehong KitchenAid, sa relay
Init | 1100 W na coil plate, sa relay
Pandama | Power meter sa saksakan, probe at kalaunan ay thermocouple sa kaldero, infrared spot sensor, kamera, mikropono
Utak | Raspberry Pi 3
Panghalo | Clip-on na panghalo mula sa tindahan ng gamit sa kusina
:::

Ang watchdog ang unang ikinabit bago ang lahat. Kapag nakatodo ang sariling knob ng plate, puwedeng maiwang nakasindi ang init ng isang program na nag-crash. Kaya pinananatiling sariwa ng burner program ang isang heartbeat file, at may ikalawang program sa parehong Pi na pumapatay sa relay at nagpapatigil sa burner kapag hindi na-update ang heartbeat na iyon nang 10 segundo. Sa mga pagsubok ay naputol nito ang relay sa loob ng labing-isang segundo sa bawat pagkakataon. Kapag nag-restart ang Pi mismo, may isang linya sa boot settings nito na nagpapanatiling low ang pin ng relay mula sa pinakaunang sandali. Kaya patay ang plate hanggang may humingi nito.

Gumagana sa watt ang hinto ng pambati. Lumalakas ang hila ng mixer habang lumalapot ang yogurt, kaya hinihintay ng hinto na umakyat ang lakas at pumatag, saka nito pinapatay ang mixer. Inihambing ko ito pagkatapos sa apat na batch na pinatigil ko sa pakikinig. Tumama ito sa pagitan ng 2 at 11 segundo mula sa paghinto ko, at 4.8 segundo ang layo nito sa karaniwan.

Nagbibilang nang tuloy-tuloy ang hinto ng ghee ng pagkakayumanggi, mula sa oras at temperatura nang magkasama, at pinapatay nito ang plate sa 7.5. Minuto sa 248 °F (120 °C) ang yunit ng bilang, kaya mas maliit ang halaga ng mas malamig na minuto, at sa 7.5 natapos ang mga pinakamagaling kong batch. Noong 22 Nobyembre, nang nailipat na ang rig sa kahon ng Beast 2, ginawa nito iyon nang mag-isa nang 11:48:28.

Lahat ng iyon ay tumatakbo sa Pi sa kusina at patuloy na tumatakbo kahit mawala ang Wi-Fi. Iba si Claude. Tumatakbo ito sa mga server ng Anthropic, kaya noong 22 Nobyembre ay kinailangan ng internet ang bahaging sumulat at nagsimula ito ng mga program. Hindi na kailangan ng internet ang mga program na iniwan nito sa Pi, at ganoon din ang pagdama, ang mga hinto at ang watchdog.
:::
:::
