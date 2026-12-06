atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-06T05:22:40.757174+00:00
Total: 3000 manchetes

  🇯🇵 Japão          969
  🇨🇳 China          920
  🇹🇼 Taiwan         317
  🇰🇷 Coreia do Sul  794

## O que já está no feed (não repita)

  - [korea] Trump’s 300% tariff threat piles pressure on Samsung, SK hynix
  - [taiwan] Huida strengthens export review, Compal ASUS denies suspension of shipments | Securities
  - [japan] Hegseth urges Japan to boost defense spending ahead of security review
  - [korea] South Korea's exports forecast to hit $1.4 trillion in 2027 on AI boom
  - [japan] NHK Sunday debate exchanges opinions between ruling and opposition parties over consumption tax reduction bill
  - [japan] U.S. inflation hit a three-year high in October and the market expects the Fed to restart interest rate hikes 
  - [china] Central Bank of China: Further expansion of domestic demand will vigorously boost consumption | Cross-Strait
  - [korea] Won-Yen Rate Hits 19-Year Low as 700-Won Range Looms Despite U.S.-Japan Coordination
  - [korea] Vietnam takes over 14% of South Korea’s chip exports
  - [japan] Marvell Technology, a semiconductor company for data centers, raises its sales forecast for next fiscal year a
  - [korea] 2 of 5 major banks exceed annual household loan growth targets
  - [korea] Despite the Bank of Korea’s forecast of growth in the 4% range, global IB perspectives differ... Semiconductor
  - [japan] Local governments struggling with real estate advertisements that violate ordinances
  - [japan] Japan Week Ahead: BOJ Board Members Seeking Further Rate Hike as Wage Growth Stays on Uptrend, Giving Some Rel
  - [japan] Japan Data Preview: Forecasters See Another Weak Household Spending Report as Inflation Dampens Consumer Deman
  - [japan] Japan Data Preview: Forecasters See Slight Downward Revision in Q3 GDP Report
  - [taiwan] TSMC reiterates US$265 billion investment in US
  - [korea] OECD: "South Korea's economy will overheat if its fiscal expansion continues next year...further tightening is
  - [korea] OECD: “South Korea's economy will overheat if it expands further next year...Additional tightening is inevitab
  - [japan] Comments on the impact on prices if the Bank of Japan does not raise interest rates and concerns that upward p
  - [japan] NVIDIA Semiconductor “Remote access regulations” in focus
  - [taiwan] Nvidia Flags Taiwan Chip Shipments in US Compliance Review
  - [china] State Council to oversee probe into east China's deadly tunnel fire
  - [taiwan] Taiwan plans autonomous bus trial between Taoyuan airport, Tamsui
  - [china] China central bank official says China will further expand domestic demand
  - [japan] Meiji Restoration Co-Representative Fujita “Both consumption tax reduction and quota reduction should be passe
  - [japan] Consumption tax cut, fear of accelerating inflation, former Bank of Japan governor raises interest rates (Kyod
  - [taiwan] Nvidia reviews Taiwan chip shipments amid U.S. export compliance concerns
  - [china] Boosting defense budget a responsibility, not provocation against China: Lai
  - [taiwan] Central bank intervention sends Taiwan's forex reserves down for 3rd straight month
  - [taiwan] Trump Admin Reportedly Insists TSMC’s Arizona Investment Is Now At $365B Despite Denial From Chipmaker
  - [japan] Consumption tax cut and accelerating inflation are also factors for interest rate hikes, former Bank of Japan 
  - [japan] Now is the time to learn about the "history of the strong yen," a clear record by the negotiating parties of t
  - [taiwan] TSMC says it has not increased investment in Arizona factory
  - [taiwan] The financial industry sees a high chance of the central bank raising interest rates in December. Experts poin
  - [china] 'It's Literally War': Senator Kevin Cramer Says Jensen Huang Is 'Too Cozy' With China, Questions Nvidia CEO's 
  - [china] Jensen Huang Reveals Nvidia’s New Chip-Tracking Technology Is Monitoring 100K GPUs Amid China Smuggling Concer
  - [taiwan] Trump Claims TSMC Pledged $365 Billion in US, But Chipmaker Insists Investment Remains $265 Billion After Grou
  - [japan] Declining birthrate and rising prices: Parents' associations of private schools across the country learn about
  - [taiwan] Trump praises TSMC's C.C. Wei at Arizona groundbreaking, blames past US leaders, not Taiwan, for chip decline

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
      "published_utc": "2026-12-06T05:22:41+00:00",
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

