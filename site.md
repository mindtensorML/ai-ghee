---
site_url: https://mindtensorml.github.io/ai-ghee/
languages: en|English|en_GB ; ne|नेपाली|ne_NP ; fr|Français|fr_FR ; rw|Ikinyarwanda|rw_RW ; lg|Oluganda|lg_UG ; de|Deutsch|de_DE ; zh|中文|zh_CN ; ru|Русский|ru_RU ; es|Español|es_ES ; hi|हिन्दी|hi_IN ; tr|Türkçe|tr_TR ; eu|Euskara|eu_ES ; ka|ქართული|ka_GE ; new|नेपाल भाषा|new_NP ; bn|বাংলা|bn_BD ; ja|日本語|ja_JP ; fil|Filipino|fil_PH ; yue|廣東話|yue_HK ; ar|العربية|ar_AR ; uk|Українська|uk_UA ; ko|한국어|ko_KR
og_site_name: JD's AI Ghee
og_image_alt: A pot of finished ghee, deep clear amber with a little foam at one edge
author: JD
credit: Photographs are from a single run in August 2026. The churn, the finished jars and the second batch were photographed later.
contact_text: Questions, corrections, or you have built one of these yourself.
contact_email: aighee@proton.me
footer_links: [Holding a jar? Tell me how it was](https://docs.google.com/forms/d/e/1FAIpQLSdcgkIxBf4SphYhROrMSaR606ep_5Ee2nLSgbfvpMmV0YLC-Q/viewform?usp=pp_url&entry.1407966721=B1) · [Privacy](privacy.html) · [Terms](terms.html)
review_text: Review a jar
follow_text: Follow Beast 3
follow_href:
review_href: review.html
stems: index beast beasts
---

# Shared settings

Values every page uses. There is no `output` key here, so this file is never
built into a page of its own. Anything a page sets in its own front matter
wins over what is set here.

The contact address lives here so it can be changed in one place. It is
published, so treat it as disposable. Use a forwarding alias, and if it ever
starts attracting rubbish, delete the alias, put a new one on this line and
commit. Nothing else needs touching.

The links in `footer_links` are set here for the same reason, so every page
carries them. Google's OAuth review checks that privacy and terms are both
reachable from the home page. The review link is there because the QR code
printed on the jars cannot be changed, it is a TinyURL that was made without
an account and it points at the English home page for good. So the only way a
person holding a jar reaches the review page is from a link on a page they are
already on, and the footer is the one place that reaches all of them in a
single edit.

`review_text` and `review_href` put the same link in the masthead, on every
page, which is the one place a reader sees without scrolling. The footer was
not enough on its own. Measured on a phone, the footer link sat 18.8 screens
down a story page, and the only other mention was a sentence of body prose
below the video embed at 1.4 screens. Somebody holding a jar does not read a
story looking for a link. They look at the top of the page.

Setting either key to nothing turns the masthead link off for that page.
`review.md` does that, because a page does not link to itself, and
`notfound.md` does it too, since that page is already moving somewhere else.

The values here are the English ones. Since 23 Dec 2026 (Q47 step 8) every
translated page sets `review_text`, `footer_links` and `follow_text` in its own
front matter, in its own language, and the translators keep the same strings in
`translations/<code>/strings.json`. The form, privacy and terms pages behind the
links are still English only, so `build.py` keeps `hreflang="en"` on those
links. It stamps `lang="en"` only on a label that came from this file. When the
form address changes, it changes here and in every translated page's
`footer_links`, and `entry.1407966721=B1` must survive in all of them.

The `languages:` line above is the only place a language is declared. A code,
the name written in the language itself, and a locale. Filenames and sibling
URLs are worked out from the code, and whether a page reads right to left is
worked out from it too, in `build.py`, rather than being set here where a typo
would be silent.
