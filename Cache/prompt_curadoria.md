atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-08T04:12:42.132772+00:00
Total: 3000 manchetes

  🇯🇵 Japão          944
  🇨🇳 China          930
  🇹🇼 Taiwan         307
  🇰🇷 Coreia do Sul  819

## O que já está no feed (não repita)

  - [korea] Asian currencies mixed as dollar firms; RBA holds, won rally reverses
  - [japan] Liberal Democratic Party Acting Secretary-General Hagiuda approaches opposition parties and independents on co
  - [china] China Nov coal imports fall 9% as buyers hold out for lower prices
  - [china] China's soybean imports in November fall to an eight-year low for the month
  - [china] China's yuan eases ahead of Fed decision, shrugs off record trade surplus
  - [china] China November iron ore imports post annual declines for a third month
  - [japan] Auction Result of 30-Year JGBs on December 8, 2026
  - [china] China’s exports jump by a third despite pushback from EU and US
  - [china] China's Fixed Asset Investment Likely Narrowed Slightly in November — Market Talk
  - [japan] Japan Economy Shrank More Than Initially Thought in Third Quarter — Update
  - [china] China November rare earth exports jump 17% from prior month
  - [china] China's November crude oil imports surge back to prewar levels
  - [japan] Stock prices fall, sell orders for semiconductors
  - [china] China trade surplus widens as imports beat forecasts, exports growth cools
  - [china] China nears record trade surplus as exports power through headwinds
  - [japan] Japan logs current account surplus of 1.90 trillion yen in Oct.
  - [china] China Export Growth Eases for Second Straight Month
  - [china] China Rebuilds Oil Stocks as Imports Jump Above Pre-War Levels
  - [china] CHINA JAN-NOV IMPORTS +24.6% Y/Y IN YUAN TERM: CUSTOMS
  - [china] China’s November exports grow 30.2% y/y, trade surplus hits $1.16 trillion
  - [japan] Japan's third-quarter GDP is revised downward to shrink by 0.2%, dragged down by weak exports | Sankei
  - [china] Iron ore slides as China stimulus hopes vanish, supply pressure persists
  - [china] China Trade Surplus Swells Closer to Record Despite Import Surge
  - [china] China Nov Exports +23.4% on Year in Yuan Terms
  - [china] China Nov Imports +34.3% on Year in Yuan Terms
  - [china] China Nov Trade Surplus CNY791B
  - [china] China Nov Trade Surplus $117.5B; Expected Surplus $122.6B
  - [china] China Nov Exports +30.2% on Year; Expected +31.0%
  - [china] China Nov Imports +41.8% on Year; Expected +40.9%
  - [japan] Stronger Yen Seen Favoring Japan's Domestic Earners — Market Talk
  - [japan] JGB Yields Fall on Chip Stocks Selloff, Weak Japan GDP Data — Market Talk
  - [japan] Japan’s revised data show deeper contraction on weaker exports
  - [china] CHINA PBOC CONDUCTS CNY185.5 BLN VIA O/N REVERSE REPO TUES
  - [china] On December 8, the central bank launched a 185.5 billion yuan overnight reverse repurchase operation.
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7062 TUES VS 6.7073
  - [japan] “Why the Bank of Japan communicated its interest rate hike policy to the government” Today’s Bonds by Ushi-san
  - [japan] Japan's Q3 real GDP shrinks 0.8 pct in downward revision
  - [china] Central Bank: On December 8, it launched a 185.5 billion yuan overnight reverse repurchase operation
  - [japan] October current balance surplus of 1,903.4 billion yen The amount of surplus decreased compared to the same mo
  - [japan] In Japan, it's "less than half the price" Americans were surprised by the price difference What drinks cost "o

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
      "published_utc": "2026-12-08T04:12:42+00:00",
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

