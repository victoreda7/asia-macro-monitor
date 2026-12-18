atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-18T05:48:27.150129+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1075
  🇨🇳 China          890
  🇹🇼 Taiwan         309
  🇰🇷 Coreia do Sul  726

## O que já está no feed (não repita)

  - [japan] Japan's MUFG, SMBC rebuild their Indonesian banks as the deposit race tightens
  - [japan] Japan’s November inflation climbs to 2.5%, core CPI matches 2.6% forecast
  - [japan] BOJ's Accommodative View Points to Neutral Rate Above 1.75% — Market Talk
  - [japan] [Today's Oha Biz December 18th (Friday)] Bank of Japan Monetary Policy Meeting 2nd day
  - [china] China seen holding lending rates for 19th month as Fed tightening looms
  - [japan] Bank of Japan raises key rate 25bps to 1.5%, highest since 1995
  - [china] China's November refined fuel exports rise 12% as diesel shipments surge
  - [japan] BOJ Watchers Eye Ueda Remarks for Hints on Further Tightening — Market Talk
  - [japan] Yen's Gains Vs. Dollar After BOJ Decision Seem to Lack Conviction — Market Talk
  - [japan] JBIC - JPMorgan, Bank Of America Will Join Japan's State-Owned Lender In Financing A Project To Build Globalfo
  - [japan] What will happen to mortgage loans if the Bank of Japan raises interest rates?
  - [china] Nihon Flush Co Ltd - Concerning Establishment Of A Subsidiary In China
  - [korea] Finance Ministry calls BOK strike 'excessive' amid relocation dispute
  - [korea] (LEAD) BOK workers protest government plan to relocate central bank out of Seoul
  - [taiwan] Construction stocks rose as the central bank relaxed credit controls, and Xinbaba in Beijing hit the limit | S
  - [japan] BOJ on Track to Raise Rates Further Amid Mounting Inflation Concerns — Market Talk
  - [japan] Bank Of Japan Hikes Rate By 25 Bps As Expected
  - [japan] Japan's Nikkei extends gains, yen remains firm after BOJ rate hike
  - [japan] Kioxia To Acquire Toshiba's Semiconductor Product Assembly Business In The Philippines, Nikkei Reports
  - [japan] Liberal Democratic Party Restoration tax reform outline approved to correct tax revenue disparity between Toky
  - [japan] Asian stocks rise after US tech rally, yen steady as BOJ hikes
  - [japan] Bank of Japan Raises Policy Rate Further to 1.5% from 1.25% to Anchor Inflation Around Its 2% Target, Vows to 
  - [japan] Raising interest rates to fight inflation and worrying about weak consumption, the Bank of Japan faces policy 
  - [japan] Bank of Japan raises policy interest rate to around 1.5%; financial environment is assessed as ``accommodative
  - [japan] Bank of Japan raises interest rate to 1.5% Your voice
  - [japan] Post a comment on "Bank of Japan's interest rate hike" Everyone's thread
  - [japan] Asian Stocks Rise, Yen Holds Gains After BOJ Hike: Markets Wrap
  - [japan] Tax cut: Is the restaurant market at a third turning point?
  - [japan] [Topics on Yahoo! Comments] "Contradiction between active fiscal policy and rising interest rates" and "Concer
  - [japan] BOJ Likely to Deliver Two More Rate Hikes in 2027 — Market Talk
  - [japan] BOJ Raises Rates to Highest Level in 31 Years
  - [japan] Japan's Wage-Consumption Cycle Warrants Caution Against Aggressive BOJ Tightening — Market Talk
  - [japan] Bank of Japan decides to raise interest rate to 1.5%, first rate hike three times a year since bubble period
  - [japan] Bank of Japan Raises Rates to Highest Since 1995 — Update
  - [japan] Asia FX: Yen holds gains after BOJ hike as dollar eyes eighth weekly advance By Investing.com
  - [japan] The impact of the Bank of Japan's interest rate hike and the outlook for monetary policy in 2027 (current even
  - [japan] Bank of Japan raises rates to 31-year high
  - [japan] BOJ Path to Further Tightening Fraught With Risks — Market Talk
  - [japan] Resilient U.S. Growth, Hawkish Fed Remain Hurdles to Yen Appreciation — Market Talk
  - [china] The central bank launched a 246.5 billion yuan overnight reverse repurchase operation in the open market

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
      "published_utc": "2026-12-18T05:48:27+00:00",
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

