atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-14T15:25:10.523576+00:00
Total: 3000 manchetes

  🇯🇵 Japão          940
  🇨🇳 China          926
  🇹🇼 Taiwan         302
  🇰🇷 Coreia do Sul  832

## O que já está no feed (não repita)

  - [japan] Panasonic: BSO shifts toward integrated, AI-enabled solutions, targeting JPY 500 billion+ AOP by FY 2033
  - [china] China Wan Tong Yuan (Holdings) Says No Progress In JV Company's Application For Cemetery JV Project Approvals
  - [china] 500 billion yuan buyout reverse repurchase is coming. The central bank will continue to reduce liquidity to av
  - [china] China’s new yuan loans rebound more than expected on policy support
  - [japan] Food consumption tax reduction law passed in an unprecedented reversal from 8% to 1%
  - [japan] Japan manufacturers' business confidence hits highest level since 1991
  - [japan] Top German arms maker Rheinmetall eyes Japan as export hub: CEO
  - [japan] Japan passes 2-year food tax cut as fiscal pressures rise
  - [china] Economic Watch: China's yuan loans post reasonable growth in first 11 months
  - [china] The People's Bank of China will launch a 500 billion yuan six-month buyout reverse repurchase operation
  - [china] The central bank will carry out 500 billion yuan of buyout reverse repurchase operations and 400 billion yuan 
  - [china] The central bank will launch a 500 billion yuan buyout reverse repurchase operation
  - [china] The central bank takes action! The 500 billion yuan buyout reverse repurchase operation is here
  - [korea] Samsung weighs $227 mn investment in S.Korean AI chip unicorn Rebellions
  - [japan] High-priced Christmas “pure white cake”
  - [japan] The “side effects” of the consumption tax cut make the industry anxious
  - [taiwan] TSMC expresses interest in phase 3 of Longtan Science Park: NSTC head
  - [korea] Korean police probe suspected illegal export of torpedo tubes to Taiwan
  - [china] China’s Economic Policy for 2027 Central Finance Office: Fiscal expenditures will only increase but not decrea
  - [china] Central Bank: On December 15, it will launch a 500 billion yuan six-month buyout reverse repurchase operation
  - [japan] Japan passes two-year food tax cut in win for PM Takaichi By Reuters
  - [japan] [Details] Consumption tax reduction related law passed and enacted at the plenary session of the House of Coun
  - [china] China Unveils Major Tax Reform Plan in Move to Spur Consumption
  - [japan] Adjustments will be made to defense funding, including a review of special tax measures for corporate taxes.
  - [korea] BOK Makes First Purchase of Domestically Produced Gold
  - [china] China's rare earth export control impacts supply chain, expected to become an important topic at Sichuan-Xi me
  - [china] China Lifts Sanctions on German Company in ASML Supply Chain
  - [china] Huawei Eyes Record 2026 Revenue as AI Chip Business Grows
  - [korea] BOK resumes gold purchases for first time in 13 years, buys 350 kg domestically
  - [japan] Bank of Japan December Tankan, business confidence at the highest level in 35 and a half years, investment app
  - [japan] Support rate for each party: “Liberal Democratic Party” 34.9% “No support” 39.8% NHK public opinion poll
  - [japan] High approval rate for the city cabinet: 51%, 34% disapproval, NHK survey
  - [japan] Indicator of quality: “Response rate” Reasons for not “correcting” the results
  - [china] Xi Arrives for G20 as US Shrugs Off China’s Chip Threats
  - [china] Financial data from the central bank in November: social financing stock increased by 7% year-on-year, M2 incr
  - [china] Central Bank: Will launch 500 billion yuan buyout reverse repurchase operation on December 15_Comprehensive In
  - [china] Central Bank: Will launch 400 billion yuan 14-day reverse repurchase operation on December 15_Comprehensive In
  - [china] Foreign Investors Face Risks as China Chipmaker Faces Delisting
  - [china] The central bank will launch a 900 billion yuan reverse repurchase operation tomorrow
  - [japan] Yen market price declines; outlook widens as interest rate differential between Japan and the U.S. widens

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
      "published_utc": "2026-12-14T15:25:10+00:00",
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

