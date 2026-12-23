---
output: index-uk.html
layout: home
extra_stylesheet: home.css
title: Як народжується ваше гхі · ШІ-гхі
description: Холодні вершки на вході, банка гхі на виході. Кухонна машина Beast 2 збиває вершки на масло і перетоплює його до рум’янцю. Решту роблять руками.
og_type: website
og_title: Як народжується ваше гхі
og_description: Холодні вершки на вході, банка гхі на виході. Beast 2 збиває вершки і перетоплює масло до рум’янцю, а решту роблять руками.
schema_image: images/howmade/brown.jpg
og_image: images/card-uk.jpg
og_image_alt: Каструля готового гхі, глибокий прозорий бурштин і трохи піни з одного краю
og_url: https://mindtensorml.github.io/ai-ghee/index-uk.html
skip_text: Перейти до приготування
lang: uk
stem: index
locale: uk_UA
lang_label: Мова
mark: ШІ-гхі
nav_text: Машини Beast
nav_href: beasts-uk.html
nav_review: https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1
main_id: made
credit: Фотографії зроблені на кухні. Збивання, масло і відео збивання зняті 21 листопада 2026 року, плита і таймлапс рум’янення 22 листопада, а банка походить з другої партії у вересні. Обидва графіки побудовані за логами Beast 2, які лежать на GitHub разом із сайтом.
contact_text: Питання, виправлення, або ви теж зібрали щось подібне.
review_text: Оцінити банку
footer_links: [Тримаєте банку? Розкажіть, як вам](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Конфіденційність](privacy.html) · [Умови](terms.html)
follow_text: Стежити за Beast 3
---

::: section.how aria-labelledby=h-how
::: div.how-text
{.kicker} Справжня їжа, справжня машина. Далі буде Beast 3.

# Як народжується ваше гхі {#h-how}

{.lede} Вершки на вході, гхі на виході. Дві найдовші роботи виконує Beast 2, кухонна машина, яка знає, коли зупинитися.
:::
::: div.film role=group "aria-label=Приготування в чотирьох кадрах"
!loop[Збивання](images/howmade/churn-fly "Червоний планетарний міксер на повній швидкості в мить, коли вершки розшаровуються. З-під захисного кільця летять струмені вершків і бризкають на голову міксера" images/howmade/churn.jpg)
!loop[Масло](images/howmade/churn-loop "Усередині чаші міксера жовте масло збилося грудкою навколо віночка в рідкій маслянці" images/howmade/butter.jpg)
!loop[Рум’янець](images/howmade/browning-timelapse "Погляд згори в каструлю. Масло тане, піниться білим, світлішає до золота і темнішає, а по ньому ходить червона мішалка" images/howmade/brown-done.jpg)
![Банка](images/howmade/jar.jpg "Банка з бугельним замком на дерев’яних перилах, у ній застигле блідо-жовте гхі, а на етикетці QR-код і слово घ्यू")
:::
:::

::: section.steps-wrap "aria-label=П’ять кроків"
::: ol.steps
- **Вершки** Холодні, просто з холодильника.
- **Збивання** Beast 2 сам зупиняє міксер, щойно масло збилося.
- **Масло** Промите вручну.
- **Рум’янець** Beast 2 стежить за піною і регулює нагрів. А потім сам вимикає плитку.
- **Банка** Розлито вручну.
:::
:::

::: aside.jar aria-labelledby=h-jar
## Тримаєте в руках мою банку? {#h-jar}

Дякую. Серпневі й вересневі банки збивав Beast 1, тобто дриль. Пізніші зробив уже Beast 2.

[Розкажіть, як вам смакувало](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1)
:::

::: section.proof aria-labelledby=h-proof
## Два моменти з логів {#h-proof}

{.lede} Показання щосекунди, намальовані точно так, як їх записано.

::: div.proofs
::: div.card
### Він відчув, як збилося масло {#h-break}

![Що густіші вершки, то важче працює міксер. Коли масло збилося, лінія стрибнула вгору, і Beast 2 вимкнув міксер 21 листопада о 23:15:16.](images/howmade/churn-watts.svg "Графік потужності міксера 21 листопада з 23:08 до 23:15. Вона тримається біля 200 ватів, піднімається приблизно до 320, поки вершки збиваються, трохи спадає, потім стрибає до піку в 562 вати і падає до нуля о 23:15:16, коли Beast 2 вимикає міксер"){.draw}
:::
::: div.card
### Він сам вимкнув нагрів {#h-off}

![Температура в каструлі 22 листопада, поки масло рум’янилося, а плитка під нею вмикалася поштовхами. Beast 2 вимкнув плитку о 11:48, коли щуп показував 229,6 °F, це близько 110 °C.](images/howmade/brown-temp.svg "Графік температури в каструлі 22 листопада з 11:09 до 11:48. Вона піднімається з 215 приблизно до 232 °F і тримається біля 230, поки плитка то вмикається, то вимикається. О 11:48 плитку вимкнено, щуп показує 229,6 °F"){.draw}
:::
:::

{.local} Програма рум’янення працювала на маленькому комп’ютері біля плити. В інтернет вона не зверталася жодного разу.
:::

::: section.next aria-labelledby=h-next
## Далі Beast 3 {#h-next}

{.lede} Одна камера над плитою. Beast 3 збирають уже зараз, на тій самій кухні. Він вчиться розуміти плиту, спостерігаючи, як на ній готують.

!follow
:::

::: section.more aria-labelledby=h-more
::: a.trio href=beasts.html aria-hidden=true tabindex=-1
![](images/beasts/beast1.jpg ""){.bare}
![](images/beasts/beast15.jpg ""){.bare}
![](images/beasts/beast2.jpg ""){.bare}
:::
## [Знайомтеся, машини Beast](beasts-uk.html) {#h-more}

Від дриля в серпні до плити в листопаді. Уся історія, деталі та проводка.
:::
