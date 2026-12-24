---
output: beast-tr.html
layout: v3
title: Parçalar ve kablolama · Yapay Zekâ Ghee
description: Beast 1, Beast 1.5 ve Beast 2'nin nelerden yapıldığı, ilkinin nasıl kablolandığı ve her birinin neyi algılayabildiği.
og_type: website
og_title: Parçalar ve kablolama
og_description: Kesme tahtasında bir matkap, ardından güç ölçerli, röleli ve kameralı bir stand mikser. Parçalar, kablolama ve durdurma düzenleri.
schema_image: images/beast.jpg
og_image: images/card-tr.jpg
og_image_alt: İlk ghee makinesi, bir elektronik kutusunun yanında ahşap bir tahtaya kelepçelenmiş bir matkap
og_url: https://mindtensorml.github.io/ai-ghee/beast-tr.html
skip_text: Parçalara geç
lang_label: Dil
lang: tr
stem: beast
locale: tr_TR
mark: Yapay Zekâ Ghee
nav_text: Hikâye
nav_href: beasts-tr.html
main_id: parts
credit: Kablolama çizimini sitenin kendi şema betiği, gerçekte kullanılan parçalardan çizdi. Parçaların fotoğrafları çizimden çıkarıldı.
contact_text: Sorular, düzeltmeler, ya da siz de bunlardan birini yaptıysanız.
review_text: Kavanozu değerlendir
footer_links: [Elinizde bir kavanoz mu var? Nasıl olduğunu anlatın](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Gizlilik](privacy.html) · [Koşullar](terms.html)
follow_text: Beast 3'ü takip et
---

::: div.opening
::: div.intro
# Parçalar ve kablolama

Buradaki her şey bir hırdavatçıdan ya da bir mutfak çekmecesinden geldi. Aşağıda her makinenin nelerden yapıldığı, ilkinin nasıl kablolandığı ve her birinin neyi algılayabildiği var.
:::
:::

::: section.sec aria-labelledby=h-senses
::: div.text
## Her biri neyi algılayabiliyordu {#h-senses}
:::
::: div.wide-table
::: table.senses
| Duyu | Beast 1 {Ağustos'ta yapıldı} | Beast 2 {17 Kasım'da yapıldı} | Beast 1.5 {28 Ekim'den 17 Kasım'a} |
| Motor ne kadar zorlanıyor | motor akımı, 12 V tarafı | şebeke güç ölçeri | şebeke güç ölçeri |
| Tencere sıcaklığı | bir sonda, pişirirken | termokupl ve bir sonda | önce bir sonda, sonra bir termokupl |
| Yüzey sıcaklığı | {.no} yok | kızılötesi nokta sensörü | kızılötesi nokta sensörü |
| Görme | {.no} yok | küçük bir tripodda kamera | kamera |
| İşitme | {.no} yok | mikrofon | mikrofon |
:::
:::
:::

::: section.sec#beast-1 aria-labelledby=h-b1
::: div.text
{.dateline} Beast 1, Ağustos 2026

## Matkap, tahta, kutu, düğme {#h-b1}

![Beast 1'in tamamı.](images/beast-wide.jpg "Mutfak tezgâhında Beast 1. Mengenesindeki matkap ahşap tahtanın üstünde, yanında şeffaf elektronik kutusu ve altta bir Raspberry Pi"){.fig-r}

Çevirme işini akülü bir matkap yapıyor. Matkap bir mengenede duruyor, mengene de her şeyi tencerenin üstünde hizada tutan bir kesme tahtasına vidalı. Elektronik şeffaf bir saklama kabının içinde.

::: dl.parts
Motor | Akülü matkap, mengeneyle tutuluyor, tam hızın çok altında çalışıyor
Sürücü | Pi'nin dört pinine bağlı BTS7960 H köprüsü
Sensör | INA260 akım sensörü, I2C üzerinden okunuyor
Yayık | Çelik bir mil üzerinde sert ahşap kollar ve paslanmaz bir bant, vidayla birleştirildi
Güç | 12 V anahtarlamalı güç kaynağı ve 15 A sigorta
Beyin | Raspberry Pi, bir CSV dosyasına kaydediyor
Isı | Kendi 250 °F (121 °C) ayarında çalışan bir elektrikli ocak
Sonda | Pişirme sırasında tencerede bir sıcaklık sondası
Durdurma | Tek büyük sarı düğme, doğrudan kablolu
:::

Düğme Pi'ye hiç bağlı değil. Motor devresinin üstünde duruyor ve devreyi kesiyor, yani hiçbir yazılım hatası onu durmamaya ikna edemez. Pi'nin yapabildiği tek şey bunu fark etmek. Yüzde otuz istiyorsa ve sensör iki yüz miliamperin altında bir değer bildiriyorsa, devrenin açık olduğunu anlıyor ve istemeyi bırakıyor.
:::
![Kalın çizgi motor devresi. Güç kaynağından başlayın, sigortadan, sarı düğmeden ve akım sensöründen geçin, sonra H köprüsü ve matkap gelir. Pi yalnızca H köprüsüyle ve sensörle konuşuyor. Pi çökmüş olsa bile düğmeye basmanın işe yaramasının sebebi bu.](images/schematic-plain.svg "Beast 1'in kablolaması. Bir Raspberry Pi, dört sinyal kablosu üzerinden BTS7960 H köprüsünü sürüyor ve INA260 akım sensörünü I2C üzerinden okuyor. 12 voltluk güç kaynağı, 15 amperlik sigorta, durdurma düğmesi ve sensör, Pi'nin hiç dokunmadığı motor devresinde seri bağlı duruyor"){.wiring}
:::

::: section.sec#beast-2 aria-labelledby=h-b2
::: div.text.short
{.dateline} Beast 2, Ekim ile Kasım 2026 arası

## Önce plan, sonra kutu {#h-b2}

Planda matkap yok. Yerinde, Pi'nin açıp kapatabildiği bir şebeke rölesine bağlı 690 W'lık bir KitchenAid var. Beast 1'in hissedebildiği tek şey 12 V'luk bir devredeki motor akımıydı, bu yüzden onun yerini şebeke hattındaki bir güç ölçer alıyor. Aynı eğri ondan da geri geliyor, yanında gerilim ve güç katsayısıyla birlikte.

Planda kırmızı bir düğme yoktu. Rölenin prizleri Pi isteyene kadar ölü kalıyor, mikserin kendi kolu da hiçbir yazılımın ulaşamayacağı bir durdurma. Yapım planının tarihi 22 Ekim. Beast 2 sonunda parça parça yapıldı. Parçalar önce Beast 1.5 olarak miksere eklendi. 17 Kasım'da düzeneği büyük plastik bir kutuya taşıdım ve her seferinde bir cihaz olmak üzere yeniden kabloladım. 22 Kasım'da bir güç ölçeri, bir rölesi, tencerede bir termokupl ve bir sondası, kamerayla aynı plakayı paylaşan bir kızılötesi nokta sensörü ve bir mikrofonu vardı.
:::
:::

::: section.sec#beast-1-5 aria-labelledby=h-b15
::: div.text
{.dateline} Beast 1.5, 28 Ekim ile 17 Kasım 2026 arası

## Mikser, her seferinde bir parça {#h-b15}

Beast 2'yi bir seferde yapmak yerine parçalarını tezgâhta zaten duran miksere ekledim, her seferinde bir cihaz.

::: dl.parts
Yayık | Aynı KitchenAid, röleye bağlı
Isı | 1100 W'lık rezistanslı bir ocak, röleye bağlı
Duyular | Şebeke güç ölçeri, tencerede bir sonda ve sonradan bir termokupl, kızılötesi nokta sensörü, kamera, mikrofon
Beyin | Raspberry Pi 3
Karıştırma | Bir mutfak dükkânından alınmış, kenara takılan bir karıştırıcı
:::

Her şeyden önce watchdog kuruldu. Ocağın kendi düğmesi tam açıkken, çöken bir program ısıyı açık bırakabilirdi. Bu yüzden ocak programı bir nabız dosyasını sürekli tazeliyor. Aynı Pi'deki ikinci bir program, o nabız 10 saniye boyunca tazelenmezse röleyi zorla kapatıyor ve ocak programını durduruyor. Denemelerde röleyi her seferinde on bir saniye içinde kesti. Pi'nin kendisi yeniden başlarsa, açılış ayarlarındaki bir satır röle pinini ilk andan itibaren düşük tutuyor. Böylece bir şey istenene kadar ocak kapalı kalıyor.

Yayığı durduran mantık vatla çalışıyor. Yoğurt koyulaştıkça mikser daha çok zorlanır. Bu yüzden durdurma mantığı gücün yükselip düzleşmesini bekliyor, sonra mikseri kesiyor. Sonradan kulakla durdurduğum dört partiyle karşılaştırdım. Benim durdurduğum andan 2 ile 11 saniye uzağa düştü, ortalamada 4,8 saniye.

Ghee'yi durduran mantık, zaman ve sıcaklıktan birlikte hesaplanan sürekli bir kızarma sayımı tutuyor ve 7,5'te ocağı kapatıyor. Sayım 248 °F (120 °C) sıcaklıkta geçen dakika cinsinden, yani daha serin bir dakika daha az sayılıyor. En iyi partilerim 7,5'te bitmişti. 22 Kasım'da, düzenek Beast 2'nin kutusuna taşınmışken, bunu 11:48:28'de kendi kendine yaptı.

Bunların hepsi mutfaktaki Pi'de çalışıyor ve Wi-Fi gidince de çalışmayı sürdürüyor. Claude farklı. Anthropic'in sunucularında çalışıyor, bu yüzden 22 Kasım'da program yazıp başlattığı kısım internet gerektirdi. Pi'de bıraktığı programların internete ihtiyacı yok. Algılamanın, durdurmaların ve watchdog'un da yok.
:::
:::
