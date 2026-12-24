atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-24T12:04:22.583492+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1059
  🇨🇳 China          943
  🇹🇼 Taiwan         319
  🇰🇷 Coreia do Sul  679

## O que já está no feed (não repita)

  - [china] Repeat & Correct: Treasury Yields Fall After U.S.-China Trade Truce
  - [china] The Logistics Report: U.S., China Extend Trade Truce to July — WSJ Newsletter
  - [korea] Chip-led Kospi tumble dulls South Korea’s holiday luxury shopping season
  - [taiwan] Panache Digilife Ltd Enters Into Contract Manufacturing Agreement For Projectors With Indian Subsidiary Of A T
  - [japan] Bank of Japan Governor Ueda says AI trends are “an important point when considering the pace of interest rate 
  - [japan] Consumption tax cut to lift Japan's GDP growth by 0.1 point in FY 2027
  - [japan] Japan targets 160 trillion yen in public-private investment over 5 years
  - [china] European shares inch towards 1-month highs as U.S.-China truce fuels 6-day rally
  - [china] China is rumored to expand rare earth export controls. Ministry of Economic Affairs: Unwilling to see impact o
  - [china] US stock futures edge higher as US-China trade truce lifts sentiment
  - [china] Singapore To Reportedly Charge Nvidia Customer Megaspeed As Alleged China Chip-Smuggling Scandal Widens
  - [japan] Japanese Yen Falls as Fed Rate-Rise Bets Outpace BOJ — Market Talk
  - [china] Trump Hints He’ll Veto China Chip Export Bill
  - [china] Rare earth stocks retreat as U.S.-China trade truce extension eases supply fears
  - [china] Stock Market Today: Dow, S&P 500, Nasdaq Futures Rise on Trade Truce Extension With China — BLIN, SPCX, CTRX i
  - [china] China First Heavy Industries Plans 2.5 Billion Yuan Unit Capital Boost From 5 Investors
  - [china] Copper climbs on Chilean mine halt, US-China trade truce
  - [japan] Consumption tax reduction and support funds “boosting growth rate of personal consumption” Cabinet Office esti
  - [china] The United States expands chip export controls, adding variables to Huida's business in China | International
  - [china] The central bank may implement comprehensive interest rate cuts and reserve requirement ratios around the seco
  - [china] US-China trade truce gives stocks Christmas lift By Reuters
  - [china] US rare earth miners fall after US-China truce deal extension
  - [china] Shaanxi Construction Engineering Group's Unit Win 1.3 Billion Yuan Bid For EPC Project
  - [china] Central Bank: Will launch 200 billion yuan 1-year MLF operation on December 25
  - [china] Stock Futures Edge Higher After U.S., China Extend Trade Truce
  - [china] US, China agree to extend trade truce for six months despite chip tensions
  - [china] Stock futures edge higher as U.S. and China extend trade truce
  - [japan] Bank of Japan Governor: ``AI will be the deciding factor'' regarding ``additional interest rate hikes'' in the
  - [china] Central Bank: Launch 200 billion yuan MLF operation on December 25, with a term of 1 year
  - [japan] Bank of Japan highlights AI as key factor affecting rate-hike schedule
  - [china] Central Bank: Will launch 200 billion yuan MLF operation on December 25
  - [japan] Third interest rate hike in a year, first in 37 years. Former Bank of Japan council member: ``The world is in 
  - [china] China urges US not to implement chip bill, confirms 6-month trade truce extension
  - [china] China urges US not to implement chip bill, confirms trade truce extension
  - [china] Bitcoin, Asian stocks find Christmas cheer in US-China trade truce
  - [china] Total assets of China's central SOEs surpass 100 trln yuan for 1st time
  - [japan] The mainstream budget for Christmas cakes is ``less than 5,000 yen.'' Some stores have raised prices for the s
  - [china] U.S. inflation sticky, Washington-Beijing truce extended - What’s moving markets
  - [china] Treasury Yields Fall, Eurozone Yields Steady After U.S.-China Trade Truce
  - [taiwan] Personnel changes of the central bank: Wu Guihua, director of the central bank, retires and is promoted | Sank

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
      "published_utc": "2026-12-24T12:04:23+00:00",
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

