---
output: beast-rw.html
layout: v3
title: Ibice n'insinga · AI Ghee
description: Icyo Beast 1, Beast 1.5 na Beast 2 zari zigizwe na cyo, uko iya mbere yari ihujwe n'insinga, n'icyo buri imwe yashoboraga kumva.
og_type: website
og_title: Ibice n'insinga
og_description: Perceuse iri ku rubaho rw'igikoni, hanyuma mixer ifite compteur y'amashanyarazi, relais na caméra. Ibice, insinga n'uburyo bwo guhagarara.
schema_image: images/beast.jpg
og_image: images/card-rw.jpg
og_image_alt: Imashini ya mbere ya ghee, perceuse ifatirijwe ku rubaho rw'ibiti iruhande rw'agasanduku k'électronique
og_url: https://mindtensorml.github.io/ai-ghee/beast-rw.html
skip_text: Simbukira ku bice
lang_label: Ururimi
lang: rw
stem: beast
locale: rw_RW
mark: AI Ghee
nav_text: Inkuru
nav_href: beasts-rw.html
main_id: parts
credit: Igishushanyo cy'insinga cyakozwe na script y'uru rubuga ubwayo, gihereye ku bice byakoreshejwe koko, amafoto y'ibice akurwamo.
contact_text: Ibibazo, amakosa, cyangwa niba na we wubatse imwe nk'iyi.
review_text: Tanga igitekerezo ku icupa
footer_links: [Ufite icupa? Mbwira uko ryari rimeze](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Ibanga](privacy.html) · [Amabwiriza](terms.html)
follow_text: Kurikira Beast 3
---

::: div.opening
::: div.intro
# Ibice n'insinga

Ibintu byose biri hano byavuye mu iduka ry'ibikoresho cyangwa mu tiroire y'igikoni. Hepfo hari icyo buri mashini yubatswemo, uko iya mbere yahujwe n'insinga, n'icyo buri imwe yashoboraga kumva.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Icyo buri imwe yashoboraga kumva {#h-senses}
:::
::: div.wide-table
::: table.senses
| Ubushobozi | Beast 1 {yubatswe muri Kanama} | Beast 2 {yubatswe ku wa 17 Ugushyingo} | Beast 1.5 {28 Ukwakira kugeza 17 Ugushyingo} |
| Imbaraga moteur ikoresha | courant ya moteur, ku ruhande rwa 12 V | compteur y'amashanyarazi | compteur y'amashanyarazi |
| Ubushyuhe bw'inkono | sonde, mu guteka | thermocouple na sonde | sonde, hanyuma thermocouple |
| Ubushyuhe bw'ubuso | {.no} oya | capteur ya infrarouge ipima ahantu hamwe | capteur ya infrarouge ipima ahantu hamwe |
| Kubona | {.no} oya | caméra kuri trépied ntoya | caméra |
| Kumva amajwi | {.no} oya | micro | micro |
:::

:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, Kanama 2026

## Perceuse, urubaho, agasanduku, buto {#h-b1}

![Beast 1 yose uko yakabaye.](images/beast-wide.jpg "Beast 1 ku meza y'igikoni, perceuse mu cyuma kiyifashe ku rubaho rw'ibiti, agasanduku kabonerana k'électronique na Raspberry Pi hasi"){.fig-r}

Perceuse ya batiri ni yo izunguruka. Ifashwe n'icyuma gifungiye ku rubaho rw'igikoni, kandi urwo rubaho ni rwo rugumisha byose ku murongo hejuru y'inkono. Électronique iba mu gasanduku ka plastiki k'ibiryo kabonerana.

::: dl.parts
Moteur | Perceuse ya batiri, ifatirijwe, ikora munsi cyane y'umuvuduko wayo wose
Igenzura | Pont H ya BTS7960 kuri pin enye za Pi
Capteur | Capteur ya courant INA260, isomwa hakoreshejwe I2C
Igicundo | Amaboko y'ibiti bikomeye n'umukandara wa inox ku nkoni y'icyuma, bifatanyijwe vis
Amashanyarazi | Alimentation ya 12 V yo mu bwoko bwa switch mode na fusible ya 15 A
Ubwonko | Raspberry Pi, yandika mu dosiye ya CSV
Ubushyuhe | Réchaud kuri 250 °F yayo bwite, ni ukuvuga 121 °C
Sonde | Sonde y'ubushyuhe mu nkono mu gihe cyo guteka
Guhagarika | Buto imwe nini y'umuhondo, ihujwe n'insinga gusa
:::

Buto ntabwo ihujwe na Pi na gato. Iba mu ruziga rwa moteur kandi ni yo irucamo, bityo nta kosa ryo muri logiciel rishobora kuyibuza guhagarika. Icyo Pi ishobora ni ukubimenya gusa. Niba isaba mirongo itatu ku ijana naho capteur ikerekana munsi ya milliampères magana abiri, Pi imenya ko uruziga rufunguye, igahagarika gusaba.
:::
![Umurongo munini ni uruziga rwa moteur. Tangirira kuri alimentation, uzenguruke unyuze kuri fusible, kuri buto y'umuhondo no kuri capteur ya courant, hanyuma kuri pont H no kuri perceuse. Pi ivugana na pont H na capteur gusa, ni yo mpamvu gukanda buto bikora n'iyo Pi yaba yahagaze.](images/schematic-plain.svg "Uko Beast 1 ihujwe n'insinga. Raspberry Pi iyobora pont H ya BTS7960 inyuze mu nsinga enye za signal, kandi isoma capteur ya courant INA260 inyuze kuri I2C. Alimentation ya 12 V, fusible ya 15 A, buto yo guhagarika na capteur biri ku murongo umwe mu ruziga rwa moteur, uruziga Pi idakoraho na rimwe"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, Ukwakira kugeza Ugushyingo 2026

## Gahunda, hanyuma isanduku {#h-b2}

Muri gahunda, perceuse ivaho maze KitchenAid ya 690 W igashyirwa kuri relais y'amashanyarazi yo ku rukuta, Pi ishobora gucana no kuzimya. Courant ya moteur ku ruziga rwa 12 V ni cyo kintu cyonyine Beast 1 yashoboraga kumva, bityo compteur y'amashanyarazi ifata umwanya wayo. Itanga umurongo umwe n'uwa mbere, hamwe na voltage na facteur de puissance iruhande rwawo.

Muri gahunda nta buto y'umutuku yarimo. Prises za relais zihora zitarimo amashanyarazi kugeza Pi izisabye, kandi levier ya mixer ubwayo ni uburyo bwo guhagarika nta logiciel ishobora kugeraho. Gahunda yo kubaka yanditswe ku wa 22 Ukwakira. Amaherezo Beast 2 yarubatswe, igice ku kindi. Ibice byabanje gushyirwa kuri mixer, ari yo Beast 1.5, maze ku wa 17 Ugushyingo nimurira rig mu isanduku nini ya plastiki, nongera kuyihuza n'insinga igikoresho kimwe kimwe. Ku wa 22 Ugushyingo yari ifite compteur y'amashanyarazi, relais, thermocouple na sonde mu nkono, capteur ya infrarouge ipima ahantu hamwe iri ku kibaho kimwe na caméra, na micro.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, 28 Ukwakira kugeza 17 Ugushyingo 2026

## Mixer, igice kimwe kimwe {#h-b15}

Aho kubaka Beast 2 icyarimwe, nongeye ibice byayo kuri mixer yari isanzwe ku meza, igikoresho kimwe kimwe.

::: dl.parts
Gucunda | KitchenAid ya mbere nyine, kuri relais
Ubushyuhe | Réchaud ya résistance ya 1100 W, kuri relais
Kumva | Compteur y'amashanyarazi, sonde hanyuma thermocouple mu nkono, capteur ya infrarouge ipima ahantu hamwe, caméra, micro
Ubwonko | Raspberry Pi 3
Kuvanga | Akuma ko kuvanga gafatirwa ku nkono, kaguzwe mu iduka ry'ibikoresho by'igikoni
:::

Watchdog ni yo yashyizweho mbere y'ibindi byose. Kubera ko bouton ya réchaud ubwayo iba iri ku ngufu zose, porogaramu igize ikibazo igahagarara yashoboraga gusiga umuriro waka. Ni yo mpamvu porogaramu y'umuriro ihora ivugurura dosiye ya heartbeat. Porogaramu ya kabiri iri kuri iyo Pi ihatira relais kuzima, ikanahagarika porogaramu y'umuriro, iyo heartbeat imaze amasegonda 10 itavuguruwe. Mu igerageza, buri gihe yaciye relais mu masegonda atarenze cumi n'umwe. Pi ubwayo iramutse yongeye gutangira, umurongo umwe mu igenamiterere ryayo ryo gutangira ugumisha pin ya relais hasi kuva ako kanya ka mbere, bityo réchaud ikaguma izimye kugeza hari ikiyisabye.

Guhagarika gucunda bishingiye kuri watts. Mixer ikoresha imbaraga nyinshi uko ikivuguto kigenda kirushaho gufata, bityo porogaramu itegereza ko ingufu zizamuka zikagera aho zidahinduka, hanyuma ikazimya mixer. Igihe nayigereranyaga nyuma n'ibikorwa bine nari narahagaritse nkoresheje ugutwi, yahagararaga hagati y'amasegonda 2 na 11 uvuye aho jye nahagaritse, ku kigereranyo amasegonda 4.8.

Guhagarika ghee bibara uko guhinduka ikigina kugenda, bihereye ku gihe n'ubushyuhe icyarimwe, kandi bizimya réchaud umubare ugeze kuri 7.5. Umubare ubarwa mu minota kuri 248 °F, ni ukuvuga 120 °C, bityo umunota ukonje kurushaho ubarwa nk'aho ari muto. Kandi 7.5 ni ho ibikorwa byanjye byiza kurusha ibindi byarangiriye. Ku wa 22 Ugushyingo, rig imaze kwimurirwa mu isanduku ya Beast 2, yabikoze ubwayo saa 11:48:28.

Ibyo byose bikorera kuri Pi iri mu gikoni, kandi bikomeza gukora n'iyo Wi-Fi ivuyeho. Claude yo ni ukundi. Ikorera kuri serveurs za Anthropic, bityo ku wa 22 Ugushyingo, igice cyo kwandika no gutangiza porogaramu cyari gikeneye internet. Porogaramu yasize kuri Pi ntizikeneye internet, kandi no kumva, guhagarika na watchdog ntibiyikeneye.
:::
:::
