atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-24T09:22:51.781042+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1058
  🇨🇳 China          939
  🇹🇼 Taiwan         319
  🇰🇷 Coreia do Sul  684

## O que já está no feed (não repita)

  - [china] Rare earth stocks drop as U.S.-China trade truce extension eases supply fears
  - [china] Total assets of China's central SOEs surpass 100 trln yuan for 1st time
  - [japan] The mainstream budget for Christmas cakes is ``less than 5,000 yen.'' Some stores have raised prices for the s
  - [china] U.S. inflation sticky, Washington-Beijing truce extended - What’s moving markets
  - [china] Treasury Yields Fall, Eurozone Yields Steady After U.S.-China Trade Truce
  - [taiwan] Personnel changes of the central bank: Wu Guihua, director of the central bank, retires and is promoted | Sank
  - [china] Air China Cargo To Absorb Wholly-Owned Subsidiary
  - [japan] Japan futures close at over 15-year high on US-China trade truce extension
  - [korea] Export-Import Bank Seeks to Split Hanwha Ocean's 1.3 Trillion Won Perpetual Bonds
  - [china] European shares inch towards 1-month highs as U.S.-China truce fuels 6-day rally
  - [taiwan] Exports of machinery and electrical products hit double highs in November before AI data center construction b
  - [china] China simplifies cross-border trade forex settlement starting Feb. 1, 2027
  - [taiwan] The U.S.'s chip export control measures have been assessed to have limited impact on Taiwan's economy | Politi
  - [japan] Third interest rate hike in a year, first in 37 years. Former Bank of Japan council member: ``The world is in 
  - [japan] Issuance of the Inflation-Indexed Bonds in January-March 2027
  - [taiwan] G-Tech targets military drones and semiconductor equipment for growth
  - [china] Trump Hints He’ll Veto China Chip Export Bill
  - [japan] Primax Working With Systems Integrator Customer on Food Service Delivery Robot Project in Japan; Foxconn Techn
  - [china] US, China agree to extend trade truce for six months despite chip tensions
  - [china] China accuses U.S. of abusing trade remedies and export controls in 2026 WTO report
  - [korea] Samsung plans 1.4nm pilot line in 2027 to challenge TSMC
  - [japan] Prime Minister Takaichi’s budget proposal for next year “balances strong economy and fiscal sustainability”
  - [china] Stock prices rise as tensions ease as extension of US-China trade war ``truce'' ends
  - [japan] Prime Minister Takaichi to confirm economic cooperation with Iraqi Prime Minister, arrange first summit in 9 y
  - [china] U.S. Extends Trade Truce With China to July — WSJ
  - [china] US, China trade truce lends Christmas lift to stocks By Reuters
  - [taiwan] Interview Part 1: Taiwan project for TSMC-donated chip tools delayed to 2031, says NIAR president
  - [japan] Why has Prime Minister Takaichi avoided an "official press conference" more than a year after his "work, work.
  - [china] China, U.S. Agree to Extend Trade Truce for Six Months
  - [japan] Bank of Japan Governor Ueda focuses on AI in decision to raise interest rates
  - [japan] AI trends are important when considering the pace of interest rate hikes, impacting the economy and prices Ban
  - [china] US, China trade truce lends Christmas lift to stocks
  - [japan] Oasis Management Signs Agreement With Bain That It Will Tender Shares In Kakaku.Com At 3,850 Yen If Counter Of
  - [japan] Today's Oha Biz 12/24 (Thursday) Next year's budget proposal General account is the largest ever
  - [china] Asia stocks gain as U.S.-China trade truce extension lifts sentiment
  - [japan] Bank of Japan Governor Ueda: AI trends are an important factor in considering interest rate hikes
  - [japan] Auction Result of 2-Year JGBs on December 24, 2026 (For JGB Market Special Participants)
  - [japan] At 3:00 p.m., the dollar was flat at around 161 yen, limited impact from Bank of Japan governor's remarks (Reu
  - [japan] Budget for FY 2017 and second supplementary budget for FY 2016 to be decided tomorrow; Prime Minister Takaichi
  - [japan] Budget for FY2017 and second supplementary budget for FY2016 to be decided tomorrow Prime Minister Takaichi: `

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
      "published_utc": "2026-12-24T09:22:52+00:00",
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

