atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-17T11:02:51.880008+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1005
  🇨🇳 China          895
  🇹🇼 Taiwan         305
  🇰🇷 Coreia do Sul  795

## O que já está no feed (não repita)

  - [korea] Biocytogen Officially Establishes Its Korean Subsidiary, Further Strengthening Its Strategic Presence in the A
  - [china] Biocytogen Pharmaceuticals (Beijing) Co., Ltd. Establishes Korean Subsidiary
  - [china] US would not sell China AI chips more advanced than Nvidia's H200, says Bessent
  - [china] The 10-Point: Howard Lutnick Shelved China Chip Curbs Even as Warnings Piled Up — WSJ Newsletter
  - [taiwan] Taiwan Raises Interest Rates for First Time Since 2024 — Update
  - [china] Bessent: U.S. won’t sell China AI chips more advanced than Nvidia’s H200
  - [taiwan] Taiwan hikes benchmark interest rate to curb inflation for first time in three years
  - [china] Analysis: China’s Weak Consumer Demand Looms Larger as Export Tailwinds Fade
  - [taiwan] TSMC To Invest $22.6 Bln In New Texas Semiconductor Fabrication Plant
  - [japan] Economists Estimate Japan Interest Rates to Rise Above 2% Next Yr
  - [china] China signals extension of US trade war truce
  - [korea] Samsung vai ampliar investimento em chips no Texas para US$133 bi e construir mais três fábricas
  - [japan] Global LNG market to tighten this winter, Japan gas industry head says
  - [japan] Bank of Japan to raise interest rates three times a year for the first time in 37 years? How to protect househ
  - [japan] Liberal Democratic Taxation Research Committee approves 52% redistribution rate; tax reform outline to be deci
  - [china] Nvidia’s H200 is most advanced chip US will sell to China but limit will rise, Bessent says
  - [japan] Citi sees USD/JPY falling to ¥145 by end of 2027
  - [korea] Citi cuts Samsung Electronics stock target on won strength, softer memory market outlook
  - [korea] SK Innovation to sell 50% stake in refining subsidiary to Vitol for $680 million
  - [taiwan] Taiwan Rate Hike Could Be One and Done — Market Talk
  - [china] China tech stocks rise slightly on chip expectations
  - [taiwan] Taiwan's Central Bank Raises Rates for First Time in Over Two Years
  - [taiwan] Taiwan hikes benchmark interest rate to help curb inflation
  - [taiwan] The central bank relaxes four major restrictions on the housing market without limiting the loan percentage fo
  - [taiwan] The central bank raises interest rates by half, ending the 10-year freeze on interest rates and loosening cont
  - [taiwan] The central bank raises interest rates by half and the discount rate reaches a new high in 18 years, and the h
  - [korea] GenLayer: Bithumb opens GEN/KRW spot trading - 17 Dec 2026
  - [taiwan] Taiwan central bank raises rates to 2.125% for first time since 2024
  - [korea] BOK union threatens general strike over proposed relocation to Sejong; incumbent, ex-BOK chiefs cry foul
  - [taiwan] Taiwan hikes benchmark interest rate, as expected
  - [taiwan] Yongqing Housing Survey: Some banks are planning to raise interest rates after the central bank meeting. House
  - [japan] [Tokyo Foreign Exchange] Dollar, low 162 yen level = small movement in the final stage as we wait for the Bank
  - [china] China tech shares inch higher on chip hopes; broader market flat
  - [japan] Bank of Japan likely to raise interest rates for the first time in three months Expert: ``Interest rate hikes 
  - [china] Bitcoin recovers $45,000 as tech stocks rise amid US-China chip optimism
  - [china] Bitcoin reclaims $45K as tech stocks rally on US-China chip optimism
  - [china] Swiss Watch Exports Propelled by US Growth Amid China Downturn
  - [japan] Bank of Japan monetary policy meeting begins; final decision on whether to raise interest rates for the third 
  - [taiwan] Hitachi And Toshiba Sign An Additional Contract For 12 High-Speed Trainsets For Taiwan At Approximately 124 Bi
  - [japan] [October retail prices] The cost of a single car wash in Tokyo's wards is 1,651 yen, the highest among the 47 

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
      "published_utc": "2026-12-17T11:02:52+00:00",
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

