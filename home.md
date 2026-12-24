---
output: index.html
layout: home
extra_stylesheet: home.css
title: How your ghee is made · AI Ghee
description: Cream set into yogurt, then a jar of ghee. Beast 2, a kitchen machine, churns the yogurt and browns the butter. Everything else is done by hand.
og_type: website
og_title: How your ghee is made
og_description: It starts as yogurt set from cream. Beast 2 churns it and browns the butter, and the rest is done by hand.
schema_image: images/howmade/brown.jpg
og_image: images/card-en.jpg
og_image_alt: A pot of finished ghee, deep clear amber with a little foam at one edge
og_url: https://mindtensorml.github.io/ai-ghee/
skip_text: Skip to how it's made
lang: en
stem: index
locale: en_GB
mark: AI Ghee
nav_text: The Beasts
nav_href: beasts.html
nav_review: https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1
main_id: made
credit: Photographs are from the kitchen. The churn, the butter and the churn clip are from 21 November 2026, the stove and the browning time-lapse from 22 November, and the jar from the second batch in September. Both charts are drawn from Beast 2's logs, which are on GitHub with the site.
contact_text: Questions, corrections, or you've built one of these yourself.
---

::: section.how aria-labelledby=h-how
::: div.how-text
{.kicker} Real food from a real machine. Beast 3 is next.

# How your ghee is made {#h-how}

{.lede} It starts as yogurt, set from cream so there is more fat in every pot. A kitchen machine called Beast 2 does the two long jobs, and it knows when to stop.
:::
::: div.film role=group "aria-label=The cook in four photographs"
!loop[Churn](images/howmade/churn-fly "The red stand mixer at full speed as the yogurt breaks, white streaks of yogurt flying out from under the splash ring and spattering the mixer head" images/howmade/churn.jpg)
!loop[Butter](images/howmade/churn-loop "Inside the mixer bowl, yellow butter clumped round the whisk in thin buttermilk" images/howmade/butter.jpg)
!loop[Brown](images/howmade/browning-timelapse "Looking down into the pot as the butter melts, foams white, clears to gold and browns, a red stirrer turning across it" images/howmade/brown-done.jpg)
![Jar](images/howmade/jar.jpg "A clip top jar of pale yellow set ghee on a wooden rail, its label printed with a QR code and the word घ्यू")
:::
:::

::: section.steps-wrap "aria-label=The five steps"
::: ol.steps
- **Yogurt** Cream, set into yogurt. More fat, more butter.
- **Churn** Beast 2 stops the mixer by itself when the butter breaks from the buttermilk.
- **Butter** Washed by hand.
- **Brown** Beast 2 watches the foam and sets the heat. Then it turns the plate off.
- **Jar** Poured by hand.
:::
:::

::: aside.jar aria-labelledby=h-jar
## Holding one of my jars? {#h-jar}

Thank you. The August and September jars were churned by Beast 1, a drill. Later jars came from Beast 2.

[Tell me how it tasted](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1)
:::

::: section.proof aria-labelledby=h-proof
## Two moments from the logs {#h-proof}

{.lede} Read once a second, drawn exactly as recorded.

::: div.proofs
::: div.card
### It felt the butter break {#h-break}

![The mixer works harder as the yogurt thickens. When the butter broke the line jumped, and Beast 2 cut the mixer at 23:15:16 on 21 November.](images/howmade/churn-watts.svg "Chart of mixer power from 23:08 to 23:15 on 21 November. It runs near 200 watts, rises to about 320 as the yogurt thickens, eases back, then jumps to a peak of 562 watts, and drops to zero at 23:15:16 when Beast 2 switches the mixer off"){.draw}
:::
::: div.card
### It turned the heat off by itself {#h-off}

![The pot temperature while the butter browned on 22 November, with the plate pulsing underneath. Beast 2 switched the plate off at 11:48 with the probe at 229.6 °F.](images/howmade/brown-temp.svg "Chart of pot temperature from 11:09 to 11:48 on 22 November. It climbs from 215 to about 232 °F and settles near 230 while the plate pulses on and off, then the plate goes off at 11:48 with the probe at 229.6 °F"){.draw}
:::
:::

{.local} The browning program ran on a small computer beside the stove. It made no calls to the internet.
:::

::: section.next aria-labelledby=h-next
## Next, Beast 3 {#h-next}

{.lede} One camera over the stove. It is being built now, in the same kitchen, to learn a stove by watching it cook.

!follow
:::

::: section.more aria-labelledby=h-more
::: a.trio href=beasts.html aria-hidden=true tabindex=-1
![](images/beasts/beast1.jpg ""){.bare}
![](images/beasts/beast15.jpg ""){.bare}
![](images/beasts/beast2.jpg ""){.bare}
:::
## [Meet the Beasts](beasts.html) {#h-more}

From a drill in August to the stove in November. The whole story, the parts and the wiring.
:::
