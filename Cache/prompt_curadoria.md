atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-21T23:42:51.889980+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1084
  🇨🇳 China          882
  🇹🇼 Taiwan         312
  🇰🇷 Coreia do Sul  722

## O que já está no feed (não repita)

  - [taiwan] Good Morning World》The U.S. House of Representatives passed the chip export control bill to tighten the export
  - [china] US lawmakers vote for sweeping controls on AI chip exports to China
  - [china] THE UNANIMITY OF THE US HOUSE VOTE ON EXPORT CONTROLS, 331-0, SHOWS CONGRESSIONAL INTENT TO SEVER CHIP CONDUIT
  - [japan] Nissan Motor Co., Ltd. Stock 12‑Month Price Target Cut to JPY 325.93, Implies 43% Upside
  - [japan] Toyota Motor Corp. Stock 12‑Month Price Target Cut to JPY 3,941.48, Implies 19% Upside
  - [china] US Congress passes sweeping controls on chip exports to China
  - [korea] Weekly Recap: SK hynix Q3 revenue rises 32% and HBM supply booked through 2029
  - [korea] Producer prices drop in Nov. on cheaper agricultural, chemical products
  - [taiwan] Nvidia, Broadcom and TSMC: Finding Growth Stocks at Value Prices
  - [china] Kansai business delegation meets with Chinese vice prime minister, calls for relaxation of stricter export reg
  - [korea] Samsung Stock Jumps 4.2% as Korea's December Chip Exports Surge 237%
  - [korea] SK hynix Stock Rises 1.8% With DRAM and HBM Booked Through 2029
  - [china] AMD Stock Falls 2.4% on China Chip Curbs Despite 'Not Material' China GPU Sales
  - [china] Nvidia Stock Edges Lower as House Votes on China Chip Curbs
  - [china] Russia’s Putin praises giant Arctic gas field once intended for exports to China
  - [korea] South Korea freezes Q1 2027 electricity rates, mulls doubling fuel-cost cap
  - [china] Argentina taps China facility to ease debt repayment concerns
  - [taiwan] TSMC’s $22.6 Billion Texas Bet Could Reshape America’s Chipmaking Landscape
  - [china] Putin praise for giant Arctic gasfield once slated for exports to China
  - [china] Chip-equipment stocks slide as House readies vote on Senate’s China chip bill
  - [japan] Japan Week Ahead: After BOJ’s 7th Rate Hike in Current Cycle, Markets Are Already Eyeing March Move amid Risin
  - [china] Bundesbank: China's global competition has become a hindrance to German export growth | International
  - [japan] Trust Stamp Targets Japan Commercial Rollout In Fiscal 2027
  - [china] Explainer-How a new US bill aims to limit chip access for China’s AI giants
  - [japan] PharmAla Reports First Profitable Fiscal Year, Return Of U.S. Rights To Ala-002 And Japanese Patent Grant
  - [china] China's exports of rare earth magnets to the United States increased by 20% in November, while exports to Japa
  - [japan] The Bank of Japan faces a political test to raise interest rates in 2027 and may remain on hold after the summ
  - [japan] Yomiuri: Japan Eyes 1.9 Trillion Yen Budget Boost for Homegrown Chips and AI
  - [korea] Coinbase, Kakao Pay partner on Korean won stablecoin business
  - [china] Shenzhen Kinwong Electronic Plans To Raise Up To 4.5 Billion Yuan Via Bond Issue
  - [japan] Yomiuri: Japan, South Korea Sign Memorandum on LNG Supply Chain Cooperation
  - [china] LPR has remained unchanged for 19 consecutive months. Is it expected to cut interest rates next year?
  - [china] China to resume sulphuric acid exports from 2027, consultancy says
  - [korea] Kakao Pay and Coinbase Want to Move Korean Won Across Borders in Seconds
  - [korea] What lower chip prices could mean for South Korea's economy
  - [japan] Prime Minister Takaichi's next fiscal year budget plan revealed this week's cabinet decision policy
  - [japan] Analysis-Bank of Japan’s rate-hike push faces political test in 2027
  - [japan] Kitahiroshima City, Hokkaido, home of Nippon Ham, undergoes financial reform and freezes some related expendit
  - [japan] Bank of Japan will raise interest rates, carefully monitoring the impact of interest rates on the real economy
  - [japan] Modest Short Yen Positions Could Limit Recovery — Market Talk

## O que fazer

1. Visite os portais do checklist abaixo, priorizando **oficial e estatal**
   antes de wire. Foque nas últimas 72 horas.
2. Selecione só o que for **macroeconômico**: política monetária, fiscal,
   câmbio, inflação, atividade, comércio, imobiliário, indústria e chips,
   ou sinalização de autoridade. Nada de tape de bolsa, corporativo isolado,
   esporte ou cultura.
3. Responda **só com o JSON** no formato abaixo, num bloco ```json.
   Ele vai ser colado no painel, então nada de texto fora do bloco.

## Checklist por país

**🇯🇵 Japão** (`region: "japan"`)
  - MOF Japan — mof.go.jp (orçamento, emissão de JGB, tributário)
  - Bank of Japan — boj.or.jp/en (statement, minuta, discursos do governador)
  - NHK World English — www3.nhk.or.jp/nhkworld (sem RSS público, precisa de olhada manual)
  - Kyodo News English, Reuters Japan, Nikkei Asia

**🇨🇳 China** (`region: "china"`)
  - PBoC — pbc.gov.cn (OMO, MLF, LPR, compulsório)
  - NBS — stats.gov.cn e Alfândega (GACC) para comércio
  - State Council / 国务院 e comunicados do Politburo
  - Xinhua English, Caixin, SCMP Economy, Yicai

**🇹🇼 Taiwan** (`region: "taiwan"`)
  - CBC — cbc.gov.tw (decisão de juros, gestão do TWD)
  - DGBAS — eng.stat.gov.tw (PIB, CPI) e MOF para comércio
  - Executive Yuan / 行政院 (pacotes fiscais)
  - Focus Taiwan (CNA), Taipei Times, DIGITIMES

**🇰🇷 Coreia do Sul** (`region: "korea"`)
  - Bank of Korea — bok.or.kr/eng (Base Rate, minuta, outlook)
  - KOSTAT e MOTIE (exportação dos 20 primeiros dias do mês)
  - Yonhap English, Korea Herald, KED Global
  - 한국경제 e 매일경제 para a leitura doméstica

## Regras rígidas

- **Nunca invente URL, título ou data.** Se não abriu a página, não inclua.
- `title_en` sempre em inglês. Se a fonte for JA/ZH/KO, traduza você e ponha
  o texto original em `title_original` com o `lang_original` correto.
- `region` é o país principal da notícia, um de: `japan`, `china`, `taiwan`, `korea`.
- `topics` é uma lista com um ou mais de: `monetary`, `fiscal`, `fx`, `inflation`, `activity`, `trade`, `property`, `industrial`, `signaling`.
- `published_utc` em ISO 8601 com offset. Se a fonte só der a data, use 12:00Z.
- Entre 8 e 25 itens. Qualidade acima de volume.

## Formato exato do arquivo

```json
{
  "items": [
    {
      "title_en": "Japan's MOF plans record JGB issuance for FY2027",
      "title_original": "財務省、2027年度の国債発行額を過去最大に",
      "url": "https://www.mof.go.jp/...",
      "region": "japan",
      "topics": ["fiscal"],
      "published_utc": "2026-12-21T23:42:52+00:00",
      "source_name": "MOF Japan",
      "lang_original": "ja"
    }
  ],
  "notes": "opcional — o que você checou e não rendeu nada"
}
```

`title_original`, `lang_original` e `notes` são opcionais. O resto é obrigatório.
Itens sem `title_en`, sem `url` ou com `region` inválida são descartados em
silêncio pelo pipeline.

## Depois de responder

A pessoa cola o JSON no campo **Resultado da IA** do painel e clica em
**Enviar**. O painel grava o arquivo no repositório e dispara uma coleta,
que funde o manual com o automático.

