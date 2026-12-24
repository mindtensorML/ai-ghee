---
output: beast-lg.html
layout: v3
title: Ebitundu n'okuyunga waya · AI Ghee
description: Beast 1, Beast 1.5 ne Beast 2 zaakolebwa mu ki, engeri esooka gye yayungibwamu waya, ne buli emu kye yasobola okuwulira.
og_type: website
og_title: Ebitundu n'okuyunga waya
og_description: Drill ku lubaawo olusalirako, oluvannyuma mixer eriko power meter, relay ne kamera. Ebitundu, waya, n'engeri buli kimu gye kyayimirizibwanga.
schema_image: images/beast.jpg
og_image: images/card-lg.jpg
og_image_alt: Ekyuma ky'omuzigo ekyasooka, drill enywezeddwa ku lubaawo olw'omuti okumpi n'essanduuko ya electronics
og_url: https://mindtensorml.github.io/ai-ghee/beast-lg.html
skip_text: Genda ku bitundu
lang: lg
stem: beast
locale: lg_UG
lang_label: Olulimi
mark: AI Ghee
nav_text: Olugero
nav_href: beasts-lg.html
main_id: parts
credit: Ekifaananyi ky'okuyunga waya kyakubibwa script ya schematic ey'omukutu guno, okuva ku bitundu ebyakozesebwa ddala, nga ebifaananyi by'ebitundu biggyiddwamu.
contact_text: Ebibuuzo, ensobi ze wasanze, oba nga naawe wazimba ekifaanana nga kino.
review_text: Wa endowooza ku ccupa
footer_links: [Olina eccupa? Mbuulira bwe gyali](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Ebyekyama](privacy.html) · [Obukwakkulizo](terms.html)
follow_text: Goberera Beast 3
---

::: div.opening
::: div.intro
# Ebitundu n'okuyunga waya

Buli kimu wano kyava mu dduuka ly'ebyuma oba mu kabada k'omu ffumbiro. Wansi waliwo buli kyuma kye kyazimbibwamu, engeri ekisooka gye kyayungibwamu waya, ne buli kimu kye kyasobola okuwulira.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Buli kimu kye kyasobola okuwulira {#h-senses}
:::
::: div.wide-table
::: table.senses
| Okuwulira | Beast 1 {yazimbibwa Agusito} | Beast 2 {yazimbibwa 17 Novemba} | Beast 1.5 {28 Okitobba okutuuka 17 Novemba} |
| Motor bw'esika ennyo | current ya motor, ku ludda lwa 12 V | power meter ku masannyalaze ag'ekisenge | power meter ku masannyalaze ag'ekisenge |
| Ebbugumu mu ntamu | probe, nga efumba | thermocouple ne probe | probe, oluvannyuma thermocouple |
| Ebbugumu ku ngulu | {.no} nedda | sensor ya infrared | sensor ya infrared |
| Amaaso | {.no} nedda | kamera ku kantu ak'amagulu asatu | kamera |
| Amatu | {.no} nedda | maayikolofooni | maayikolofooni |
:::
:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, Agusito 2026

## Drill, olubaawo, essanduuko, ebbatani {#h-b1}

![Beast 1 yonna.](images/beast-wide.jpg "Beast 1 ku kaawunta y'omu ffumbiro, drill mu clamp yaayo ku lubaawo olw'omuti, essanduuko entangaavu erimu electronics ne Raspberry Pi wansi"){.fig-r}

Drill ya bbaatule y'ekola okwetooloola. Ekwatiddwa mu clamp enywezeddwa ku lubaawo olusalirako, olukuuma buli kimu nga kyenkanankana waggulu w'entamu. Electronics ziri mu ssanduuko ya pulasitiika entangaavu ey'emmere.

::: dl.parts
Motor | Drill ya bbaatule, mu clamp, ng'ekola wansi nnyo w'amaanyi gaayo gonna
Driver | H bridge ya BTS7960 ku pini nnya eza Pi
Sensor | Sensor ya current eya INA260, esomebwa ng'eyita mu I2C
Ekisundo | Emikono gy'omuti omukalubo n'olukoba lwa stainless ku muggo gw'ekyuma, nga binywezeddwa ne sikuluvu
Amasannyalaze | Supply ya 12 V eya switch mode ne fyuuzi ya 15 A
Obwongo | Raspberry Pi, ng'ewandiika mu fayiro ya CSV
Ebbugumu | Hotplate ku 250 °F eyagiteereddwako, kwe kugamba 121 °C
Probe | Probe y'ebbugumu mu ntamu nga efumba
Okuyimiriza | Ebbatani limu eddene erya kyenvu, eriyungiddwa butereevu
:::

Ebbatani teriyungiddwa ku Pi n'akatono. Liri mu loop ya motor era likutula loop eyo, kale tewali nsobi ya software esobola kulisendasenda obutayimiriza. Pi esobola kukimanya kyokka. Bw'esaba ebitundu 30 ku kikumi ate sensor n'eddamu nti current eri wansi wa 200 mA, etegeera nti loop nzigule, n'elekera awo okusaba.
:::
![Olunyiriri olugazi ye loop ya motor. Tandikira ku supply, oyitire mu fyuuzi, mu bbatani erya kyenvu ne mu sensor ya current, oluvannyuma mu H bridge ne mu drill. Pi eyogera ne H bridge ne sensor byokka, era eyo y'ensonga lwaki okunyiga ebbatani kukola ne bwe Pi eba ng'ekwamye.](images/schematic-plain.svg "Okuyunga waya kwa Beast 1. Raspberry Pi efuga H bridge ya BTS7960 ng'eyita mu waya nnya eza signal, era esoma sensor ya current eya INA260 ng'eyita mu I2C. Supply ya volt 12, fyuuzi ya amp 15, ebbatani ery'okuyimiriza ne sensor biri ku lunyiriri lumu mu loop ya motor, Pi gy'etakwatako n'akatono"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, Okitobba okutuuka Novemba 2026

## Enteekateeka, n'oluvannyuma essanduuko {#h-b2}

Mu nteekateeka drill evaawo, mixer ya KitchenAid ya 690 W n'etuula ku relay y'amasannyalaze ag'ekisenge Pi gy'esobola okukoleeza n'okuzikiza. Current ya motor ku loop ya 12 V ye yali ekintu kyokka Beast 1 kye yasobola okuwulira, kale power meter ku masannyalaze ag'ekisenge y'etwala ekifo kyayo. Enkula y'emu ekomawo okuva mu yo, nga voltage ne power factor bigattiddwako.

Mu nteekateeka temwali bbatani erya kimyufu. Outlets za relay zisigala nga tezirina masannyalaze okutuusa Pi lw'ezisaba, ate lever ya mixer yennyini kye kiyimiriza software yonna ky'etasobola kutuukako. Enteekateeka y'okuzimba eriko olunaku 22 Okitobba. Ku nkomerero Beast 2 yazimbibwa, ekitundu ku kitundu. Ebitundu byasooka kugattibwa ku mixer, nga eno ye Beast 1.5. Nga 17 Novemba ne nsengula ekyuma ne nkissa mu ssanduuko ennene eya pulasitiika, ne nddamu okuyunga waya ku buli kyuma kimu ku kimu. Nga 22 Novemba kyali kirina power meter, relay, thermocouple ne probe mu ntamu, sensor ya infrared ng'egabana ekipande ne kamera, ne maayikolofooni.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, 28 Okitobba okutuuka 17 Novemba 2026

## Mixer, ekitundu kimu kimu {#h-b15}

Mu kifo ky'okuzimba Beast 2 omulundi gumu, ebitundu byayo nnabigattanga ku mixer eyali edda ku kaawunta, kimu ku kimu.

::: dl.parts
Okusunda | KitchenAid y'emu, ku relay
Ebbugumu | Hotplate ya koyilo ya 1100 W, ku relay
Okuwulira | Power meter ku masannyalaze ag'ekisenge, probe era oluvannyuma thermocouple mu ntamu, sensor ya infrared, kamera, maayikolofooni
Obwongo | Raspberry Pi 3
Okutabula | Ekitabuzi ekinywezebwa ku mugo, okuva mu dduuka ly'ebintu by'omu ffumbiro
:::

Watchdog ye yasooka okuteekebwamu nga tewannaba kirala kyonna. Ng'ekikyusa kya hotplate kyennyini kiri ku maanyi gonna, pulogulaamu eyandikwamye yandirese ebbugumu nga likoledde. Kale pulogulaamu efuga hotplate ezza buggya fayiro ya heartbeat buli kaseera, ate pulogulaamu eyookubiri ku Pi y'emu n'ezikiza relay era n'eyimiriza pulogulaamu ya hotplate singa heartbeat eyo emala ssekonda 10 nga tezziddwa buggya. Mu kugezesa yasala relay mu ssekonda ezitasukka kkumi n'emu buli mulundi. Pi yennyini bw'eddamu okutandika, olunyiriri mu nteekateeka zaayo ez'okutandika lukuuma pini ya relay wansi okuva ku kaseera akasooka, kale hotplate esigala nga nzikize okutuusa ekintu lwe kigisaba.

Okuyimiriza okusunda kukola ku watts. Mixer ekozesa amaanyi mangi nga yogati bw'egenda ekwafuwala, kale kulindirira amaanyi galinnye ne gatereera, olwo ne kuzikiza mixer. Bwe nnakugeraageranya oluvannyuma ku mirundi ena gye nnali nnayimiriza nga mpuliriza, kwayimiriza wakati wa ssekonda 2 ne 11 okuva ku we nnayimiriza nze, nga ku kigero ssekonda 4.8.

Okuyimiriza omuzigo kubala okufuuka bbulawuni, nga kukozesa obudde n'ebbugumu awamu, era kuzikiza hotplate ku 7.5. Okubala kuli mu ddakiika ku 248 °F, kwe kugamba 120 °C, kale eddakiika ey'ebbugumu eritono ebalibwa ng'entono, era 7.5 we waakoma emirundi gyange egyasinga obulungi. Nga 22 Novemba, ng'ekyuma kimaze okusengulwa mu ssanduuko ya Beast 2, kwakikola kwokka ku 11:48:28.

Ebyo byonna bikola ku Pi eri mu ffumbiro, era bigenda mu maaso n'okukola ne Wi-Fi bw'evaako. Claude wa njawulo. Akolera ku servers za Anthropic, kale nga 22 Novemba ekitundu mwe yawandiikira n'atandika pulogulaamu kyali kyetaaga yintaneeti. Pulogulaamu ze yaleka ku Pi tezigyetaaga, era bwe kityo bwe kiri n'okuwulira, okuyimiriza ne watchdog.
:::
:::
