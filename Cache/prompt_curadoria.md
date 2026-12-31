atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-31T05:52:47.676209+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1059
  🇨🇳 China          978
  🇹🇼 Taiwan         295
  🇰🇷 Coreia do Sul  668

## O que já está no feed (não repita)

  - [china] China's NBS manufacturing PMI edges up to 49.5 in December; composite hits 3-month high
  - [china] Chinese copper stocks surge as U.S. tariff decision lifts metal prices
  - [korea] Union workers at BOK, other institutions hold rally to protest gov't relocation plan
  - [japan] Asian currencies mixed as dollar eyes best year since 2015; yen nears intervention
  - [korea] South Korea suppresses oil prices, this year's price increase rate is 2.7%...The problem is the rising trend o
  - [japan] Toshikoshi Soba - The story behind soaring prices
  - [korea] “The BOK Leaves, but State-Run Banks Stay?”; Unions at Six Institutions Targeted for Relocation Unite
  - [china] China’s yuan poised for best year since 2020 as exports, FX inflows fuel gains
  - [china] SPCX, ANT Stocks In Spotlight: Futurum CEO Says ‘Anthropic Needs SpaceX Right Now’ — ‘This Is Like China, US, 
  - [korea] Inflation rises to three-year high of 2.7%
  - [china] China extends tariff suspensions on Canadian farm, seafood goods through 2028
  - [taiwan] AI craze subsides and the shadow of interest rate hikes looms, global stock markets are turbulent to welcome 2
  - [china] Analysis-China’s consumer subsidy boom fades, leaving demand problem unsolved
  - [china] The unexpired balance of MLF of the People's Bank of China remains at 7 trillion yuan, and the next maturity w
  - [japan] [Interest rates in 2026] The Bank of Japan has raised interest rates three times, bringing long-term interest 
  - [china] China's Retail Sales Could Rebound Moderately in 2027 — Market Talk
  - [korea] Chamath Palihapitiya Crowns Micron, Samsung And SK Hynix 2026’s Big Winners — Says MU CEO Made Investors Nearl
  - [korea] Tax revenue down W1.2t in Nov. on lower VAT collection
  - [korea] SK hynix to move key units into SK Group's Seoul office in 2028
  - [china] Data shows that China depends on foreign equipment to manufacture chips in the face of imminent US restriction
  - [china] China’s factory sector extends contraction in December, PMI shows
  - [china] The central bank launched a 993.5 billion yuan overnight reverse repurchase operation, with a net investment o
  - [taiwan] To stabilize the price of eel fry and take into account the needs of the breeding industry, the eel fry export
  - [china] On December 31, the central bank launched a 993.5 billion yuan overnight reverse repurchase operation.
  - [china] CHINA PBOC CONDUCTS CNY993.5 BLN VIA O/N REVERSE REPO THURS
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.6988 THURS VS 6.6998
  - [china] Huo Lihui, chief statistician of the Service Industry Survey Center of the National Bureau of Statistics, inte
  - [china] Operation status of China Purchasing Managers Index in December 2026
  - [china] Central Bank: Launched 993.5 billion yuan overnight reverse repurchase operation on December 31_Stock Market D
  - [china] The central bank launched a 993.5 billion yuan overnight reverse repurchase operation today
  - [china] The central bank launches 993.5 billion yuan overnight reverse repurchase operation
  - [korea] The Bank of Korea said, “Prices also rose by around 3% in January”… Increasing possibility of interest rate hi
  - [korea] BOK expects consumer prices to rise around 3 pct in Jan.
  - [taiwan] Key facts: TSMC revenue rose 63.5%; ARK added shares; plans Texas plant
  - [korea] South Korea inflation surges more than estimated, makes case for further monetary tightening
  - [korea] S. Korea CPI inflation quickens in Dec, keeping pressure on central bank
  - [korea] S. Korea's consumer prices up 2.7 pct in 2026, sharpest rise in 3 years
  - [korea] Key facts: Samsung Apple accepts about 30% DRAM hike; brokers cut targets; DDR5 average drops
  - [korea] Key facts: SK hynix plans ASML equipment buy; reports Q3 results; backs AI-chip fund
  - [korea] Korea's annual consumer price rises 2.7% in 2026 = Oil prices soar due to Middle East conflict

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
      "published_utc": "2026-12-31T05:52:48+00:00",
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

