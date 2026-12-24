atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-24T06:22:52.581046+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1062
  🇨🇳 China          932
  🇹🇼 Taiwan         316
  🇰🇷 Coreia do Sul  690

## O que já está no feed (não repita)

  - [japan] Bank of Japan Governor Ueda: AI trends are an important factor in considering interest rate hikes
  - [japan] Auction Result of 2-Year JGBs on December 24, 2026 (For JGB Market Special Participants)
  - [japan] Bank of Japan highlights AI as key factor affecting rate-hike schedule
  - [china] Asian markets climb on tech rebound, six-month U.S.-China trade truce extension
  - [korea] SK hynix commits $10B to AI and semiconductor investments in 2027
  - [japan] Japan services PPI rises 3.7% Y/Y in November, slowest pace since August
  - [china] US and China agree 6-month extension to trade truce
  - [korea] BOK relocation battle moves to Assembly as union demands parliamentary probe
  - [china] Rare Earth Stocks Trend Overnight as US-China Trade Truce Cools Rally: USAR, UUUU, CRML in Focus
  - [china] China Says It Agreed to Extend Trade Truce With U.S. by Six Months
  - [korea] Sebo Manufacturing Engineering Construction Wins 80.8 Billion Won Order
  - [korea] Sebo Manufacturing Engineering Construction Wins 87.6 Billion Won Order
  - [china] US and China extend trade truce by 6 months to July 10
  - [china] UK imports of prefabricated Chinese steel more than doubled in 2026
  - [china] China’s export curbs on mini jet engines punish Ukraine’s war effort
  - [korea] Asian currencies gain as dollar retreats after U.S. inflation data; won, yuan lead
  - [japan] BOJ Governor Sees AI as Key Factor in Policymaking
  - [china] US, China trade truce lends Christmas lift to stocks
  - [china] US and China Agree to Extend Trade Truce by Another Six Months
  - [japan] Bank of Japan Governor Ueda says rising semiconductor prices will "act as upward pressure on prices" (Yomiuri 
  - [japan] JGB yields steady as market soothed by government's issuance plan
  - [china] China, U.S. Agree to Extend Trade Truce Arrangements by Six Months to July 10, State Media Says
  - [japan] Trends surrounding AI are important for deciding interest rates, Bank of Japan governor influences economy and
  - [china] Rare-Earth Stocks Retreat After US-China Trade Truce Extension
  - [china] China confirms six-month extension of trade truce with US
  - [china] China stocks slip to near 1-1/2-year low despite US trade truce extension
  - [china] China plans measures to stabilise property market in 2027, state media reports
  - [china] Shandong Iron And Steel Says To Repurchase Shares For Up To 150 Mln Yuan
  - [china] Chongqing Iron's Chairman Proposes Company To Repurchase Shares For Up To 1 Bln Yuan
  - [korea] The Bank of Korea said, “If the base interest rate is increased by 0.75%p, housing prices in the metropolitan 
  - [japan] AI, “key points” for deciding interest rate hikes and the Bank of Japan governor (Kyodo News)
  - [japan] BOJ chief highlights AI as key factor affecting rate-hike pace, timing
  - [korea] [The Bank of Korea’s Warning ①] When interest rates rise… Housing prices in the metropolitan area fell 9.6%
  - [china] China Money Market: The overnight repurchase rate broke 1.23% and hit a new low in more than seven months. Pay
  - [china] India can outperform China as AI shifts from chips to productivity gains, says Julius Baer
  - [china] Yuan set for biggest jump in a month on US-China trade truce extension
  - [japan] Japan moving to new phase in digital finance, BOJ executive says
  - [japan] Auction Result of 2-Year JGBs on December 24, 2026
  - [china] China Fines Two Japanese Firms for Breaching Gallium Export Controls
  - [china] Asia stocks gain as U.S.-China trade truce extension lifts sentiment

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
      "published_utc": "2026-12-24T06:22:53+00:00",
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

