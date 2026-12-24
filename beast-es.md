---
output: beast-es.html
layout: v3
title: Piezas y cableado · Ghee IA
description: Con qué se hicieron Beast 1, Beast 1.5 y Beast 2, cómo se cableó la primera y qué podía percibir cada una.
og_type: website
og_title: Piezas y cableado
og_description: Un taladro sobre una tabla de cortar, y luego una batidora amasadora con medidor de potencia, relé y cámara. Las piezas, el cableado y las paradas.
schema_image: images/beast.jpg
og_image: images/card-es.jpg
og_image_alt: La primera máquina del ghee, un taladro sujeto a una tabla de madera junto a una caja de electrónica
og_url: https://mindtensorml.github.io/ai-ghee/beast-es.html
skip_text: Ir a las piezas
lang_label: Idioma
lang: es
stem: beast
locale: es_ES
mark: Ghee IA
nav_text: La historia
nav_href: beasts-es.html
main_id: parts
credit: El esquema eléctrico lo dibujó el propio script de esquemas del sitio a partir de las piezas que se usaron de verdad, quitando las fotos de las piezas.
contact_text: Preguntas, correcciones, o si tú también has construido uno.
review_text: Opinar sobre un bote
footer_links: [¿Tienes un bote? Cuéntame qué tal](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Privacidad](privacy.html) · [Condiciones](terms.html)
follow_text: Seguir a Beast 3
---

::: div.opening
::: div.intro
# Piezas y cableado

Todo lo que hay aquí salió de una ferretería o de un cajón de la cocina. Abajo está con qué se construyó cada máquina, cómo se cableó la primera y qué podía percibir cada una.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Qué podía percibir cada una {#h-senses}
:::
::: div.wide-table
::: table.senses
| Sentido | Beast 1 {construida en agosto} | Beast 2 {construida el 17 de nov.} | Beast 1.5 {del 28 de oct. al 17 de nov.} |
| Cuánta fuerza hace el motor | corriente del motor, lado de 12 V | medidor de potencia en la red | medidor de potencia en la red |
| Temperatura de la olla | una sonda, durante la cocción | termopar y una sonda | una sonda, y luego un termopar |
| Temperatura de la superficie | {.no} no | sensor de infrarrojos puntual | sensor de infrarrojos puntual |
| Vista | {.no} no | cámara en un trípode pequeño | cámara |
| Oído | {.no} no | micrófono | micrófono |
:::

:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, agosto de 2026

## Taladro, tabla, caja, botón {#h-b1}

![Beast 1 entera.](images/beast-wide.jpg "Beast 1 sobre una encimera de cocina, el taladro en su mordaza sobre la tabla de madera, la caja transparente de electrónica y una Raspberry Pi en la base"){.fig-r}

Lo que gira es un taladro a batería, sujeto con una mordaza atornillada a una tabla de cortar que mantiene todo alineado sobre la olla. La electrónica va en una fiambrera transparente.

::: dl.parts
Motor | Taladro a batería, sujeto, girando muy por debajo de su velocidad máxima
Controlador | Puente en H BTS7960 en cuatro pines de la Pi
Sensor | Sensor de corriente INA260, leído por I2C
Batidor | Brazos de madera dura y una abrazadera inoxidable sobre un eje de acero, todo atornillado
Alimentación | Fuente conmutada de 12 V y un fusible de 15 A
Cerebro | Raspberry Pi, registrando en un fichero CSV
Calor | Una placa con su propio ajuste de 250 °F, unos 121 °C
Sonda | Una sonda de temperatura en la olla durante la cocción
Parada | Un botón amarillo grande, cableado directo
:::

El botón no está cableado a la Pi en absoluto. Está dentro del circuito del motor y lo corta, así que ningún fallo de software puede convencerlo de no parar. La Pi solo puede darse cuenta. Si pide un treinta por ciento y el sensor le devuelve menos de doscientos miliamperios, deduce que el circuito está abierto y deja de pedir.
:::
![La línea gruesa es el circuito del motor. Empieza en la fuente y da la vuelta pasando por el fusible, el botón amarillo y el sensor de corriente, y luego por el puente en H y el taladro. La Pi solo habla con el puente en H y con el sensor, y por eso el botón funciona aunque la Pi se haya colgado.](images/schematic-plain.svg "Cableado de Beast 1. Una Raspberry Pi controla un puente en H BTS7960 por cuatro cables de señal y lee un sensor de corriente INA260 por I2C. Una fuente de 12 voltios, un fusible de 15 amperios, el botón de parada y el sensor están en serie en el circuito del motor, que la Pi nunca toca"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, de octubre a noviembre de 2026

## Primero el plan, luego la caja {#h-b2}

En el plan el taladro desaparece y una KitchenAid de 690 W va enchufada a un relé de red que la Pi puede conmutar. La corriente del motor en un circuito de 12 V había sido lo único que Beast 1 podía notar, así que su sitio lo ocupa un medidor de potencia en la red. De él sale la misma curva, con la tensión y el factor de potencia al lado.

En el plan no había botón rojo. Los enchufes del relé siguen muertos hasta que la Pi los pide, y la propia palanca de la batidora es una parada a la que ningún software llega. El plan de montaje tiene fecha del 22 de octubre. Al final Beast 2 sí se construyó, pieza a pieza. Las piezas fueron primero a la batidora, como Beast 1.5, y el 17 de noviembre pasé el montaje a una caja de plástico grande y lo recableé aparato por aparato. El 22 de noviembre tenía un medidor de potencia, un relé, un termopar y una sonda en la olla, un sensor de infrarrojos puntual que compartía soporte con la cámara, y un micrófono.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, del 28 de octubre al 17 de noviembre de 2026

## La batidora, pieza a pieza {#h-b15}

En lugar de construir Beast 2 de una vez, fui añadiendo sus piezas a la batidora que ya estaba en la encimera, un aparato cada vez.

::: dl.parts
Batido | La misma KitchenAid, en el relé
Calor | Una placa de resistencia de 1100 W, en el relé
Sentidos | Medidor de potencia en la red, una sonda y después un termopar en la olla, un sensor de infrarrojos puntual, una cámara, un micrófono
Cerebro | Raspberry Pi 3
Removido | Un removedor de pinza de una tienda de cocina
:::

Lo primero que se montó fue el watchdog. Con el mando de la placa al máximo, un programa que se colgara podía dejar el calor encendido. Así que el programa del fuego mantiene al día un fichero de latido, y un segundo programa en la misma Pi fuerza el relé a apagado y detiene el programa del fuego si ese latido pasa 10 segundos sin renovarse. En las pruebas cortó el relé en once segundos o menos todas las veces. Si la propia Pi se reinicia, una línea de su configuración de arranque mantiene el pin del relé a nivel bajo desde el primer instante, así que la placa sigue apagada hasta que algo la pida.

La parada del batido funciona con los vatios. La batidora hace más fuerza a medida que el yogur espesa, así que la parada espera a que la potencia suba y se estabilice, y entonces apaga la batidora. Comparada después con cuatro tandas que yo había parado de oído, cayó entre 2 y 11 segundos de mi parada, con un desfase medio de 4,8 segundos.

La parada del ghee lleva una cuenta continua del tostado, calculada a partir del tiempo y la temperatura juntos, y apaga la placa al llegar a 7,5. La cuenta va en minutos a 248 °F, que son 120 °C, así que un minuto más frío cuenta menos, y 7,5 es donde terminaron mis mejores tandas. El 22 de noviembre, con el montaje ya en la caja de Beast 2, lo hizo por sí sola a las 11:48:28.

Todo eso funciona en la Pi de la cocina y sigue funcionando cuando se cae la wifi. Claude es otra cosa. Funciona en los servidores de Anthropic, así que el 22 de noviembre la parte en la que escribía y arrancaba programas necesitaba internet. Los programas que dejó en la Pi no la necesitan, y tampoco la detección, las paradas ni el watchdog.
:::
:::
