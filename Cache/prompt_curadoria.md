atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-11-30T07:12:41.966491+00:00
Total: 3000 manchetes

  🇯🇵 Japão          993
  🇨🇳 China          950
  🇹🇼 Taiwan         343
  🇰🇷 Coreia do Sul  714

## O que já está no feed (não repita)

  - [china] China continues anti-dumping duties on polyphenylene sulfide imports
  - [japan] Bank of Japan Governor says he will make an appropriate decision at every meeting, including the next one, to 
  - [china] Chinese banks to cut rate on interbank demand deposits, sources say
  - [japan] “Two-year government bond auctions are weak, fluctuating due to Bank of Japan governor's remarks” Ushi-san Kum
  - [japan] Stock prices “will rise significantly in the long run” Bank of Japan Governor Ueda (Jiji Press)
  - [japan] Bank of Japan Director Kamiyama emphasizes the role of central bank money in tokenized finance (new economy)
  - [japan] At 3 p.m., the dollar was stuck at around 159 yen, the Bank of Japan governor's remarks were as expected, and 
  - [japan] Auction Result of 2-Year JGBs on November 30, 2026 (For JGB Market Special Participants)
  - [japan] BOJ chief signals strong chance of December rate hike By Reuters
  - [japan] BOJ Governor Signals Possible December Rate Hike — Update
  - [japan] Bank of Japan Governor Ueda ``appropriate decision'' on interest rate hike included in decision at December me
  - [japan] Prime Minister Takaichi “aims to pass the remaining bills during the session” with consumption tax reduction b
  - [china] China Manufacturing Activity Shrinks
  - [china] China Nov LNG imports seen dipping on high spot prices
  - [china] Cover Story: Huang Is Back at Nvidia, but China’s AI Chip Crunch Deepens
  - [taiwan] Viking Global makes TSMC its top holding, exits Microsoft, and halves Meta
  - [korea] Korea's chip exposure to US tech giants deepens: BOK
  - [korea] Why is SK Hynix stock surging today?
  - [korea] Why is Samsung Electronics stock surging today?
  - [china] China's CXMT to showcase next-gen DRAM research alongside SK hynix
  - [japan] Japan's retail sales beat forecasts in October; industrial output unexpectedly contracts
  - [japan] ``We must remain vigilant'' as prices rise, says Bank of Japan governor (Kyodo News)
  - [japan] BOJ’s Ueda signals possible rate hike at December meeting By Investing.com
  - [japan] BREAKING NEWS: Price moves broadly in line with BOJ outlook since Oct. policy meet: Ueda
  - [japan] AI demand is “extremely strong”, says Bank of Japan governor (Kyodo News)
  - [china] Asian stocks caught between U.S. export controls and China localisation
  - [china] China's PMI economy has shrunk for the second consecutive month Legal Person: Export growth will slow down in 
  - [china] Nvidia chip leak fears: Trump adviser plays down risks, remains mum on China access
  - [korea] Global SM, a precision metal manufacturing company, announced on the 30th that it recorded a consoli..
  - [japan] BOJ’s Ueda signals possible rate hike at December meeting
  - [japan] Chief Cabinet Secretary Kihara: “Defense spending will be considered during the budget formulation process, in
  - [china] China's PMIs Signal Economic Growth Remains Sluggish — Market Talk
  - [taiwan] Taiwan manufacturing conditions improve in October on AI demand: TIER
  - [china] China factory output returns to growth, but demand remains weak in November
  - [taiwan] Taiwan’s Gigabyte slides amid row over banned Nvidia AI chips in China
  - [china] The People's Bank of China reverse repurchase operation net investment of 289.5 billion yuan
  - [japan] Bank of Japan to raise interest rates in December: The focus of monetary policy will shift from oil prices to 
  - [china] China’s Factory Activity Slump Comes With New Deflationary Fears
  - [china] China's yuan hovers at 4-week high, set for 5th straight monthly rise
  - [china] It's not about anime or low prices...Japan's "unknown strength" as seen by a Chinese student who fled his home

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
      "published_utc": "2026-11-30T07:12:42+00:00",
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

