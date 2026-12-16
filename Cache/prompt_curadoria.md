atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-16T11:52:44.338834+00:00
Total: 3000 manchetes

  🇯🇵 Japão          979
  🇨🇳 China          935
  🇹🇼 Taiwan         299
  🇰🇷 Coreia do Sul  787

## O que já está no feed (não repita)

  - [japan] Ministry of Education, Culture, Sports, Science and Technology's scientific research funding adjusted to recor
  - [china] BYD warns of potential impact from higher UK tariffs on Chinese electric vehicles - report
  - [china] How Nvidia Chief Executive Jensen Huang Got Involved in China's Chip and Espionage Scandal
  - [taiwan] TSMC Selects Texas For $22.6B Chip Campus — CEO Wei Cites ‘Immense Market Demand’ For Advanced Silicon
  - [taiwan] TSMC Stock Rises After $22.6 Billion Texas Chipmaking Expansion Plan
  - [japan] Ahead of the Bank of Japan meeting on December 17-18, Japan Post Bank's regular savings will drop to 0.500% pe
  - [taiwan] TSMC Selects Texas Site for $22.6 Billion Chip-Making Campus — Update
  - [china] The 10-Point: China's Military Orders Nvidia AI Chips for Robots and Drones Despite U.S. Bans — WSJ Newsletter
  - [china] AM Markets Need to Know: Trump backs Nvidia CEO, China chip scrutiny grows, and more
  - [japan] Metaplanet appoints Forvis Mazars Japan as temporary auditor after regulator sanctions previous firm
  - [japan] Citi sees NZD/JPY falling below ¥80 in coming months
  - [china] Volkswagen is considering adapting software made in China for the European market, says source
  - [china] China Longyuan Power Approves Capital Increase To Jiangmen Wind Power
  - [japan] Yen Has Scope to Recover in 2027, But Patience is Key — Market Talk
  - [japan] JI-I: Special tax measures for small and medium-sized enterprises reduced and continued, but ``considering inc
  - [china] China Says Trump Vowed to ‘Cooperate’ on Chips At Xi Dinner
  - [taiwan] REG - Hon Hai Prec.Ind.Co - Subsidiary Acquisition of AI Cluster & Equip
  - [japan] [The editor-in-chief explains the New Year issue of the quarterly report] Accelerating polarization of busines
  - [china] China Vanke proposes 5% upfront payment, 3-year extension for yuan bond due December 28
  - [japan] BOJ Meet, Holiday Season Offer Yen Intervention Windows — Market Talk
  - [taiwan] TSMC picks Texas for $22.6B chipmaking campus
  - [taiwan] Taiwan stocks rebounded strongly on the eve of the central bank's decision, with the New Taiwan dollar rising 
  - [japan] Yen Weakens Further in Face of Relentless Dollar Strength — Market Talk
  - [japan] The yen price has fallen slightly due to expectations that the US will continue to raise interest rates from n
  - [taiwan] UK CPI annual growth rate remained at 3.6% in November and the central bank is expected to raise interest rate
  - [taiwan] TSMC Selects Texas Site for $22.6 Billion Chipmaking Campus
  - [korea] [Jungang-ro 365] Housing stability in the era of high interest rates
  - [china] China stocks wobble, HK dips as investors focus on US-China talks
  - [korea] Bank of Korea governor warns relocation from Seoul would undermine independence, credibility
  - [china] Trump Says U.S. Is Willing to Export More Semiconductors to China
  - [korea] South Korea Buybacks Polarize: 467 Firms, 13 Trillion Won; Samsung and SK Hynix, 87 Trillion
  - [korea] [MK Economist] Who Reaps the Rewards of South Korea's 4.1% Growth Forecast?
  - [china] Gd Power Development And Unit Plan To Acquire Some Assets From Controlling Shareholder For 2.5 Billion Yuan
  - [china] King Yuan Electronics Plans To Sell 150 Million New Shares Via Rights Issue
  - [taiwan] TSMC A Stronger Buy After AI Selloff, Goldman Sachs Says, As Chip Stocks Rally On US-China Cooperation Hopes
  - [korea] U.S. Congress Seeks AI Chip Export Records for 10 Countries, Including South Korea
  - [japan] Dollar advances against yen and Aussie as rate hikes loom By Reuters
  - [china] China's May Face Subdued Consumption in Near Term — Market Talk
  - [china] China May Face Subdued Consumption in Near Term — Market Talk
  - [korea] South Korea shares edge up as chipmakers shake off Fed rate-hike, AI jitters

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
      "published_utc": "2026-12-16T11:52:44+00:00",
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

