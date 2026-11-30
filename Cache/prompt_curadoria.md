atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-11-30T03:33:12.983342+00:00
Total: 3000 manchetes

  🇯🇵 Japão          988
  🇨🇳 China          956
  🇹🇼 Taiwan         340
  🇰🇷 Coreia do Sul  716

## O que já está no feed (não repita)

  - [china] Vietnam-China JV launches autos factory, starts building chip, robotics plants
  - [japan] Bank of Japan Governor Ueda says that further interest rate hikes will be ``appropriately determined, includin
  - [japan] Bank of Japan Governor Ueda: Interest rate hikes will be “appropriately determined at every meeting, including
  - [china] China's November PMIs Suggest Fiscal Support Feeding Through to Construction — Market Talk
  - [korea] BOK to serve as vice chair at global central banks network for green financial system
  - [japan] Stock prices rise; buybacks continue mainly in AI/semiconductor-related stocks
  - [japan] Bank of Japan Governor Ueda will “consider the next interest rate hike, including a meeting to be held next mo
  - [japan] BOJ Governor Signals Possible December Rate Hike
  - [japan] 167 items with price hikes in December There will be a rush to raise prices next year before the consumption t
  - [japan] The natural rate of interest that cannot be measured by investing companies alone - Considering the remarks of
  - [china] The central bank launches 1.0835 billion yuan overnight reverse repurchase operation
  - [japan] JGB Yields Rise as Japan Chip Stocks Gain Sharply — Market Talk
  - [china] Vietnam-China JV launches automobile factory, starts building chip, robotics plants near Hanoi
  - [china] CHINA PBOC CONDUCTS CNY1,083.5 BLN VIA O/N REVERSE REPO MON
  - [korea] North Korea’s Kim to Visit China for Possible Summit With Xi
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7080 MON VS 6.7075
  - [japan] Bank of Japan Governor does not say when to raise interest rates; financial environment ``remains accommodativ
  - [japan] Bank of Japan to consider rate hike at every meeting, including next one: governor
  - [japan] Bank of Japan rate hike to be decided in December, Governor Ueda wary of rising prices (Kyodo News)
  - [korea] SK Hynix targets TSMC 3nm talent for customized HBM expansion
  - [korea] Industrial output, retail sales, facility investment fall in October triple whammy
  - [japan] BOJ will make ’appropriate’ rate decision including at next meeting, Ueda says
  - [japan] Japan's 10-year bond yield jumps as BOJ chief signals December rate hike
  - [china] The central bank conducted a 1.0835 billion yuan overnight reverse repurchase operation with an interest rate 
  - [china] On November 30, the central bank launched a 1.0835 billion yuan overnight reverse repurchase operation.
  - [china] The central bank launched a 1.0835 billion yuan overnight reverse repurchase operation with an interest rate o
  - [china] Central Bank: Launching 1.0835 billion yuan overnight reverse repurchase operation on November 30
  - [japan] Greetings from Bank of Japan Governor Ueda (Jiji Press)
  - [japan] Bank of Japan Governor Ueda giving a greeting (Jiji Press)
  - [china] Huo Lihui, chief statistician of the Service Industry Survey Center of the National Bureau of Statistics, inte
  - [china] Operation status of China Purchasing Managers Index in November 2026
  - [china] The central bank's reverse repurchase operation netted 289.5 billion yuan today
  - [japan] US Congress to hear Nvidia CEO, pay attention to Bank of Japan Governor's remarks in Nagoya What are the stock
  - [japan] ``Continue to raise policy interest rates,'' says Bank of Japan Governor (Kyodo News)
  - [japan] Additional interest rate hike to be decided in December; Bank of Japan Governor Ueda gives speech in Nagoya (J
  - [korea] Mirae Asset Securities' high-yield investors bought the most Samsung Electronics shares on the morni..
  - [china] It's not about anime or low prices...Japan's "unknown strength" as seen by a Chinese student who fled his home
  - [japan] Bank of Japan Governor says interest rate hike will be decided including next meeting (Kyodo News)
  - [japan] Speech by Governor UEDA in Nagoya (Japan's Economy and Monetary Policy)
  - [japan] Asahi Shimbun stops publishing articles related to the Prime Minister's press conference and apologizes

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
      "published_utc": "2026-11-30T03:33:13+00:00",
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

