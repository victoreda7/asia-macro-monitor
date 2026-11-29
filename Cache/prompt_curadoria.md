atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-11-29T23:32:50.125660+00:00
Total: 3000 manchetes

  🇯🇵 Japão          969
  🇨🇳 China          961
  🇹🇼 Taiwan         346
  🇰🇷 Coreia do Sul  724

## O que já está no feed (não repita)

  - [taiwan] Weekly Recap: TSMC October revenue and Q4 forecast and China delivery pause
  - [japan] “Beware of Bank of Japan Governor Ueda’s remarks” Today’s Bonds by Cow and Bear (Morning) November 30, 2026 (H
  - [japan] BOJ likely to raise rates in December, may reach 2.25% next year, Maeda says
  - [china] US to Tighten Controls If Chips Reached China, Hassett Says
  - [china] In China, condominium prices have plummeted to "the price of Chinese cabbage"... Rooms costing 50 million yen 
  - [japan] Consumption tax reduction bill less than two weeks until end of session, debate and talks between ruling and o
  - [japan] In response to food tax cuts, Skylark Chairman talks about the challenges and chances of success in the "ghost
  - [japan] Ministry of Health, Labor and Welfare considers legal revisions and formulation of guidelines to regulate busi
  - [china] Nvidia faces congressional scrutiny as Huang returns, China chip questions persist
  - [japan] Japan's China imports to top $188bn in 2026, led by electronics and autos
  - [china] Xi’s Politburo Purge Is More Than Political
  - [china] U.S. to tighten chip export controls if China diversion confirmed, Trump aide says
  - [china] Suzhou Lieqi Says To Sell 13.75 Mln Shares At 97.53 Yuan Apiece In Shenzhen Listing
  - [japan] Asahi suspension of publication of analysis article on Prime Minister's press conference
  - [china] Nvidia's Blackwell Chips Reach China, Elon Musk On Robots and More: This Weekend in Tech
  - [china] Trump's GDP Boost, China's Power Surge, Peter Schiff's Crisis Warnings and More: This Week in Economics
  - [taiwan] Business groups urge post-election unity, energy policy shift
  - [korea] Samsung Electronics to Unveil Humanoid Robot at CES 2027, Challenging Tesla's Optimus: Report
  - [china] Hubei Zhenhua Chemical Says To Repurchase Shares For Up To 200 Mln Yuan
  - [japan] With the Republican Party's crushing defeat and the "consumer revolt" against tariffs, the Democratic Party re
  - [korea] Even if the government's reform plan to ease the comprehensive real estate tax passes the National A..
  - [korea] The Export-Import Bank of Korea announced on the 29th that it will provide 700 billion won worth of
  - [japan] Japan mulling 5-yr defense spending below 60 tril. yen, U.S. unhappy
  - [japan] TOTO Rapidly growing in semiconductor business
  - [korea] Bank of Korea raises base interest rate by 3.25%... Third raise this year
  - [korea] Samsung Electronics plans to unveil first humanoid robot in January - Reuters
  - [japan] Consumption tax reduction related bill Ruling party seeks cooperation in enacting bill Opposition parties are 
  - [korea] Samsung Electronics prepares to launch its first humanoid robot
  - [korea] Samsung Electronics gears up for debut of its first humanoid robot
  - [japan] Japan's EV subsidy program runs dry, leaving dealers and drivers in lurch
  - [japan] Semiconductor design firm Arm's licensing revenue has increased by 50%; AI demand is "not slowing down at all"
  - [japan] Bank of Japan Warns Stablecoins Could Fragment Global Money
  - [japan] [Serious Battle] Open AI vs. Apple, litigation battle over illegal use of confidential information and employm
  - [korea] Hyundai E&C offers 10-year rental housing in Uijeongbu
  - [japan] ``Population doesn't lie'', so we can survive by ``converting real estate into a trading company'' instead of 
  - [japan] The Bank of Japan meeting will be held from December 17th to 18th, and due to the previous interest rate hike,
  - [china] Although he received a great response by revealing the ``47 million unemployed'' who had disappeared from Chin
  - [japan] How did a small village with a population of only 110 become a "coveted luxury residential area"? "Unexpected 
  - [taiwan] KMT incumbent Chang San-cheng wins 2nd term as Taoyuan mayor (update)
  - [taiwan] KMT incumbent Chang declares reelection win in Taoyuan mayoral race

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
      "published_utc": "2026-11-29T23:32:50+00:00",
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

