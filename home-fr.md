---
output: index-fr.html
layout: home
extra_stylesheet: home.css
title: Comment est fait votre ghee · Ghee IA
description: De la crème qu'on fait prendre en yaourt, puis un bocal de ghee. Beast 2, une machine de cuisine, baratte le yaourt et fait brunir le beurre. Tout le reste se fait à la main.
og_type: website
og_title: Comment est fait votre ghee
og_description: Tout commence par un yaourt fait avec de la crème. Beast 2 le baratte et fait brunir le beurre, et le reste se fait à la main.
schema_image: images/howmade/brown.jpg
og_image: images/card-fr.jpg
og_image_alt: La première machine à ghee, une perceuse serrée sur une planche en bois à côté d'une boîte d'électronique, avec les mots Fait par l'IA Ghee
og_url: https://mindtensorml.github.io/ai-ghee/index-fr.html
skip_text: Aller à la fabrication
lang: fr
stem: index
locale: fr_FR
lang_label: Langue
mark: Ghee IA
nav_text: Les Beasts
nav_href: beasts-fr.html
nav_review: https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1
main_id: made
credit: Les photos ont été prises dans la cuisine. La baratte, le beurre et la vidéo du barattage datent du 21 novembre 2026, le fourneau et la vidéo du brunissement en accéléré du 22 novembre, et le bocal de la deuxième fournée, en septembre. Les deux graphiques sont tracés à partir des logs de Beast 2, publiés sur GitHub avec le site.
contact_text: Des questions, des corrections, ou vous en avez construit un vous aussi.
review_text: Donner un avis
footer_links: [Vous avez un bocal ? Dites-moi comment il était](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Confidentialité](privacy.html) · [Conditions](terms.html)
follow_text: Suivre Beast 3
---

::: section.how aria-labelledby=h-how
::: div.how-text
{.kicker} De la vraie cuisine, par une vraie machine. Prochaine étape, Beast 3.

# Comment est fait votre ghee {#h-how}

{.lede} Tout commence par un yaourt, fait avec de la crème pour que chaque pot soit plus riche en matière grasse. Une machine de cuisine baptisée Beast 2 se charge des deux longues étapes, et elle sait quand s'arrêter.
:::
::: div.film role=group "aria-label=La cuisson en quatre photos"
!loop[Barattage](images/howmade/churn-fly "Le robot pâtissier rouge à pleine vitesse au moment où le yaourt tranche. Des traînées blanches de yaourt jaillissent sous l'anneau anti-éclaboussures et aspergent la tête du robot" images/howmade/churn.jpg)
!loop[Beurre](images/howmade/churn-loop "Dans le bol du robot, du beurre jaune aggloméré autour du fouet, dans un babeurre léger" images/howmade/butter.jpg)
!loop[Brunissement](images/howmade/browning-timelapse "Vue plongeante dans la casserole. Le beurre fond, mousse en blanc, devient doré et limpide puis brunit, pendant qu'un agitateur rouge tourne à la surface" images/howmade/brown-done.jpg)
![Bocal](images/howmade/jar.jpg "Un bocal à clip rempli de ghee figé jaune pâle sur une rambarde en bois, avec une étiquette imprimée d'un QR code et du mot घ्यू")
:::
:::

::: section.steps-wrap "aria-label=Les cinq étapes"
::: ol.steps
- **Yaourt** De la crème qu'on laisse prendre en yaourt. Plus de matière grasse, donc plus de beurre.
- **Barattage** Beast 2 arrête le robot toute seule quand le beurre se sépare du babeurre.
- **Beurre** Lavé à la main.
- **Brunissement** Beast 2 surveille la mousse et règle la chaleur. Puis elle coupe la plaque.
- **Bocal** Mis en bocal à la main.
:::
:::

::: aside.jar aria-labelledby=h-jar
## Vous tenez un de mes bocaux ? {#h-jar}

Merci. Les bocaux d'août et de septembre ont été barattés par Beast 1, une perceuse. Les suivants viennent de Beast 2.

[Dites-moi quel goût il avait](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1)
:::

::: section.proof aria-labelledby=h-proof
## Deux moments tirés des logs {#h-proof}

{.lede} Relevés une fois par seconde, tracés exactement tels qu'ils ont été enregistrés.

::: div.proofs
::: div.card
### Elle a senti le beurre lâcher {#h-break}

![Le robot force davantage à mesure que le yaourt épaissit. Quand le beurre a lâché, la courbe a bondi, et Beast 2 a coupé le robot à 23:15:16 le 21 novembre.](images/howmade/churn-watts.svg "Graphique de la puissance du robot de 23:08 à 23:15 le 21 novembre. Elle tourne autour de 200 watts, monte à environ 320 pendant que le yaourt épaissit, redescend un peu, puis bondit jusqu'à un pic de 562 watts et tombe à zéro à 23:15:16, quand Beast 2 coupe le robot"){.draw}
:::
::: div.card
### Elle a coupé la chaleur toute seule {#h-off}

![La température de la casserole pendant que le beurre brunissait, le 22 novembre, avec la plaque qui chauffe par à-coups en dessous. Beast 2 a coupé la plaque à 11:48, avec la sonde à 229,6 °F.](images/howmade/brown-temp.svg "Graphique de la température de la casserole de 11:09 à 11:48 le 22 novembre. Elle monte de 215 à environ 232 °F et se stabilise vers 230 pendant que la plaque s'allume et s'éteint, puis la plaque s'arrête à 11:48, avec la sonde à 229,6 °F"){.draw}
:::
:::

{.local} Le programme de brunissement tournait sur un petit ordinateur à côté du fourneau. Il n'a fait aucun appel à internet.
:::

::: section.next aria-labelledby=h-next
## Et maintenant, Beast 3 {#h-next}

{.lede} Une seule caméra au-dessus du fourneau. Elle se construit en ce moment, dans la même cuisine, et apprendra à connaître un fourneau en le regardant cuisiner.

!follow
:::

::: section.more aria-labelledby=h-more
::: a.trio href=beasts.html aria-hidden=true tabindex=-1
![](images/beasts/beast1.jpg ""){.bare}
![](images/beasts/beast15.jpg ""){.bare}
![](images/beasts/beast2.jpg ""){.bare}
:::
## [Découvrez les Beasts](beasts-fr.html) {#h-more}

D'une perceuse en août jusqu'au fourneau en novembre. Toute l'histoire, les pièces et le câblage.
:::
