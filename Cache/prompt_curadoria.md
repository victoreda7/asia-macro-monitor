atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-04T12:42:42.916648+00:00
Total: 3000 manchetes

  🇯🇵 Japão          978
  🇨🇳 China          930
  🇹🇼 Taiwan         295
  🇰🇷 Coreia do Sul  797

## O que já está no feed (não repita)

  - [china] EU imposes anti-subsidy duties on some China tyre and paper products
  - [china] Zoomlion Welcomes Almost 1,000 International Customers to Its Smart Manufacturing Facilities during bauma CHIN
  - [japan] Former Foreign Minister Iwaya revised the three security documents: “Defense costs should not be covered by ta
  - [china] China Merchants Bank Plans 2026 Interim Cash Dividend Of 1.043 Yuan Per Share
  - [taiwan] Trump to break ground on TSMC Arizona expansion at heart of US chipmaking push
  - [taiwan] Trump will begin work on TSMC expansion in Arizona, center of US chipmaking push
  - [china] Huang Admits In Bipartisan Grilling AI Chips Were Likely Smuggled To China
  - [taiwan] The New Taiwan Dollar depreciated by 3.5 cents. Central Bank: The strong dollar will peak when the U.S. raises
  - [japan] Japan approves fiscal 2027 budget policy
  - [taiwan] The stock market crash triggered record foreign remittance outflows, and the central bank stabilized foreign e
  - [korea] Sk On To Sell 49% Stake In Beijing Besk Technology To Beijing Automotive Group For 336 Million Yuan - Yonhap
  - [taiwan] REG - Hon Hai Prec.Ind.Co - Company's Acquisition of Real Estate ROU Assets
  - [korea] OECD revises up S. Korea's economic growth outlook for 2026 to 3.8 pct
  - [japan] Yen exchange rate: Japan-U.S. finance ministers' meeting did not provide material for yen buying
  - [china] China central bank official says trade imbalance debate too focused on surpluses
  - [japan] Japan's memory chip maker Kioxia files draft registration for U.S. listing
  - [korea] [Photo] BOK, FSS and KMA Conference on Climate Response
  - [taiwan] Taiwan reports 1st imported case of new PJ.2.1 COVID-19 variant
  - [china] Nvidia lawyer says Chinese tech giants gave US government feedback on planned chip sale guardrails
  - [japan] Yomiuri: Daito Trust Construction Eyes 5 Billion Yen Target for Trailer Hotel Business
  - [taiwan] Taiex plunges over 1,000 points amid fears of tighter U.S. export controls
  - [japan] Japan futures dip on falling oil prices; log second weekly gain on yen slump
  - [china] Key facts: NVIDIA Probes Diversions; China Export Curbs, $130B Forecast
  - [japan] Japan finalising plan to hike 5-year defence budget to 70 trillion yen, sources say
  - [taiwan] TSMC to continue site search after Cabinet approves Longtan expansion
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
      "published_utc": "2026-12-04T12:42:43+00:00",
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

