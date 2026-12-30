atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-30T12:12:51.220609+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1072
  🇨🇳 China          977
  🇹🇼 Taiwan         290
  🇰🇷 Coreia do Sul  661

## O que já está no feed (não repita)

  - [korea] SK Hynix stock rises as $6.94B ASML DUV equipment deal boosts AI capacity
  - [china] China's State Council appoints, removes officials
  - [korea] Samsung SDI to Acquire Stellantis's Stake in U.S. Battery-Manufacturing Joint Venture for $811.9M
  - [korea] SK Hynix's ASML Deal Isn't Micron's Only Problem — Barrons.com
  - [korea] SK Hynix to buy DUV scanners from ASML for €6.53 billion
  - [taiwan] Mainland Affairs Council: The proportion of ECFA early-harvest goods in Taiwan’s exports to the mainland dropp
  - [korea] SK Hynix to buy $6.9 billion worth of DUV chipmaking tools from ASML
  - [japan] Dollar climbs, hovers near 22-month high ahead of Fed minutes; yen firms
  - [china] China Ecological Land Management Enters Framework Deal For Possible Shanghai Suyuan Information Technology Acq
  - [japan] JPY/USD: Yen’s Sudden Spike Puts Traders on Alert for Intervention
  - [japan] Foreign Exchange Intervention Operations (November 27, 2026 – December 28, 2026)
  - [korea] SK Hynix to spend $7B on ASML equipment to boost AI chip output
  - [korea] SK Hynix to Buy About $7 Billion of Equipment From ASML
  - [china] Chinese exporters face choice as India tariffs phone cases: relocate or risk losing out?
  - [japan] 10-year fixed home loan interest rate cut by 3 banks
  - [china] Hong Kong’s New Yuan Facility Sees Muted Demand in Second Tender
  - [taiwan] TSMC to lead high-end compute chip packaging in 2027; ASE and Amkor expand capacity
  - [china] China's diesel exports to surge in January, gasoline to dip, sources say
  - [china] Chinese chip firms CVA Innovation, XTX Technology more than double in Hong Kong debuts
  - [korea] Apple to pay Samsung about 30% more for mobile DRAM as supply tightens - report
  - [japan] Fukusei trading value increases for 4th consecutive year due to Dainakukai and Bank of Japan's monetary policy
  - [japan] Fukusei trading value increases for 4 consecutive years due to Dainakukai, Bank of Japan's monetary policy (Ky
  - [korea] SK Hynix to buy $6.9 billion of ASML DUV scanners through 2028
  - [korea] South Korea's SK Hynix to buy DUV scanners from ASML for $6.9 billion
  - [taiwan] Taiwan taps 137 supply chain firms to help 70 startups land global orders at CES 2027
  - [china] China's New Auto Subsidies Likely to Favor Mass-Market EV Makers — Market Talk
  - [korea] South Korea's SK Hynix to acquire DUV scanners from ASML for $6.9 billion
  - [japan] Asian FX: Yen nears intervention levels as dollar heads for decade-best year
  - [china] Key facts: USA Rare Earth reports first magnet revenue; Chinese export curbs limit output
  - [korea] Stellantis: Samsung SDI to Become Sole Owner of Battery Manufacturing JV
  - [japan] Yen Rises Amid Rising Fx Intervention Risks
  - [china] China Says US Chip Curbs Could Hurt Taiwan’s Chip Supply Chain — TSM, NVDA Gain Overnight In Relief Pump
  - [korea] Hanmi Semiconductor To Divest 40 Billion Won Worth Of Own Shares
  - [korea] Seoul shares sink over 1% on chip curbs, Cuba strikes on last trading day of year
  - [china] Year in Review: China’s Clean-Energy Giants Go Beyond Exports
  - [japan] Japan's Nikkei completes 20% annual surge as yen, JGBs tumble
  - [china] USAR, MP, CRML, UUUU Head For 2026 Losses — Thailand Seeks Myanmar Mine Suspensions As China Weighs Export Cur
  - [japan] Dollar near 22-month high before Fed minutes; yen firms in thin trade By Reuters
  - [korea] Limited Spillovers From Chip Boom May Keep Bank of Korea on Hold — Market Talk
  - [taiwan] Through the Lens: How a longtime KMT stronghold fell in Taiwan's TSMC heartland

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
      "published_utc": "2026-12-30T12:12:51+00:00",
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

