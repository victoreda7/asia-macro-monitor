atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-08T07:52:41.721120+00:00
Total: 3000 manchetes

  🇯🇵 Japão          941
  🇨🇳 China          931
  🇹🇼 Taiwan         307
  🇰🇷 Coreia do Sul  821

## O que já está no feed (não repita)

  - [korea] Sk Hynix No Plan To Sell Stake In Chongqing Unit In China
  - [china] China approves first US gallium shipment since 2023, sources say
  - [korea] SKHY And Samsung Look Cheap To This Analyst — SK Hynix Reportedly Eyes AI Memory That Could Do Some Of A GPU’s
  - [korea] Samsung, LG challenge Hyundai Motor for control of Korea's humanoid robot supply chain
  - [taiwan] Taiwan manufacturing output value forecast to grow 13% in 2027: ITRI
  - [china] Iron ore slides as China stimulus hopes vanish, supply pressure persists
  - [korea] S.Korea to launch autonomous semi-truck route, eyeing $15 bn US export logistics market
  - [china] China's crude oil imports roar in November, but may whimper by January: Russell
  - [china] China’s trade surplus hits record $1.16 trillion as AI demand powers exports
  - [china] China Copper Imports Jumped in November as Arbitrage Window Open
  - [china] China's Export Strength Likely to Persist Into 2027 — Market Talk
  - [japan] Business Brain Showa-Ota Inc. - To Buy Back Up To 11.11% Of Own Shares Worth 7.4 Billion Yen
  - [japan] Japan may intervene alone if yen sinks well beyond 160, ex-BOJ’s Shirai says
  - [korea] LG Energy Solution restarts most plants as cyber threat rattles manufacturers
  - [china] Nvidia unlikely to ship RTX Pro 5500 to China as chip smuggling shifts to Europe - report
  - [china] Iron ore drops to late-November low as China stimulus hopes fade
  - [japan] Auction Result of 30-Year JGBs on December 8, 2026 (For JGB Market Special Participants)
  - [japan] Japan’s Revised Data Show Deeper Contraction on Weaker Exports
  - [korea] Korean won strengthens against dollar, yen on rising chip exports
  - [china] China’s YMTC projected to overtake SK hynix in NAND wafer input by late 2027
  - [korea] Global advanced TV shipments rise 31 pct in Q3; Samsung retains top spot
  - [china] China Exports & Imports Log Strong Growth
  - [korea] Korea’s auto output, exports set to fall in 2027
  - [china] Hong Kong Adds Liquidity Tool to Aid Yuan’s Offshore Appeal
  - [china] Nvidia lawyer links earliest China chip diversion concern to Supermicro, disputes Jensen Huang on Megaspeed bl
  - [china] Nvidia's top lawyer says earliest China chip diversion concern he recalls likely involved Supermicro
  - [china] China Trade Surplus Swells Closer to Record Despite Import Surge
  - [japan] Japan's Q3 GDP contraction widens on weak exports, inventories
  - [china] EU clothes industry faces ‘silent crisis’ as Chinese imports flood the market
  - [china] Chinese smugglers reroute AI chips through Europe
  - [japan] Japan's Jul.-Sep. GDP growth revised down to minus 0.8%
  - [china] China’s trade surplus hits $1.16T as November exports rise 30.2%
  - [china] China stocks climb on Politburo stability pledge, record trade surplus
  - [japan] High price bankruptcies exceed 1,000 in a year for the first time
  - [taiwan] Commentary: AI data center demand squeezes automotive chips, but TSMC remains industry's hidden anchor
  - [taiwan] Taiwan's November Exports Likely Rose 56% on Year, WSJ Poll Shows — Market Talk
  - [japan] Japan’s GDP misses estimates as falling exports deepen economic weakness
  - [china] China's Consumer Inflation Likely Eased in November — Market Talk
  - [japan] BOJ Rate Hike Next Week Virtually Certain Despite GDP Downgrade — Market Talk
  - [china] China's exports are strong, trade surplus hits record 1.16 trillion US dollars from January to November | Cros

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
      "published_utc": "2026-12-08T07:52:41+00:00",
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

