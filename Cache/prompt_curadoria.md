atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-07T07:12:43.648954+00:00
Total: 3000 manchetes

  🇯🇵 Japão          934
  🇨🇳 China          927
  🇹🇼 Taiwan         312
  🇰🇷 Coreia do Sul  827

## O que já está no feed (não repita)

  - [china] China’s Politburo vows more proactive fiscal, monetary policies for 2027
  - [china] Table: King Yuan Electronics Nov Rev NT$4.47B Vs NT$3.29B
  - [china] China’s exports seen extending solid momentum in November: Reuters poll
  - [china] Asian stocks mostly lower as AI jitters linger; eyes on China trade and inflation data
  - [korea] Samsung Electronics Nothing Decided On Acquisition Of U.S. Data Centre Cooling System
  - [japan] Japan, US will coordinate closely on recent yen falls, PM Takaichi says
  - [china] China to Strengthen Stock Market Stabilization Mechanism, Politburo Says
  - [china] China Signals Continued Monetary Easing and Fiscal Support for 2027
  - [china] China Vows to Arrest Investment Decline, Boost Consumption in 2027
  - [china] China to Prioritize Domestic Demand and Employment in 2027, Politburo Says
  - [china] China Pledges More Proactive Fiscal Policy, Moderately Loose Monetary Stance for 2027
  - [china] China to Maintain Policy Support and Boost Domestic Demand in 2027, Politburo Says
  - [korea] A freeze was announced, but interest rates were raised... Kim Jin-il, member of the Bank of Korea's Monetary P
  - [korea] Korea’s trade minister plans US visit to defend 15% tariff deal
  - [korea] DSRV’s Blockchain Technology Exports Top $1 Million; Wins ‘Export Tower’ Award
  - [japan] Japan, US will coordinate closely on currency moves, PM Takaichi says
  - [china] China Affirms Monetary, Fiscal Policy Stances at Key Meeting
  - [korea] [Economy Focus] Bank of Korea Monetary Policy Committee member: “As uncertainty grows, the dot plot” for forec
  - [korea] “An era of uncertainty that is difficult to predict… strong growth rate forecast, differing opinions even with
  - [korea] Korea’s chip boom lifts growth outlook, but households feel little lift: KERI
  - [korea] Kim Jin-il, member of the Monetary Policy Committee: “The interest rate outlook is a double-edged sword”… Emph
  - [taiwan] Taiwan stocks slide as Nvidia reviews shipments, AI outlook weakens
  - [korea] Bitek System Wins $3 Million Export Tower at South Korea's Trade Day
  - [japan] Finance Minister Katayama: Support money “Up to 280,000 yen per year will be considered for eligible household
  - [japan] Deputy Governor Uchida attends Gunma Prefecture Financial and Economic Meeting on January 12th = Bank of Japan
  - [japan] Japan’s Kansai Spot Electricity Prices Fall 43% as Warm Weather Persists
  - [taiwan] Taiwan Stocks Drag Asia Down as AI Trade Unravels; weight reaches historic low
  - [korea] Samsung, SK hynix to pay more for memory substrates as AI demand grows
  - [korea] “There will be no year for interest rate cuts?”···Next year’s calculations have become more complicated for bo
  - [japan] Search results for "Bank of Japan raises additional interest rates on mortgages"
  - [korea] 2027 Sports Fund Project Budget Hits Record 1.7899 Trillion Won
  - [japan] Consumption Activity Index
  - [china] Weekly Recap: Board changes and CNY 2 billion notes trading
  - [taiwan] Jen-Hsun Huang’s key turning point? U.S. Attorney General: No evidence of criminal involvement | Chip smugglin
  - [taiwan] Aveva targets semiconductor chemicals and decarbonization with simulation software
  - [china] Shandong Hi Speed's Unit To Win Bid For Expressway Section For 3.25 Bln Yuan
  - [korea] South Korea's FY2027 budget hits record high of 825 trillion won (approximately 101 trillion yen) due to semic
  - [korea] South Korea's FY2027 budget reaches record high of 825 trillion won (approx. 101 trillion yen) due to semicond
  - [japan] How to read the report that the Bank of Japan “communicated” an interest rate hike to the government ~ Are we 
  - [korea] Korea Economic Research Institute, “The Bank of Korea is likely to raise interest rates one or two more times…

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
      "published_utc": "2026-12-07T07:12:43+00:00",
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

