---
output: beast.html
layout: v3
title: Parts and wiring · AI Ghee
description: What Beast 1, Beast 1.5 and Beast 2 were made of, how the first one was wired, and what each could sense.
og_type: website
og_title: Parts and wiring
og_description: A drill on a chopping board, then a stand mixer with a power meter, a relay and a camera. The parts, the wiring and the stops.
schema_image: images/beast.jpg
og_image: images/card-en.jpg
og_image_alt: The first ghee machine, a drill clamped to a wooden board beside a box of electronics
og_url: https://mindtensorml.github.io/ai-ghee/beast.html
skip_text: Skip to the parts
lang: en
stem: beast
locale: en_GB
mark: AI Ghee
nav_text: The story
nav_href: beasts.html
main_id: parts
credit: The wiring drawing was made by the site's own schematic script from the parts actually used, with the pictures of the parts taken out.
contact_text: Questions, corrections, or you've built one of these yourself.
---

::: div.opening
::: div.intro
# Parts and wiring

Everything here came from a hardware shop or a kitchen drawer. Below is what each machine was built from, how the first one was wired and what each one could sense.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## What each one could sense {#h-senses}
:::
::: div.wide-table
::: table.senses
| Sense | Beast 1 {built Aug} | Beast 2 {built 17 Nov} | Beast 1.5 {28 Oct to 17 Nov} |
| How hard the motor pulls | motor current, 12 V side | mains power meter | mains power meter |
| Pot temperature | a probe, while cooking | thermocouple and a probe | a probe, then a thermocouple |
| Surface temperature | {.no} no | infrared spot sensor | infrared spot sensor |
| Sight | {.no} no | camera on a small tripod | camera |
| Hearing | {.no} no | microphone | microphone |
:::

:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, August 2026

## Drill, board, box, button {#h-b1}

![The whole of Beast 1.](images/beast-wide.jpg "Beast 1 on a kitchen counter, the drill in its clamp on the wooden board, the clear box of electronics and a Raspberry Pi at the base"){.fig-r}

A cordless drill does the turning, held in a clamp bolted to a chopping board that keeps everything lined up over the pot. The electronics sit in a clear food box.

::: dl.parts
Motor | Cordless drill, clamped, run well below full speed
Driver | BTS7960 H bridge on four of the Pi's pins
Sensor | INA260 current sensor, read over I2C
Churn | Hardwood arms and a stainless band on a steel shaft, screwed together
Power | 12 V switch mode supply and a 15 A fuse
Brain | Raspberry Pi, logging to a CSV file
Heat | A hotplate on its own 250 °F setting
Probe | A temperature probe in the pot while cooking
Stop | One large yellow button, hard wired
:::

The button isn't wired to the Pi at all. It sits in the motor loop and breaks it, so no software fault can talk it out of stopping. The Pi can only notice. If it asks for thirty percent and the sensor reports under two hundred milliamps, it works out that the loop is open and stops asking.
:::
![The thick line is the motor loop. Start at the supply and go round through the fuse, the yellow button and the current sensor, then the H bridge and the drill. The Pi only talks to the H bridge and the sensor, which is why pressing the button works even if the Pi has crashed.](images/schematic-plain.svg "Wiring of Beast 1. A Raspberry Pi drives a BTS7960 H bridge over four signal wires and reads an INA260 current sensor over I2C. A 12 volt supply, a 15 amp fuse, the stop button and the sensor sit in series in the motor loop, which the Pi never touches"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, October to November 2026

## The plan, then the tub {#h-b2}

In the plan the drill is gone and a 690 W KitchenAid sits on a mains relay the Pi can switch. Motor current on a 12 V loop had been the only thing Beast 1 could feel, so a power meter on the mains takes its place. The same curve comes back from it, with voltage and power factor alongside.

There was no red button in the plan. The relay's outlets stay dead until the Pi asks for them, and the mixer's own lever is a stop that no software can reach. The build plan is dated 22 October. Beast 2 did get built in the end, a part at a time. The parts went onto the mixer first, as Beast 1.5, and on 17 November I moved the rig into a big plastic tub and rewired it one device at a time. By 22 November it had a power meter, a relay, a thermocouple and a probe in the pot, an infrared spot sensor sharing a plate with the camera, and a microphone.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, 28 October to 17 November 2026

## The mixer, one part at a time {#h-b15}

Instead of building Beast 2 in one go, I added its parts to the mixer already on the counter, one device at a time.

::: dl.parts
Churn | The same KitchenAid, on the relay
Heat | An 1100 W coil plate, on the relay
Senses | Mains power meter, a probe and later a thermocouple in the pot, an infrared spot sensor, a camera, a microphone
Brain | Raspberry Pi 3
Stirring | A clip-on stirrer from a kitchen shop
:::

The watchdog went in before anything else. With the plate's own knob at full, a program that crashed could leave the heat on. So the burner program keeps a heartbeat file fresh, and a second program on the same Pi forces the relay off and stops the burner if that heartbeat goes stale for 10 seconds. In testing it cut the relay within eleven seconds every time. If the Pi itself restarts, a line in its boot settings holds the relay pin low from the first instant, so the plate stays off until something asks for it.

The churn stop works from watts. The mixer pulls harder as the yogurt thickens, so the stop waits for the power to climb and level off, then cuts the mixer. Checked afterwards against four batches I had stopped by ear, it landed between 2 and 11 seconds from my stop, 4.8 seconds out on average.

The ghee stop keeps a running count of browning, worked out from time and temperature together, and switches the plate off at 7.5. The count is in minutes at 248 °F, so a cooler minute counts for less, and 7.5 is where my best batches ended. On 22 November, with the rig moved into Beast 2's tub, it did that by itself at 11:48:28.

All of that runs on the Pi in the kitchen and keeps running when the Wi-Fi drops. Claude is different. It runs on Anthropic's servers, so on 22 November the part where it wrote and started programs needed the internet. The programs it left behind on the Pi don't, and neither do the sensing, the stops or the watchdog.
:::
:::
