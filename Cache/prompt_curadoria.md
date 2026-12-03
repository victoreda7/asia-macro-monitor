atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-03T06:22:43.520917+00:00
Total: 3000 manchetes

  🇯🇵 Japão          999
  🇨🇳 China          926
  🇹🇼 Taiwan         312
  🇰🇷 Coreia do Sul  763

## O que já está no feed (não repita)

  - [japan] Japan Services PMI eases to six-month low of 50.9 in November, above flash estimate
  - [china] China Central Bank Warns Against AI-Related Financial Risks
  - [japan] Auction Result of 10-Year JGBs on December 3, 2026 (For JGB Market Special Participants)
  - [japan] House of Councilors Liberal Democratic Party, National Relations Committee Chairman, consumption tax reduction
  - [china] NVDA: Nvidia Stock Drops After Top Lawyer Contradicts Jensen Huang’s Chips & China Story
  - [japan] Liberal Democratic Party proposes to request return of fund balance in principle to secure financial resources
  - [china] The central bank continues to "collect water", which is difficult to prevent funds from being loosened more th
  - [japan] Japan services PMI slips to six-month low in November By Investing.com
  - [korea] Kospi reclaims 5,500 as power equipment, chip stocks rally
  - [japan] Japan services PMI slips to six-month low in November
  - [korea] Jim Cramer Picks Micron Over SK Hynix — Analyst Sees NVDA And GOOG Driving 75% Of AI Memory Demand Next Year
  - [china] China Tightens Oversight of AI Short Drama Boom
  - [korea] Korea hosts US import fair to widen supply chains, deepen trade ties
  - [korea] Imported car sales jump 12.5 pct in Nov. on strong EV demand
  - [china] Jensen Huang Wants China Hooked on Nvidia Chips, but Tom Cotton Says It's 'Not a Credible Argument'
  - [japan] Dollar hits 20-mth high on rate hike bets; yen on intervention watch
  - [china] The central bank's reverse repurchase operation net withdrawn 255 billion yuan
  - [japan] Japan’s Yen Defense Faces Scrutiny as Intervention Bar Rises: JPY/USD
  - [japan] Japan mulls 300 bil. yen for rare earth development off remote island
  - [japan] BREAKING NEWS: Japan mulls 300 bil. yen for rare earth development off remote island
  - [japan] Japan, US finance chiefs to hold online meeting Thursday as yen slumps
  - [korea] South Korea's fiscal 2027 budget is the largest ever at 825 trillion won... Expenditures increase by 13.3% due
  - [japan] Yen Treads Water as Markets Eye Possible Katayama-Bessent Call — Market Talk
  - [japan] Auction Result of 10-Year JGBs on December 3, 2026
  - [taiwan] Riding AI boom, Taiwan targets 13 strategic industries to reinforce global tech, supply chain leadership over 
  - [korea] Hyundai Motor opens US$2 billion electric vehicle factory in South Korea
  - [japan] [Economic judgment] “Moderate recovery” for 41 consecutive months, Bank of Japan Nagasaki Branch (NBC Nagasaki
  - [japan] Stock prices rise Buy orders for a wide range of stocks against the backdrop of a weak yen
  - [japan] Katayama, Bessent may meet amid weakening yen | NHK WORLD-JAPAN News
  - [japan] Katayama, Bessent may meet amid weakening yen
  - [china] China's yuan firms after premier signals confidence on growth
  - [japan] Japan services PMI hits six-month low in November
  - [china] October shipments of foreign-branded phones in China rise 25% y/y, CAICT data shows
  - [china] China’s central bank to assess AI impact, keep policy supportive, governor says
  - [korea] South Korean won up, Philippine peso down among Asian currencies
  - [china] China RatingDog services PMI rises as official gauge slips into contraction
  - [korea] “300,000 won a month for lunch alone”… Service prices are a drag on price stability in South Korea (JoongAng I
  - [japan] Tepco To Establish A New Holding Company To Consolidate Its Subsidiaries In Areas Other Than Nuclear Power, Ni
  - [china] China’s services activity growth quickens, but employment falls, private PMI shows
  - [japan] US, JP Finance Ministers to Hold Online Meeting Today, Expected to Discuss Yen Depreciation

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
      "published_utc": "2026-12-03T06:22:43+00:00",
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

