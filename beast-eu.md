---
output: beast-eu.html
layout: v3
title: Piezak eta kableatua · AA-ghee
description: Beast 1, Beast 1.5 eta Beast 2 zerez eginda zeuden, lehenengoa nola kableatu zen, eta bakoitzak zer senti zezakeen.
og_type: website
og_title: Piezak eta kableatua
og_description: Ebakitzeko ohol baten gaineko zulagailu bat, eta gero potentzia-neurgailua, errelea eta kamera dituen oragailu bat. Piezak, kableatua eta gelditzeko moduak.
schema_image: images/beast.jpg
og_image: images/card-eu.jpg
og_image_alt: Ghee egiteko lehen makina, egurrezko ohol bati estukailuz lotutako zulagailu bat elektronika-kutxa baten ondoan
og_url: https://mindtensorml.github.io/ai-ghee/beast-eu.html
skip_text: Piezetara joan
lang: eu
stem: beast
locale: eu_ES
lang_label: Hizkuntza
mark: AA-ghee
nav_text: Istorioa
nav_href: beasts-eu.html
main_id: parts
credit: Kableatuaren marrazkia webgunearen beraren eskema-scriptak egin zuen, benetan erabilitako piezetatik abiatuta eta piezen irudiak kenduta.
contact_text: Galderak, zuzenketak, edo zuk zeuk horrelako bat eraiki duzu.
review_text: Baloratu potoa
footer_links: [Potoa duzu eskuan? Esadazu nolakoa zen](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Pribatutasuna](privacy.html) · [Baldintzak](terms.html)
follow_text: Jarraitu Beast 3
---

::: div.opening
::: div.intro
# Piezak eta kableatua

Hemengo guztia burdindegi batetik edo sukaldeko tiradera batetik etorri zen. Behean dago makina bakoitza zerez eraiki zen, lehenengoa nola kableatu zen eta bakoitzak zer senti zezakeen.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Bakoitzak zer senti zezakeen {#h-senses}
:::
::: div.wide-table
::: table.senses
| Zentzumena | Beast 1 {eraikia abuztuan} | Beast 2 {eraikia azaroaren 17an} | Beast 1.5 {urriaren 28tik azaroaren 17ra} |
| Motorrak zenbat tiratzen duen | motorraren korrontea, 12 V-ko aldean | sareko potentzia-neurgailua | sareko potentzia-neurgailua |
| Lapikoaren tenperatura | zunda bat, egostean | termopare bat eta zunda bat | zunda bat, gero termopare bat |
| Azalaren tenperatura | {.no} ez | infragorri-sentsore puntuala | infragorri-sentsore puntuala |
| Ikusmena | {.no} ez | kamera tripode txiki batean | kamera |
| Entzumena | {.no} ez | mikrofonoa | mikrofonoa |
:::

:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, 2026ko abuztua

## Zulagailua, ohola, kutxa, botoia {#h-b1}

![Beast 1 osorik.](images/beast-wide.jpg "Beast 1 sukaldeko mahaigainean, zulagailua bere estukailuan egurrezko oholaren gainean, elektronika-kutxa gardena eta Raspberry Pi bat oinarrian"){.fig-r}

Bateriazko zulagailu batek egiten du biraketa, ebakitzeko ohol bati torlojuz lotutako estukailu batean eutsita. Oholak dena lerrokatuta mantentzen du lapikoaren gainean. Elektronika janari-ontzi garden batean dago.

::: dl.parts
Motorra | Bateriazko zulagailua, estututa, abiadura osotik oso behera
Gidaria | BTS7960 H zubia, Pi-aren lau pinetan
Sentsorea | INA260 korronte-sentsorea, I2C bidez irakurria
Irabiagailua | Zur gogorrezko besoak eta altzairu herdoilgaitzezko uztai bat altzairuzko ardatzean, torlojuz lotuta
Elikadura | 12 V-ko iturri komutatua eta 15 A-ko fusiblea
Burmuina | Raspberry Pi, CSV fitxategi batean erregistratzen
Beroa | Plaka elektrikoa, bere 250 °F-ko (121 °C) doikuntzan
Zunda | Tenperatura-zunda bat lapikoan, egostean
Gelditzea | Botoi hori handi bat, zuzenean kableatua
:::

Botoia ez dago Pi-ari kableatuta inondik ere. Motorraren begiztan dago eta begizta eteten du, beraz softwareko akats batek ezin du konbentzitu ez gelditzeko. Pi-ak konturatu besterik ezin du egin. Ehuneko hogeita hamar eskatzen badu eta sentsoreak berrehun miliampere baino gutxiago ematen badu, begizta irekita dagoela ondorioztatzen du eta eskatzeari uzten dio.
:::
![Lerro lodia motorraren begizta da. Hasi iturrian eta egin bira fusiblean, botoi horian eta korronte-sentsorean zehar, eta gero H zubira eta zulagailura. Pi-ak H zubiarekin eta sentsorearekin bakarrik hitz egiten du, eta horregatik funtzionatzen du botoiak Pi-a blokeatuta badago ere.](images/schematic-plain.svg "Beast 1-en kableatua. Raspberry Pi batek BTS7960 H zubi bat gidatzen du lau seinale-kableren bitartez eta INA260 korronte-sentsore bat irakurtzen du I2C bidez. 12 volteko iturri bat, 15 anpereko fusible bat, gelditze-botoia eta sentsorea seriean daude motorraren begiztan, eta Pi-ak ez du inoiz begizta hori ukitzen"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, 2026ko urritik azarora

## Plana, eta gero kutxa {#h-b2}

Planean zulagailua desagertu egiten da, eta 690 W-ko KitchenAid bat Pi-ak komuta dezakeen sareko errele batean jartzen da. 12 V-ko begizta bateko motor-korrontea izan zen Beast 1-ek senti zezakeen gauza bakarra, beraz sareko potentzia-neurgailu batek hartzen du haren lekua. Kurba bera itzultzen da hortik, tentsioa eta potentzia-faktorea ondoan dituela.

Planean ez zegoen botoi gorririk. Errelearen hartuneak hilda daude Pi-ak eskatu arte, eta oragailuaren palanka bera da softwareak iritsi ezin duen etena. Eraikuntza-planak urriaren 22ko data du. Azkenean Beast 2 eraiki egin zen, pieza bat aldi bakoitzean. Piezak oragailura joan ziren lehenik, Beast 1.5 gisa, eta azaroaren 17an muntaia plastikozko kutxa handi batera eraman nuen eta berriro kableatu nuen, gailu bat aldi bakoitzean. Azaroaren 22rako potentzia-neurgailu bat zuen, errele bat, termopare bat eta zunda bat lapikoan, kamerarekin euskarri-plaka bera partekatzen zuen infragorri-sentsore puntual bat, eta mikrofono bat.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, 2026ko urriaren 28tik azaroaren 17ra

## Oragailua, pieza bat aldi bakoitzean {#h-b15}

Beast 2 bat-batean eraiki beharrean, haren piezak mahaigainean lehendik zegoen oragailuari gehitu nizkion, gailu bat aldi bakoitzean.

::: dl.parts
Irabiagailua | KitchenAid bera, errelean
Beroa | 1100 W-ko erresistentzia-plaka, errelean
Zentzumenak | Sareko potentzia-neurgailua, zunda bat eta geroago termopare bat lapikoan, infragorri-sentsore puntual bat, kamera bat, mikrofono bat
Burmuina | Raspberry Pi 3
Eragitea | Sukalde-denda bateko pintzadun eragingailu bat
:::

Zaintzailea jarri zen lehenik, beste ezer baino lehen. Plakaren kontrol-botoia goi-goian dagoela, blokeatutako programa batek beroa piztuta utz zezakeen. Horregatik, erretzailearen programak bihotz-taupada fitxategi bat freskatzen du etengabe, eta Pi bereko bigarren programa batek errelea itzaltzera behartzen du eta erretzailea gelditzen du bihotz-taupada hori 10 segundoz zahartzen bada. Probetan, hamaika segundo baino lehen moztu zuen errelea aldi guztietan. Pi-a bera berrabiarazten bada, abio-ezarpenetako lerro batek errelearen pina behean eusten du lehen unetik, eta plaka itzalita geratzen da zerbaitek eskatu arte.

Irabiatzearen gelditzea watt-etan oinarritzen da. Jogurta loditu ahala, oragailuak indar handiagoa behar du. Horregatik, potentzia igo eta egonkortu arte itxaroten du gelditzeak, eta gero oragailua itzaltzen du. Gero belarriz gelditutako lau sortarekin alderatu nuen. Nire gelditzetik 2 eta 11 segundo artera geratu zen, batez beste 4,8 segundora.

Gheearen gelditzeak marroitzearen kontaketa jarraitua darama, denboratik eta tenperaturatik batera kalkulatua, eta plaka itzaltzen du 7,5ean. Kontaketa 248 °F-ko minututan egiten da, beraz minutu hotzago batek gutxiago balio du, eta nire sortarik onenak 7,5ean amaitu ziren. Azaroaren 22an, muntaia Beast 2-ren kutxara eramanda zegoela, bere kabuz egin zuen hori, 11:48:28an.

Hori guztia sukaldeko Pi-an dabil, eta wifia erortzen denean ere jarraitzen du. Claude bestelakoa da. Anthropicen zerbitzarietan dabil, beraz azaroaren 22an programak idatzi eta abiarazteko zatiak internet behar izan zuen. Pi-an utzi zituen programek ez dute behar, ezta sentsoreek, gelditzeek edo zaintzaileak ere.
:::
:::
