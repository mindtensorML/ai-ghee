---
output: beast-fr.html
layout: v3
title: Pièces et câblage · Ghee IA
description: De quoi étaient faites Beast 1, Beast 1.5 et Beast 2, comment la première était câblée, et ce que chacune pouvait sentir.
og_type: website
og_title: Pièces et câblage
og_description: Une perceuse sur une planche à découper, puis un robot pâtissier avec un wattmètre, un relais et une caméra. Les pièces, le câblage et les arrêts.
schema_image: images/beast.jpg
og_image: images/card-fr.jpg
og_image_alt: La première machine à ghee, une perceuse serrée sur une planche en bois à côté d'une boîte d'électronique, avec les mots Fait par l'IA Ghee
og_url: https://mindtensorml.github.io/ai-ghee/beast-fr.html
skip_text: Aller aux pièces
lang: fr
stem: beast
locale: fr_FR
lang_label: Langue
mark: Ghee IA
nav_text: Le récit
nav_href: beasts-fr.html
main_id: parts
credit: Le schéma de câblage a été produit par le script de schémas du site, à partir des pièces réellement utilisées et sans les illustrations des pièces.
contact_text: Des questions, des corrections, ou vous en avez construit un vous aussi.
review_text: Donner un avis
footer_links: [Vous avez un bocal ? Dites-moi comment il était](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Confidentialité](privacy.html) · [Conditions](terms.html)
follow_text: Suivre Beast 3
---

::: div.opening
::: div.intro
# Pièces et câblage

Tout ce qui est ici vient d'un magasin de bricolage ou d'un tiroir de cuisine. Voici de quoi chaque machine était faite, comment la première était câblée et ce que chacune pouvait sentir.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Ce que chacune pouvait sentir {#h-senses}
:::
::: div.wide-table
::: table.senses
| Sens | Beast 1 {construite en août} | Beast 2 {construite le 17 nov.} | Beast 1.5 {du 28 oct. au 17 nov.} |
| L'effort du moteur | courant du moteur, côté 12 V | wattmètre sur le secteur | wattmètre sur le secteur |
| Température de la casserole | une sonde, pendant la cuisson | thermocouple et sonde | une sonde, puis un thermocouple |
| Température de surface | {.no} non | capteur infrarouge sans contact | capteur infrarouge sans contact |
| Vue | {.no} non | caméra sur un petit trépied | caméra |
| Ouïe | {.no} non | micro | micro |
:::
:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, août 2026

## Perceuse, planche, boîte, bouton {#h-b1}

![Beast 1 en entier.](images/beast-wide.jpg "Beast 1 sur un plan de travail de cuisine, la perceuse dans son serre-joint sur la planche en bois, la boîte transparente d'électronique et un Raspberry Pi à la base"){.fig-r}

C'est une perceuse sans fil qui fait tourner la baratte. Elle est tenue par un serre-joint boulonné sur une planche à découper, et la planche garde tout aligné au-dessus de la casserole. L'électronique est dans une boîte alimentaire transparente.

::: dl.parts
Moteur | Perceuse sans fil, serrée, tournant bien en dessous de sa vitesse maximale
Commande | Pont en H BTS7960 sur quatre broches du Pi
Capteur | Capteur de courant INA260, lu en I2C
Baratte | Bras en bois dur et collier en inox sur un axe en acier, le tout vissé
Alimentation | Bloc à découpage 12 V et fusible de 15 A
Cerveau | Raspberry Pi, qui enregistre dans un fichier CSV
Chaleur | Une plaque chauffante sur son propre réglage à 250 °F (121 °C)
Sonde | Une sonde de température dans la casserole pendant la cuisson
Arrêt | Un gros bouton jaune, câblé en dur
:::

Le bouton n'est pas relié au Pi du tout. Il est dans la boucle du moteur et il la coupe, donc aucun bug logiciel ne peut le convaincre de ne pas s'arrêter. Le Pi, lui, peut seulement s'en apercevoir. S'il demande trente pour cent et que le capteur renvoie moins de deux cents milliampères, il en déduit que la boucle est ouverte et il arrête de demander.
:::
![Le trait épais, c'est la boucle du moteur. Partez de l'alimentation et faites le tour par le fusible, le bouton jaune et le capteur de courant, puis le pont en H et la perceuse. Le Pi ne parle qu'au pont en H et au capteur, et c'est pour ça qu'appuyer sur le bouton marche même si le Pi a planté.](images/schematic-plain.svg "Câblage de Beast 1. Un Raspberry Pi pilote un pont en H BTS7960 par quatre fils de signal et lit un capteur de courant INA260 en I2C. Une alimentation de 12 volts, un fusible de 15 ampères, le bouton d'arrêt et le capteur sont en série dans la boucle du moteur, que le Pi ne touche jamais"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, octobre à novembre 2026

## Le plan, puis le bac {#h-b2}

Dans le plan, la perceuse disparaît et un KitchenAid de 690 W est branché derrière un relais secteur que le Pi peut commander. Le courant du moteur sur une boucle de 12 V avait été la seule chose que Beast 1 pouvait sentir. C'est donc un wattmètre sur le secteur qui prend sa place. La même courbe en ressort, avec la tension et le facteur de puissance à côté.

Il n'y avait pas de bouton rouge dans le plan. Les prises du relais restent sans courant tant que le Pi ne les demande pas, et le levier du robot lui-même est un arrêt qu'aucun logiciel ne peut atteindre. Le plan de montage est daté du 22 octobre. Beast 2 a fini par être construite, une pièce à la fois. Les pièces sont d'abord allées sur le robot, sous le nom de Beast 1.5. Le 17 novembre, j'ai installé le montage dans un grand bac en plastique et je l'ai recâblé appareil par appareil. Le 22 novembre, elle avait un wattmètre, un relais, un thermocouple et une sonde dans la casserole, un capteur infrarouge sans contact qui partageait un support avec la caméra, et un micro.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, du 28 octobre au 17 novembre 2026

## Le robot, une pièce à la fois {#h-b15}

Au lieu de construire Beast 2 d'un seul coup, j'ai ajouté ses pièces au robot qui était déjà sur le plan de travail, un appareil à la fois.

::: dl.parts
Baratte | Le même KitchenAid, sur le relais
Chaleur | Une plaque à résistance de 1100 W, sur le relais
Sens | Wattmètre sur le secteur, une sonde puis un thermocouple dans la casserole, un capteur infrarouge sans contact, une caméra, un micro
Cerveau | Raspberry Pi 3
Brassage | Un agitateur à clipser acheté dans un magasin d'articles de cuisine
:::

Le chien de garde a été installé avant tout le reste. Avec le bouton de la plaque elle-même réglé à fond, un programme planté pouvait laisser la chaleur allumée. Le programme de chauffe tient donc à jour un fichier de battement de cœur. Un second programme, sur le même Pi, force le relais à couper et arrête le programme de chauffe si ce battement n'a pas été rafraîchi depuis 10 secondes. Aux essais, il a coupé le relais en moins de onze secondes à chaque fois. Si le Pi lui-même redémarre, une ligne de ses réglages de démarrage maintient la broche du relais à l'état bas dès le premier instant. La plaque reste alors éteinte jusqu'à ce que quelque chose la demande.

L'arrêt du barattage se fait aux watts. Le robot force davantage à mesure que le yaourt épaissit, alors l'arrêt attend que la puissance monte puis se stabilise, et il coupe le robot. Comparé après coup à quatre fournées que j'avais arrêtées à l'oreille, il est tombé entre 2 et 11 secondes de mon propre arrêt, à 4,8 secondes en moyenne.

L'arrêt du ghee tient un compte continu du brunissement, calculé à partir du temps et de la température ensemble, et coupe la plaque à 7,5. Le compte est en minutes à 248 °F (120 °C), donc une minute plus froide compte pour moins. Et 7,5, c'est là où mes meilleures fournées s'étaient terminées. Le 22 novembre, avec le montage installé dans le bac de Beast 2, il l'a fait tout seul à 11 h 48 min 28 s.

Tout ça tourne sur le Pi dans la cuisine et continue de tourner quand le Wi-Fi tombe. Pour Claude, c'est différent. Il tourne sur les serveurs d'Anthropic, donc le 22 novembre, la partie où il écrivait et lançait des programmes avait besoin d'internet. Les programmes qu'il a laissés sur le Pi n'en ont pas besoin, pas plus que les capteurs, les arrêts ou le chien de garde.
:::
:::
