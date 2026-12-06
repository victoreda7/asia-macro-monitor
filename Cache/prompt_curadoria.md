atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-06T21:22:41.726286+00:00
Total: 3000 manchetes

  🇯🇵 Japão          958
  🇨🇳 China          918
  🇹🇼 Taiwan         317
  🇰🇷 Coreia do Sul  807

## O que já está no feed (não repita)

  - [japan] If the AI ​​bubble bursts, it will be the biggest collapse in history... The scale will exceed the railway and
  - [china] China's economy in 2027 as envisioned in Shanghai: Are robots and AI supporting export-based growth and produc
  - [japan] Draft beer costs 300 yen, yakitori costs 110 yen...Why the Bangladeshi-born owner of the "Cheap Izakaya" in Ju
  - [japan] Fukuoka FG President Goto reveals the odds of success in the rapid expansion of "Vary" and a reversal of the d
  - [china] EU imposes emergency import restrictions on hybrid cars...Up to 190,000 units made in China, Japan also subjec
  - [china] China's trend inflation turns negative, IMF research shows
  - [japan] Japan Data Preview: Forecasters See Another Hot Producer Price Inflation Report despite Lower Oil
  - [japan] Japan to let drone developers use defense training sites for testing
  - [japan] BOJ has told Japan government it plans to raise rate to 1.5% next week, Kyodo reports By Reuters
  - [korea] SK Hynix scraps $45 bn US NAND plant plan amid Washington’s export curbs: Reuters
  - [taiwan] Ministry of Economic Affairs: Study on expanding supporting measures for export control of high-end chips and 
  - [korea] SK Hynix scraps $45 bn US NAND plant amid Washington’s export curbs: Reuters
  - [korea] K-beauty M&A stays hot even years into export boom
  - [china] Lithium Price Analysis as GFEX Futures Rally Towards a Critical 93,620 Yuan Test
  - [china] China Regulator Presses Shareholders at 37 Listed Firms to Return 19.6 Billion Yuan
  - [china] China Regulator Pushes Return of 19.6 Billion Yuan in Firm Funds
  - [taiwan] TSMC expansion won't ease U.S. reliance on Taiwan during Trump term: Scholar
  - [japan] BOJ has told Japan government it plans to raise rate to 1.5% next week, Kyodo reports
  - [japan] Bank of Japan informs government of plans to raise rates to 1.5% - Kyodo
  - [japan] FOCUS: BOJ's expected Dec. rate hike increasingly aimed at defending yen
  - [korea] South Korea's K-Beauty Firms Win $700 Million and $7 Million Export Tower Awards
  - [korea] South Korea's Science-Focused AI Faces Early Crisis on Meager Budget
  - [japan] The plight of izakaya owners due to high prices and bankruptcy
  - [japan] Samyang Foods’ Buldak Curry in Japan, Mac and Cheese in the U.S. ... Country-Tailored Export Strategy Pays Off
  - [japan] Bank of Japan to raise interest rates to around 1.5% this month
  - [china] China’s data centres are turning into money spinners as AI is exported overseas
  - [japan] [Original] Bank of Japan to raise interest rate to 1.5% this month, curbing prices three times a year for the 
  - [japan] Bank of Japan Plans Third Rate Hike of Year, Raising Policy Rate to 1.5%
  - [korea] Bank of Korea raises three times... Borrower's interest is estimated to increase by 490,000 won per year
  - [korea] Bank of Korea raises base interest rate 3 times… Borrower's interest increases by 490,000 won per year
  - [japan] BOJ has told Japan government it plans to raise rate to 1.5% this month, Kyodo reports
  - [japan] Bank of Japan communicates interest rate hike policy to government this month (Kyodo News)
  - [korea] Georgia's blue turn puts Korean manufacturers on watch
  - [korea] SK hynix upgrades Japan operations to advance custom AI memory
  - [korea] Trump’s 300% tariff threat piles pressure on Samsung, SK hynix
  - [korea] Korea International Trade Association Forecasts Exports to Reach $1.4 Trillion in 2027
  - [taiwan] Huida strengthens export review, Compal ASUS denies suspension of shipments | Securities
  - [japan] Hegseth urges Japan to boost defense spending ahead of security review
  - [korea] Deposit interest rates 'float' due to base interest rate increase... Forecast of competition to attract bankin
  - [korea] South Korea's exports forecast to hit $1.4 trillion in 2027 on AI boom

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
      "published_utc": "2026-12-06T21:22:41+00:00",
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

