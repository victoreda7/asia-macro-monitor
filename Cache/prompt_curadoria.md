atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-04T08:02:45.383282+00:00
Total: 3000 manchetes

  🇯🇵 Japão          981
  🇨🇳 China          931
  🇹🇼 Taiwan         290
  🇰🇷 Coreia do Sul  798

## O que já está no feed (não repita)

  - [japan] Japan finalising plan to hike 5-year defence budget to 70 trillion yen, sources say
  - [korea] Amazon Reportedly Eyes Samsung And SKHY For Trainium4 — Analyst Sees TSMC Moment In Memory’s Next Downturn
  - [china] China's Full-Year GDP Growth May Reach 4.6% for 2026 — Market Talk
  - [korea] 500 Billion Won for Korean-Style Sovereign Wealth Fund ... Next Year's MOEF Budget Set at 39 Trillion Won
  - [china] Shiseido To End Production At Shanghai Factory Of Chinese Subsidiary Shiseido Cosmetics
  - [korea] Bank of Korea Governor Shin Hyun-song "Overseas extreme weather also has an impact on monetary policy conditio
  - [japan] Stock price below 60,000 yen Sell orders centered on AI/semiconductor related stocks
  - [japan] (Research Paper) Households' Inflation Expectations Formation: the Role of Perceived Inflation and Inflation E
  - [japan] BOJ sees rising inflation risks, but no wage-price spiral, sources say
  - [china] Shiseido Company, Limited - Notice Regarding The End Of Production At The Shanghai Factory Of Chinese Subsidia
  - [japan] Kioxia Holdings Corporation - To Buy Back Up To 25% Own Shares Worth 2.2 Trln Yen
  - [japan] [Today's Oha Biz Friday, December 4th] “The yen is weak for the first time in about 4 months” What is the back
  - [korea] What Top Investors Are Doing Now: Buy Plunging Chips, Sell Hyundai Mobis
  - [japan] Keio Corporation - To Buy Back Up To 2.9% Of Own Shares Worth 10 Billion Yen
  - [korea] Samsung Electronics wins record $200b export award amid AI memory boom
  - [korea] Samsung Electronics wins record US$200 bln export award amid AI memory boom
  - [japan] Chitose takes manufacturing, Sapporo focuses on R&D as Rapidus leads Japan's semiconductor revival
  - [japan] Japan-born imitation crab boom comes back home in higher food costs
  - [korea] Why is SK Hynix stock sliding today?
  - [korea] Why is Samsung Electronics stock sliding today?
  - [korea] Hyosung TNC Wins $1 Billion Export Tower: Hyosung Heavy Industries Executive Kim Gets Merit Order
  - [japan] Japan Property Developer Eyes Cram School Deals as Costs Rise
  - [china] NVIDIA Huang CEO acknowledges the possibility of bypassing exports to China [Explanation]
  - [china] The unexpired balance of MLF of the People's Bank of China remains at 7.2 trillion yuan, and the next maturity
  - [china] Cheetah Mobile 3Q Global Enterprise SErvices Rev CNY 64.1M, Down 37.8% >CMCM
  - [china] LX: A CNY 596M Q3 loss accompanies a sharp shift toward asset-light growth
  - [china] China's yuan eases as dollar gains on Fed tightening bets
  - [japan] Yen Again Facing Intervention Risk Ahead of Fed, BOJ Meetings
  - [korea] AI storage boom lifts NAND sales to record, locks up 2028 supply
  - [japan] House of Councilors Liberal Democratic Party/Ritsunmin Consumption Tax Reduction Bill Requests Prime Minister'
  - [korea] SK Hynix Stock Rockets in Seoul, Kospi Heads Toward Third Bull Market Of 2026 As Chip Stocks Roar Back: SanDis
  - [taiwan] IEAT 2026 International Wine Products Trade Promotion Conference Gathers Wines from 30 Countries, and the Exhi
  - [japan] JGB Yields Rise Ahead of U.S. Jobs Data — Market Talk
  - [china] Nvidia lawyer says Chinese tech giants gave US government feedback on planned chip sale guardrails
  - [taiwan] Renesas reportedly plans JPY70B purchase of Sharp LCD plant for AI semiconductor hub
  - [korea] Corporate lending expansion widens in Q3: BOK
  - [china] Both outright buyouts and overnight reverse repurchases have increased in volume, and the central bank has tak
  - [china] China's carbide cutting tool exports to Japan double amid tungsten curbs
  - [japan] Japan futures on track for second weekly gain on yen slump, Tokyo equity rally
  - [korea] Gyeongsangbuk-do Attracts the Most Regional Revitalization Investment Fund Projects Nationwide, Paving the Way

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
      "published_utc": "2026-12-04T08:02:45+00:00",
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

