atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-10T07:22:43.858610+00:00
Total: 3000 manchetes

  🇯🇵 Japão          924
  🇨🇳 China          895
  🇹🇼 Taiwan         303
  🇰🇷 Coreia do Sul  878

## O que já está no feed (não repita)

  - [taiwan] TSMC's 4Q Revenue Likely Weighed by China Shipment Halt — Market Talk
  - [korea] Due to additional U.S. tightening, the interest rate gap between Korea and the U.S. increases by 1% again... B
  - [japan] Japan futures rise for fourth session, hit 2-month high on weaker yen
  - [japan] Dollar firms after Fed’s hawkish hike; weak yen spurs trader caution
  - [taiwan] Gigabyte says it followed export rules as Nvidia reviews Taiwan chip flows
  - [korea] 7-Eleven Korea’s exports more than quintuple on K-food boom
  - [korea] The Bank of Korea plans to further increase the base interest rate, up to 3.75% next year.
  - [japan] Japan's Nikkei ends higher as investors look past Fed rate hike
  - [korea] The U.S. and Korea both raise interest rate forecasts... Will Korea's base interest rate be set at 3.75% next 
  - [japan] Food consumption tax reduction bill agreed with Prime Minister Asutaka after questioning Liberal Democratic Pa
  - [taiwan] NEDO project advances low-temperature 3D bonding for 12-inch semiconductor wafers
  - [korea] [Planning] The base interest rate is expected to rise again next year... Should we control housing prices in S
  - [japan] Itochu To Invest More Than 100 Billion Yen In Air Water, Nikkei Says
  - [taiwan] Machine Tool Association: Exports of complete machines and components increased monthly in November, market de
  - [taiwan] Table: Taiwan Semiconductor Mfg Nov Rev NT$561.91B Vs NT$343.61B
  - [japan] Bank of Japan likely to raise interest rates to around 1.5%; December meeting will be held for the first time 
  - [japan] Japan wholesale inflation accelerates, bolstering case for BOJ rate hikes
  - [japan] Auction Result of 5-Year JGBs on December 10, 2026 (For JGB Market Special Participants)
  - [japan] BOJ to raise its policy rate to 1.5% next week
  - [taiwan] TSMC’s November sales jump 64% as AI chip demand remains strong
  - [korea] Chip boom to drive Korea's 4% growth in 2027, but structural risks loom
  - [taiwan] TSMC’s November revenue jumps 63.5% y/y on AI demand
  - [korea] In the era of high interest rates, housing prices in Seoul are also falling ‘clearly’
  - [korea] South Korea's Chip Exports Likely to Boost Growth — Market Talk
  - [korea] Pressure to raise the Bank of Korea due to additional U.S. tightening... How much will the base interest rate 
  - [korea] US Fed's rate hike puts Korea in a tighter spot
  - [taiwan] TSMC's November revenue jumps 63.5% year-on-year with demand for AI
  - [taiwan] The U.S. Federal Reserve raises interest rates in a hawk-like manner. China Economic and Social Council: Taiwa
  - [korea] AMRO raises Korea's 2026 growth forecast to 3.9% on AI boom
  - [taiwan] Tsmc November Revenue T$561.91 Billion (Versus T$343.61 Billion In November 2025)
  - [japan] BOJ Risks Fueling Yen Weakness as Intervention Worries Grow
  - [china] Chinese Chip-Equipment Makers Rally on Proposed U.S. Export Restrictions
  - [korea] The interest rate gap between Korea and the United States widens again to 1%p... The Bank of Korea is deeply t
  - [korea] South Korea Plans to Raise K-Food Exports to $21 Billion by 2030
  - [china] China's Inflation Likely to Remain Subdued in Near Term — Market Talk
  - [taiwan] TSMC will keep core operations in Taiwan: Founder Morris Chang
  - [china] Goldman's Si Fu Says US-China Friction Speeds China's Chip Self-Sufficiency Push
  - [taiwan] Ignoring Trump's request to cut interest rates, the Fed will raise interest rates by 1 percentage point and ma
  - [korea] Estonia's economy minister hopes for deepened startup partnerships with S. Korea
  - [korea] [Planning] Korea-US interest rate gap widens again by 1% point... Bank of Korea’s dilemma of ‘raise early next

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
      "published_utc": "2026-12-10T07:22:44+00:00",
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

