atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-09T09:22:44.884045+00:00
Total: 3000 manchetes

  🇯🇵 Japão          915
  🇨🇳 China          922
  🇹🇼 Taiwan         311
  🇰🇷 Coreia do Sul  852

## O que já está no feed (não repita)

  - [korea] Citi predicts the Bank of Korea's base interest rate to be 3.50% next year... “Maintain until the end of the y
  - [taiwan] Taiwan November exports surge again but miss market forecast
  - [japan] Yen price declines due to expectations that interest rate hikes will accelerate in the US
  - [china] Gotion High Tech Says Unit Plans To Raise Up To 6.3 Billion Yuan Via Capital Increase, Introduction Of Strateg
  - [china] China Inflation Edges Down; Factory Gate Inflation Eases On Commodity Prices
  - [china] China producer price index registers drop after four months
  - [japan] Finance Minister Katayama: “Maximum amount to be paid to approximately 14 million people” when pre-introductio
  - [china] China, Hong Kong stocks fall as policy cheer fades, inflation data drops
  - [japan] BOJ seen raising rates to 2% by September, ex-central bank executive says
  - [china] EXCLUSIVE: China secretly tries US seismologist ahead of Trump-Xi meeting, US officials and wife say
  - [china] China’s Producer Inflation Cools for First Time in Four Months
  - [china] US House set to consider defense bill with new China chip restrictions
  - [taiwan] Taiwan's Export Growth Slows But AI Demand Still Seems Intact
  - [korea] Samsung Electronics to Buy Modexus Solutions — Update
  - [korea] Korea's two state-run banks IBK, KDB plan merger of life insurance subsidiaries
  - [japan] Japan's Security Debate: Defense Budget, Non-Nuclear Policy in Focus - Today's Close-Up | NHK WORLD-JAPAN
  - [china] Yuan seen extending gains into 2027, though appreciation pace to slow, analysts say
  - [china] U.S. Chip-Equipment Curbs on China Likely Broader Than Expected — Market Talk
  - [japan] Stock prices fall, sell orders mainly related to semiconductors
  - [korea] South Korea shares decline ahead of FOMC; won weakens
  - [japan] EQT consortium raises offer for Kakaku.com to JPY 3,750 per share
  - [japan] Kakaku.com, Inc. Offer Raised to JPY 3,750 Per Share
  - [korea] REG - Samsung Electronics Samsung Elec - SMSD - Decision on Acquisition of Shares of Another Corp.
  - [japan] Japan Machine Tool Orders Rise 46.2% In November
  - [japan] BOJ’s Ueda vows to keep raising rates to hit 2% inflation target
  - [japan] Bank of Japan Governor Kazuo Ueda Says Rate Hikes Will Continue to Achieve 2% Inflation Target
  - [japan] Analysis-Yen’s quiet unraveling set to test Tokyo’s nerve
  - [japan] Kamgras To Raise Tender Offer Price For Kakaku.Com To 3,750 Yen Per Share From 3,701 Yen, Filing Shows
  - [china] Asia markets retreat ahead of Fed rate decision; China inflation eases to 0.6%
  - [korea] Strong exports and investment drove South Korea's third-quarter economy to grow by 1.1% better than expected |
  - [japan] Asian currencies mixed as kiwi extends gains after RBNZ hike; yen weakens
  - [korea] NH Nonghyup Bank increases term deposit interest rate by 0.1%p... Deposit interest rate hike competition heats
  - [korea] S. Korea's Q3 real GDP growth revised up to 1.1 pct quarter-on-quarter
  - [japan] JGB yields fall on safe-haven bets, markets price in possible increase in defence spending
  - [taiwan] Can you understand English but can’t speak it? Atlas looks at IELTS and TOEFL preparation strategies from the 
  - [china] The mechanism behind China's acquisition of Nvidia's semiconductors SoftBank Group also makes huge investments
  - [korea] Samsung looks beyond chips with record $14.5b Modexus deal
  - [korea] Korea's Q3 growth beats expectations, nominal GDP sees highest year-on-year jump since 1979
  - [china] China's consumer price index rose 0.6% in November, falling 1% for the fifth consecutive month (Yomiuri Shimbu
  - [china] Chinese experts installed machinery at Iranian factory run by aerospace firm subject to US sanctions, sources 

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
      "published_utc": "2026-12-09T09:22:45+00:00",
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

