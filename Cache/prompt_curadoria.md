atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-30T22:02:52.688318+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1072
  🇨🇳 China          976
  🇹🇼 Taiwan         292
  🇰🇷 Coreia do Sul  660

## O que já está no feed (não repita)

  - [japan] ``Countries where you can travel cheaply and comfortably even with a weak yen'' A 50-year-old woman visited tw
  - [japan] Is there a fear of accelerating price increases? Behind the scenes of the record-high 151 trillion yen budget 
  - [korea] North Korea Leader Kim Jong Un To Russia's Putin: Positive Development Of Relation And Expanding It Into New S
  - [japan] A weight loss facility that charges 300,000 yen for 3 months has been withdrawn after 10 years of deficit... S
  - [japan] Quarterly New Year's Gift Stock Ranking ① "Next fiscal year's profit increase rate & next fiscal year's profit
  - [japan] Computers and smartphones: Should you buy now or wait? Even with a 60% price cut for SSDs, they're about twice
  - [korea] SK Hynix in spotlight as BofA cuts estimates on weak China demand
  - [japan] Financial normalization will not end with the Bank of Japan's interest rate hike alone; the "negative legacy" 
  - [korea] SK Hynix's ASML Deal Isn't Micron's Only Problem — Barrons.com
  - [korea] Midday Need to Know: Oracle secures financing for AI chips, Apple agrees to price hike for Samsung & more
  - [china] Year in Review: Flexible Work and AI Reshape China’s Employment Debate
  - [china] China Tightens Corporate Payment Controls After AI-Assisted Thefts
  - [korea] REG - Leverage Shares PLC Leverage - 3x HNX3 $ Leverage - 3x HNX3 £ - Results of Adjourned Meeting - 3x SK Hyn
  - [korea] SK Hynix Sends a $7 Billion Signal to ASML Stock Investors
  - [korea] ASML Lands $6.94 Billion Chip Equipment Deal From SK Hynix
  - [taiwan] Wedbush Has a bullish Message For TSMC Stock Investors
  - [china] China fires off new EV subsidies to spark demand
  - [china] (China Economic Roundtable) China to tap consumption, investment to boost domestic demand
  - [japan] Dollar, Swiss Franc, Yen Rise on Safe-Haven Demand in Holiday-Thinned Trade — Update
  - [china] YRD: A CNY 4.01 billion allowance drove a steep loss amid a shift to asset-light operations
  - [korea] Apple agrees to pay Samsung 30% more for mobile memory chips: report
  - [china] China Issues New Rules to Curb Food Delivery Subsidy Competition
  - [japan] Record number of re-imported cars Improved quality
  - [china] Is China’s return to US coal a demand rebound, or just a chip in trade bargaining?
  - [japan] Stronger dollar hovers near 22-month high ahead of Fed minutes while yen firms
  - [taiwan] Taiwan Semiconductor capex could reach $80B in 2027, Wedbush says
  - [china] Chinese EV-Maker Stocks Rally on New Subsidies — WSJ
  - [korea] SK Hynix Stock Gains After $7 Billion ASML Equipment Deal
  - [china] No panic over US chip ban as it may spur China’s breakthrough: state media
  - [china] China Set to Start With Measured Retaliation Over US Chip Curbs
  - [korea] SK Hynix sobe após acordo de US$ 6,94 bi com ASML para ampliar capacidade de IA
  - [korea] SK Hynix stock rises as $6.94B ASML DUV equipment deal boosts AI capacity
  - [china] China's State Council appoints, removes officials
  - [korea] Samsung SDI to Acquire Stellantis's Stake in U.S. Battery-Manufacturing Joint Venture for $811.9M
  - [korea] SK Hynix to buy DUV scanners from ASML for €6.53 billion
  - [taiwan] Mainland Affairs Council: The proportion of ECFA early-harvest goods in Taiwan’s exports to the mainland dropp
  - [korea] SK Hynix to buy $6.9 billion worth of DUV chipmaking tools from ASML
  - [china] China Ecological Land Management Enters Framework Deal For Possible Shanghai Suyuan Information Technology Acq
  - [japan] Dollar climbs, hovers near 22-month high ahead of Fed minutes; yen firms
  - [korea] Apple deve pagar 30% a mais à Samsung por DRAM: entenda o motivo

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
      "published_utc": "2026-12-30T22:02:53+00:00",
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

