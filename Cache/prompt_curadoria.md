atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-01T05:02:45.265012+00:00
Total: 3000 manchetes

  🇯🇵 Japão          994
  🇨🇳 China          944
  🇹🇼 Taiwan         331
  🇰🇷 Coreia do Sul  731

## O que já está no feed (não repita)

  - [china] China's Weak PMI Shows Domestic Demand Still Weak — Market Talk
  - [korea] Korea's exports top $1tr for 1st time as November shipments hit record
  - [china] China's yuan steady at 4-week high on strong fixing, expectations of continued strength
  - [korea] South Korea's exports reached a new high in November, with semiconductor proportion exceeding 50% for the firs
  - [korea] Why is Samsung Electronics stock climbing today?
  - [japan] Sources of Changes in Current Account Balances and Market Operations (Nov.)
  - [korea] AI boom boosts South Korea’s annual exports to $1tn for first time
  - [china] Chinese robotics stocks slide as Beijing imposes export controls
  - [china] China Curbs Some Humanoid Robot Exports Over Security Concerns
  - [china] China to Face Chip Equipment Shortage If U.S. Passes MATCH Act — Market Talk
  - [china] China's crude imports to rebound in 2027, but remain below peak - CNOOC think tank
  - [korea] Institutions' foreign securities holdings rise to all-time high in Q3: BOK
  - [korea] N. Korea faces rising inflation, weakening currency amid tighter state control: BOK report
  - [korea] North Korea currency weakening sharply as China trade recovers, Bank of Korea says
  - [china] China manufacturing gauge indicates slowest activity in three months
  - [china] The central bank launched a 1.397 billion yuan overnight reverse repurchase operation
  - [china] China's Memory, Advanced Logic Chip Capacity Expected to Quadruple by 2030 — Market Talk
  - [china] China Manufacturing Gauge Shows Slowest Activity in Three Months
  - [taiwan] Philippine peso, ringgit fall, Taiwan dollar rises among Asian currencies
  - [china] China Exporters' Activity Growth Hits Three-Month Low
  - [china] China Private Manufacturing Gauge Shows Slowing Expansion in November
  - [japan] Unemployment rate remained flat at 2.4% in October Ministry of Internal Affairs and Communications
  - [korea] South Korea’s tax revenue hits record 400 tn won through October
  - [china] China factory activity expands at slowest pace in 3 months, private PMI shows
  - [korea] Samsung Electronics and SK Hynix are paying more than 44 trillion won in cash dividends by year-end
  - [korea] South Korea Exports Extend Robust Growth Despite AI Market Rout
  - [china] CHINA PBOC CONDUCTS CNY1,397 BLN VIA O/N REVERSE REPO TUES
  - [korea] Gov’t spending set to outpace economic growth, raising fiscal concerns
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7069 TUES VS 6.7080
  - [korea] South Korea Inflation Likely Steady on Year, Poll Shows — Market Talk
  - [korea] South Korea November exports double to record on chip boom
  - [japan] Japan Manufacturing PMI Ticks Higher In November - S&P Global
  - [korea] Korean Won Rides AI Tailwind — Market Talk
  - [china] On December 1, the central bank launched a 1.397 billion yuan overnight reverse repurchase operation.
  - [china] The central bank launched a 1.397 billion yuan overnight reverse repurchase operation today
  - [japan] Announcement of 30-year JGBs to Be Issued in December 2026
  - [japan] Japan MOF To Auction Y600.0B Of 30-Year Govt Bonds Dec 8
  - [korea] (2nd LD) S. Korea's monthly exports hit record US$121.6 bln in Nov. on soaring chip sales
  - [china] China controls the export of humanoid and legged robots to strengthen its scientific and technological strateg
  - [china] Central Bank: On December 1, it launched an overnight reverse repurchase operation of 1.397 billion yuan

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
      "published_utc": "2026-12-01T05:02:45+00:00",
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

