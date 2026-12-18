atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-18T09:03:01.468122+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1088
  🇨🇳 China          882
  🇹🇼 Taiwan         308
  🇰🇷 Coreia do Sul  722

## O que já está no feed (não repita)

  - [korea] [National Focus] Sejong Mayor Cho Sang-ho says, “Sejong is the best location for the Bank of Korea headquarter
  - [japan] Expert: BOJ likely to keep raising rates into next year
  - [japan] BOJ chief Ueda puts wage talks, consumption tax cut in focus for 2027
  - [taiwan] Central Bank: U.S. data center construction slows down but will not stop. AI risks affect the stock market thr
  - [china] Skychem Technology Plans To Acquire 70% Stake In High-Tech Material Firm For 546 Million Yuan
  - [japan] Forex Market Highlights: Yen Rises After BOJ Hike, Pound Surprised by BOE Hold, and More
  - [japan] Forex Market Highlights: Yen Rises After BOJ Hike, Pound Surprised by BOE Hold
  - [china] China’s tech giants seek to cut memory orders from Samsung, SK Hynix
  - [japan] USD/JPY: Hawkish BoJ Hike Gives Yen a Chance
  - [japan] Japan yields retreat from highs, yen pares gains on BOJ's measured tone
  - [japan] BOJ Chief Keeps Guard Up Against Inflation After Rate Hike
  - [japan] [Breaking news] Bank of Japan Governor Ueda holds a press conference, the reason for the interest rate hike, a
  - [japan] Bank Of Japan Hikes Key Rate To 31-Year High
  - [china] China's January-November fiscal revenue up 4.5% y/y
  - [japan] Liberal Democratic Party Restoration Tax Reform Outline decided to correct tax revenue disparity between Tokyo
  - [korea] The base interest rate is rising... Home loan interest rate ‘fixed vs. variable’: How to choose?
  - [japan] Bank of Japan Governor Ueda’s comments at news conference
  - [japan] Bank of Japan raises key rate to 1.5% in 3rd hike of year, 1st such move in 37 years
  - [japan] Interest rate hike is at an “appropriate pace”: Bank of Japan Governor Ueda (Jiji Press)
  - [japan] Toyota Labour Union To Ask For Base Salary Increase Of 15,000 Yen A Month For 2027, Nikkei Says
  - [japan] USDJPY: Yen Edges Higher as Bank of Japan Raises Interest Rates to 31-Year High of 1.5%
  - [japan] Japanese stocks held on to gains and ended higher as the Bank of Japan raised interest rates as expected | Sec
  - [korea] Opposition’s Im Lee-ja: ‘No Surprise BOK Relocation; It Would Undermine Independence and Threaten Financial St
  - [japan] Maintaining an accommodative environment and continuing to raise interest rates in line with economic, price a
  - [japan] BREAKING NEWS: Financial conditions remain accommodative after latest hike: BOJ Ueda
  - [japan] BREAKING NEWS: BOJ chief says signs may be emerging of cumulative rate hikes
  - [japan] BOJ Raises Rates to Highest Level in 31 Years
  - [japan] Bank of Japan governor says he will “carefully watch” the impact of interest rate hikes (Kyodo News)
  - [japan] Asian stocks rise but AI worries linger, yen firms after BOJ hike
  - [korea] South Korea eyes AI exports as foreign interest grows, deputy PM says
  - [japan] Yen Pares Gains After BOJ Raises Rates With Two Dissents
  - [japan] Bank of Japan governor says interest rate hike is at an “appropriate pace” (Kyodo News)
  - [japan] BREAKING NEWS: Ueda sees rate-hiking pace right, stabilizing inflation more difficult
  - [japan] Asia FX: Yen extends rebound after BOJ hike as dollar retreats from 21-month high
  - [japan] Bank of Japan governor says interest rate hike will be decided at every meeting (Kyodo News)
  - [japan] BREAKING NEWS: BOJ to maintain rate-hike stance, weigh risks in deciding timing, pace: Ueda
  - [japan] BREAKING NEWS: BOJ to check impact of AI, Mideast, forex on Japan economy, prices: Ueda
  - [japan] ``Continue to raise policy interest rates,'' says Bank of Japan governor (Kyodo News)
  - [japan] Bank of Japan Governor says ``accommodative financial environment'' even after interest rate hike (Kyodo News)
  - [korea] Why is Samsung Electronics stock sliding today?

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
      "published_utc": "2026-12-18T09:03:01+00:00",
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

