atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-21T05:02:44.790328+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1097
  🇨🇳 China          872
  🇹🇼 Taiwan         314
  🇰🇷 Coreia do Sul  717

## O que já está no feed (não repita)

  - [japan] Balance of the Fiscal Loan Fund (End of November 2026)
  - [korea] Kakao Pay, Coinbase To Collaborate On KRW Stablecoin Business To Enhance Tech And Global Reach
  - [japan] Japan eyes combined budgets of over 150 trillion yen, TBS says
  - [china] U.S., China Likely to Extend Trade Truce Ahead of January Deadline — Market Talk
  - [japan] [Original] Next year's budget proposal and this year's supplementary budget proposal will be adjusted to a com
  - [japan] Japan's Marubeni to launch real estate fund in India
  - [china] The central bank reveals five major risks in the development of AI. China’s expansion into non-U.S. markets ma
  - [china] The central bank reveals risks in the development of AI. China’s expansion into non-U.S. markets may crowd out
  - [taiwan] Luxury home lines raised by tens of millions! Yongqing Housing: Transaction volume of mid- to high-priced resi
  - [china] U.S. Blacklists Entities Supplying China With AI Chips, Cloud Compute
  - [korea] South Korea says central bank move will not undermine BOK's creditworthiness or independence
  - [china] Yuan steady after China holds lending rates, investors await US inflation data
  - [japan] Bank of Japan Governor Ueda's true thoughts in ``Wages not answered'' and ``AI not asked'' at press conference
  - [japan] Japan Chip-Related Stocks May Have Been Oversold — Market Talk
  - [japan] Palliser Capital Proposes Hirose Electric Execute JPY 200B Share Buyback Over Next Two Financial Years
  - [japan] Stock price rise Buy orders for semiconductor-related stocks
  - [korea] South Korea presidential office sees no link between central bank relocation and creditworthiness
  - [taiwan] TSMC Rises 3.1%; Foxconn Technology Up 1.35%
  - [japan] Japan's yen interventions make 'Mrs. Watanabe' an unlikely winner
  - [japan] Japan Chip-Gear Stocks Fall on Worries Over US Export Curbs
  - [japan] Marubeni To Establish Real Estate Fund In India Of Up To 73 Billion Yen, Nikkei Reports
  - [korea] Hnk Machine Tool Wins 6.4 Billion Won Order
  - [japan] Japan Chip-Gear Stocks Fall on Concern Over US Export Controls
  - [china] Jensen Huang, Nvidia Should Put 'American Security' Before Profits, Says Chuck Schumer as House Moves to Block
  - [japan] BOJ Likely to Continue to Raise Rates in March 2027 — Market Talk
  - [japan] Japan bond yields steady after BOJ hike and ahead of inflation reports
  - [japan] (Research Paper) IMES DPS: Supply Shocks and Inflationary Pressures in Global Value Chains: The Role of Networ
  - [japan] (Research Paper) IMES DPS: Monetary-Fiscal Nexus and Unintended Equilibria
  - [china] CHINA PBOC CONDUCTS CNY396 BLN VIA O/N REVERSE REPO MON
  - [china] Omdia: Mainland China PC Shipments Fall 9% in 3Q26 as Market Faces a Further 14% Decline in 2027
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7083 MON VS 6.7060
  - [japan] "The Bank of Japan's interest rate hike is still on its way" Today's Bonds by Cow and Bear (Column) December 2
  - [china] The central bank launched a 396 billion yuan overnight reverse repurchase operation with an interest rate of 1
  - [korea] South Korea freezes Q1 2027 electricity rates, mulls doubling fuel-cost cap
  - [china] On December 21, the central bank launched a 396 billion yuan overnight reverse repurchase operation.
  - [china] The central bank conducts 396 billion yuan of overnight reverse repurchase operations today
  - [china] Central Bank: On December 21, it launched a 396 billion yuan overnight reverse repurchase operation
  - [japan] Nikkei average rose last week; focus on US Fed-oriented price index (TV Asahi (ANN))
  - [china] China to move towards more aggressive fiscal policy in 2027 - maintain necessary spending and improve efficien
  - [taiwan] Key facts: TSMC plans $22.6B Texas site; gets over $261M in grants; November revenue up about 63.5%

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
      "published_utc": "2026-12-21T05:02:45+00:00",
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

