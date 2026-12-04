[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ELGANTENG/news-image-04-december/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ELGANTENG/news-image-04-december/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World in One Day — Friday 4 December 2026

A newspaper-style front page summing up the world news of **Friday 4 December 2026** in one 1024×1024 image, for the [make.fun bounty news-image-20261204](https://make.fun/bounty/news-image-20261204) ($100, 50 paid places).

`generate_image.py` draws the image programmatically with PIL (no network, fully deterministic — two runs produce byte-identical output). `main.ts` (Node 22, standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

![The World in One Day — 4 December 2026](entry.png)

## Top story

**Kyiv mourns as Russian strikes kill 14 in two days** — a day of mourning was declared in Kyiv on 4 December after Russian daytime strikes on 2–3 December killed 14 people and injured 88; a shopping centre in Obolon was hit, and the UN called it among the worst attacks on Kyiv since 2022 (33 killed, 217 injured across Kyiv, Kharkiv and Zaporizhzhia in three days).

## The day's stories (30, all verified for 4 December 2026)

**Europe** — Italy's 24-hour general strike stops flights, trains and buses; Serbia's ruling party boycotts the 27 December presidential vote; Denmark joins France's nuclear deterrent; Austria lengthens army service from 6 to 9 months; five die in a fire at Russia's Sarov nuclear centre; the Kremlin airs a bogus Burnham–Macron call transcript.

**Asia & Pacific** — Kim Jong Un returns from his first state visit to China in 44 years; India's RBI hikes the repo rate 50bp to 6.00%; the KOSPI tops 5,600 intraday then plunges; Shiveluch volcano erupts in Kamchatka with a 10 km ash column; Papua riots leave 62 dead and 11,000+ displaced; South Korea's top court upholds ex-first lady Kim Keon Hee's 5-year sentence.

**Middle East** — Iran's Revolutionary Guards claim three tankers hit mines in the Strait of Hormuz (unverified, no ships named); a Houthi strike on a Saudi base kills Syria's navy commander and three officers; Iran hosts a Eurasian neighbours' summit; the UN cites 150 attacks on commercial vessels in 2026.

**The Americas** — US payrolls fall 6,000 in November (forecast +90,000), jobless rate 4.0%; Trump defends Nvidia chief Jensen Huang ("I saw nothing criminal"); ex-adviser John Bolton is jailed for six months over classified notes; Edmundo González returns to Venezuela after two years in exile; Mexico arrests four mayors in an anti-corruption crackdown.

**Africa & Oceania** — TikTok removes migrant-boat content at Senegal police's request; the Botswana Star diamond begins a world tour; Sydney bakes at 41.7°C, its warmest night in almost a decade; Woolworths discloses a breach affecting up to 14 million Australians.

**Markets & Science** — Nvidia shares tumble on AI worries; Wall Street moves to all-night share trading; Europe's Gaia telescope produces its most detailed Milky Way map; the number of billionaires hits a record high.

## Sources

Reuters, AP, BBC, UN Human Rights Monitoring Mission in Ukraine, US Bureau of Labor Statistics, Reserve Bank of India, KCNA, Australian Bureau of Meteorology — all events of Friday 4 December 2026.

## Reproduce

```sh
python3 generate_image.py   # writes entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
