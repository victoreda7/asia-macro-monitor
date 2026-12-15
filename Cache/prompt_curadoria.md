atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-15T22:52:43.769218+00:00
Total: 3000 manchetes

  🇯🇵 Japão          963
  🇨🇳 China          947
  🇹🇼 Taiwan         294
  🇰🇷 Coreia do Sul  796

## O que já está no feed (não repita)

  - [china] [Updated from time to time] G20 concludes, followed by US-China summit meeting
  - [japan] Concerns about high prices and cooling consumption; AI special demand change? Growing uncertainty: Bank of Jap
  - [japan] Japan's young, wealthy shoppers splurge as middle class tightens belts
  - [china] US trade chief eyes short-term China truce extension ahead of Trump-Xi dinner
  - [china] Brazil's Suzano open to more debt issuance in China, seeks longer-term financing
  - [korea] BOK Financial Corporation Announces Fourth Quarter and Full-Year 2026 Earnings Conference Call
  - [korea] “60 Billion Won Lent, Yet the Principal May Not Be Recovered”... No Exit in Sight for Regional Real Estate
  - [japan] Will the "bad price rise" caused by the supply shock be resolved after the spring of 2027 after the last-minut
  - [japan] Unprecedented political intervention in Suruga Bank's fraudulent loan issue, behind-the-scenes details behind 
  - [japan] FX options: Key expiry levels for EUR, JPY, AUD and more
  - [china] Volvo explores new manufacturing arrangements with Geely in Belgium, China
  - [japan] G20 Leaders Declaration Adjusts “avoidance of export restrictions on important minerals, etc.” based on Japan’
  - [china] US trade chief eyes short term China truce extension ahead of Trump-Xi meeting
  - [japan] Japan regional banks' bond issuance soars sevenfold in funding race
  - [china] Nvidia Halts AI Chip Shipments To China Despite U.S. Export Compliance
  - [china] China’s First-Tier Home Prices Return to Annual Growth, but Recovery Remains Fragile
  - [japan] Fed tightening dims outlook for another US-Japan yen intervention
  - [japan] Japan bond yields fall as foreign investors reassess fiscal risks
  - [china] Republican lawmaker urges Trump administration to extend crackdown on Chinese access to US chips
  - [china] Trump-Xi bonhomie conceals deep US-China tensions
  - [china] PRES TRUMP Q&A/G20: AT DINNER WITH CHINA'S XI, TO DISCUSS SEVERAL IMPORTANT ISSUES, LIKE TRADE; G20 PLENARY SE
  - [china] Xin Yuan Enterprises Says Ocean Vivo Buys 21.94% Stake In Co
  - [china] EH: Revenue contracted sharply amid regulatory delays; a CNY 1.17 billion injection backs commercialization an
  - [china] China Removes German Supplier to ASML From Export Control List
  - [korea] Memecoin: Bithumb opens MEME spot trading against Korean won - 15 Dec 2026
  - [japan] Retail price of eggs hits record high as year-end demand overlaps with supply shortage
  - [japan] BOJ Looks Unlikely to Intervene to Support Yen — Market Talk
  - [china] Exclusive-Nvidia halts China shipments of several AI chips that meet US export rules, sources say
  - [china] US Trade Chief Greer Says China Trade Truce Headed for Extension
  - [korea] Bank of Korea returns to physical gold purchases after 13-year hiatus
  - [korea] Marwynn unit signs scrap metal trade deal with South Korea’s HYNOS
  - [china] China Meheco Group And Subsidiary To Sell Stakes In 3 Units To C.Q. Pharmaceutical
  - [japan] Special tax measures for small and medium-sized enterprises continue with stricter requirements, LDP Tax Commi
  - [china] China’s Record Dollar Receipts Signal Source of Yuan Support
  - [china] Nvidia Reportedly Reverses China Playbook, Suspends Shipments Of Multiple AI Chips Amid Bipartisan Scrutiny
  - [china] Huaqin's Singapore Unit To Invest 543.7 Million Yuan For 35% Stake In DBG Technology Unit
  - [korea] AP Systems to acquire Samsung chip supplier Wooik with S.Korean buyout firm for $97 mn
  - [japan] Hokuriku Shinkansen extension, the government will adjust by including construction start adjustment costs in 
  - [korea] GI Innovation Unveils GI-730, a PD-L1/VEGF/EGFR Trispecific Fusion Antibody Targeting a USD 35.7 Billion (KRW 
  - [taiwan] Cathay Financial raises Taiwan's 2026 GDP growth forecast to 13.1%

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
      "published_utc": "2026-12-15T22:52:44+00:00",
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

