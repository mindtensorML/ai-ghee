---
output: beast-de.html
layout: v3
title: Teile und Verdrahtung · KI-Ghee
description: Woraus Beast 1, Beast 1.5 und Beast 2 bestanden, wie das erste verdrahtet war und was jedes wahrnehmen konnte.
og_type: website
og_title: Teile und Verdrahtung
og_description: Ein Akkuschrauber auf einem Schneidebrett, dann eine Küchenmaschine mit Leistungsmesser, Relais und Kamera. Die Teile, die Verdrahtung und wie jede anhält.
schema_image: images/beast.jpg
og_image: images/card-de.jpg
og_image_alt: Die erste Ghee-Maschine, ein Akkuschrauber an ein Holzbrett geklemmt, daneben eine Dose mit Elektronik
og_url: https://mindtensorml.github.io/ai-ghee/beast-de.html
skip_text: Zu den Teilen springen
lang_label: Sprache
lang: de
stem: beast
locale: de_DE
mark: KI-Ghee
nav_text: Die Geschichte
nav_href: beasts-de.html
main_id: parts
credit: Die Verdrahtungszeichnung hat das Schaltplan-Skript der Website aus den tatsächlich verbauten Teilen erstellt, ohne die Fotos der Teile.
contact_text: Fragen, Korrekturen, oder Sie haben selbst so etwas gebaut.
review_text: Glas bewerten
footer_links: [Sie haben ein Glas? Sagen Sie mir, wie es war](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Datenschutz](privacy.html) · [Nutzungsbedingungen](terms.html)
follow_text: Beast 3 folgen
---

::: div.opening
::: div.intro
# Teile und Verdrahtung

Alles hier stammt aus dem Baumarkt oder aus einer Küchenschublade. Unten steht, woraus jede Maschine gebaut war, wie die erste verdrahtet war und was jede wahrnehmen konnte.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Was jede wahrnehmen konnte {#h-senses}
:::
::: div.wide-table
::: table.senses
| Sinn | Beast 1 {gebaut Aug.} | Beast 2 {gebaut 17. Nov.} | Beast 1.5 {28. Okt. bis 17. Nov.} |
| Wie stark der Motor zieht | Motorstrom, auf der 12-V-Seite | Leistungsmesser am Netz | Leistungsmesser am Netz |
| Temperatur im Topf | ein Fühler, beim Kochen | Thermoelement und ein Fühler | erst ein Fühler, dann ein Thermoelement |
| Temperatur der Oberfläche | {.no} nein | Infrarot-Punktsensor | Infrarot-Punktsensor |
| Sehen | {.no} nein | Kamera auf einem kleinen Stativ | Kamera |
| Hören | {.no} nein | Mikrofon | Mikrofon |
:::
:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, August 2026

## Akkuschrauber, Brett, Dose, Knopf {#h-b1}

![Beast 1 im Ganzen.](images/beast-wide.jpg "Beast 1 auf einer Küchenarbeitsfläche, der Akkuschrauber in seiner Klemme auf dem Holzbrett, die durchsichtige Elektronikdose und ein Raspberry Pi am Fuß"){.fig-r}

Ein Akkuschrauber übernimmt das Drehen. Er sitzt in einer Klemme, die auf ein Schneidebrett geschraubt ist, und das Brett hält alles über dem Topf in einer Flucht. Die Elektronik steckt in einer durchsichtigen Frischhaltedose.

::: dl.parts
Motor | Akkuschrauber, geklemmt, läuft weit unter voller Drehzahl
Treiber | H-Brücke BTS7960 an vier Pins des Pi
Sensor | Stromsensor INA260, über I2C ausgelesen
Quirl | Arme aus Hartholz und ein Edelstahlband auf einer Stahlwelle, verschraubt
Strom | Schaltnetzteil mit 12 V und eine Sicherung mit 15 A
Hirn | Raspberry Pi, schreibt in eine CSV-Datei
Hitze | Eine Kochplatte auf ihrer eigenen Stufe 250 °F, das sind 121 °C
Fühler | Ein Temperaturfühler im Topf beim Kochen
Stopp | Ein großer gelber Knopf, fest verdrahtet
:::

Der Knopf ist überhaupt nicht mit dem Pi verbunden. Er sitzt im Motorkreis und unterbricht ihn, also kann kein Softwarefehler ihm das Anhalten ausreden. Der Pi kann es nur bemerken. Wenn er dreißig Prozent anfordert und der Sensor weniger als zweihundert Milliampere meldet, schließt er daraus, dass der Kreis offen ist, und hört auf zu fordern.
:::
![Die dicke Linie ist der Motorkreis. Er beginnt am Netzteil und läuft über die Sicherung, den gelben Knopf und den Stromsensor, dann über die H-Brücke zum Akkuschrauber. Der Pi spricht nur mit der H-Brücke und dem Sensor. Deshalb wirkt der Knopf auch dann, wenn der Pi abgestürzt ist.](images/schematic-plain.svg "Verdrahtung von Beast 1. Ein Raspberry Pi steuert eine H-Brücke BTS7960 über vier Signalleitungen und liest einen Stromsensor INA260 über I2C. Ein Netzteil mit 12 Volt, eine Sicherung mit 15 Ampere, der Stoppknopf und der Sensor liegen in Reihe im Motorkreis, den der Pi nie berührt"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, Oktober bis November 2026

## Erst der Plan, dann die Box {#h-b2}

Im Plan ist der Akkuschrauber verschwunden. An seiner Stelle steht eine KitchenAid mit 690 W an einem Netzrelais, das der Pi schalten kann. Der Motorstrom in einem Kreis mit 12 V war das Einzige, was Beast 1 spüren konnte. Deshalb tritt ein Leistungsmesser in der Netzleitung an seine Stelle. Er liefert dieselbe Kurve, dazu Spannung und Leistungsfaktor.

Ein roter Knopf kam im Plan nicht vor. Die Steckdosen des Relais bleiben stromlos, bis der Pi sie anfordert, und der Hebel der Küchenmaschine selbst ist ein Stopp, an den keine Software herankommt. Der Bauplan ist auf den 22. Oktober datiert. Gebaut wurde Beast 2 am Ende doch, Teil für Teil. Die Teile kamen zuerst an die Küchenmaschine, als Beast 1.5. Am 17. November habe ich den Aufbau dann in eine große Kunststoffbox gesetzt und Gerät für Gerät neu verdrahtet. Am 22. November hatte er einen Leistungsmesser, ein Relais, ein Thermoelement und einen Fühler im Topf, einen Infrarot-Punktsensor auf einer gemeinsamen Montageplatte mit der Kamera und ein Mikrofon.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, 28. Oktober bis 17. November 2026

## Die Küchenmaschine, ein Teil nach dem anderen {#h-b15}

Statt Beast 2 in einem Zug zu bauen, habe ich seine Teile an die Küchenmaschine gehängt, die schon auf der Arbeitsfläche stand. Ein Gerät nach dem anderen.

::: dl.parts
Buttern | Dieselbe KitchenAid, am Relais
Hitze | Eine Spiralkochplatte mit 1100 W, am Relais
Sinne | Leistungsmesser am Netz, ein Fühler und später ein Thermoelement im Topf, ein Infrarot-Punktsensor, eine Kamera, ein Mikrofon
Hirn | Raspberry Pi 3
Rühren | Ein Clip-on-Rührer aus einem Küchenladen
:::

Der Watchdog kam als Allererstes hinein. Steht der eigene Drehknopf der Platte auf voll, könnte ein abgestürztes Programm die Hitze anlassen. Deshalb hält das Brennerprogramm eine Herzschlag-Datei frisch. Ein zweites Programm auf demselben Pi schaltet das Relais ab und stoppt den Brenner, sobald dieser Herzschlag 10 Sekunden lang ausbleibt. Im Test hat es das Relais jedes Mal innerhalb von elf Sekunden getrennt. Startet der Pi selbst neu, hält eine Zeile in seinen Starteinstellungen den Relais-Pin vom ersten Augenblick an auf Low. Die Platte bleibt also aus, bis etwas sie anfordert.

Der Stopp beim Buttern arbeitet mit Watt. Je dicker der Joghurt wird, desto mehr Kraft braucht die Küchenmaschine. Also wartet der Stopp, bis die Leistung steigt und sich einpendelt, und schaltet dann die Küchenmaschine ab. Ich habe das hinterher mit vier Chargen verglichen, die ich nach Gehör gestoppt hatte. Er lag zwischen 2 und 11 Sekunden neben meinem Stopp, im Schnitt 4,8 Sekunden.

Der Stopp für das Ghee führt laufend Buch über das Bräunen, berechnet aus Zeit und Temperatur zusammen, und schaltet die Platte bei 7,5 ab. Gezählt wird in Minuten bei 248 °F, also 120 °C. Eine kühlere Minute zählt deshalb weniger, und bei 7,5 endeten meine besten Chargen. Am 22. November, als der Aufbau schon in der Box von Beast 2 stand, tat er das um 11:48:28 Uhr von selbst.

All das läuft auf dem Pi in der Küche und läuft weiter, wenn das WLAN ausfällt. Bei Claude ist das anders. Es läuft auf den Servern von Anthropic. Für den Teil am 22. November, in dem es Programme schrieb und startete, brauchte es deshalb das Internet. Die Programme, die es auf dem Pi hinterlassen hat, brauchen es nicht, und die Sensoren, die Stopps und der Watchdog auch nicht.
:::
:::
