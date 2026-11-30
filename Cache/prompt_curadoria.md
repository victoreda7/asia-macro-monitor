atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-11-30T09:33:19.586230+00:00
Total: 3000 manchetes

  🇯🇵 Japão          993
  🇨🇳 China          948
  🇹🇼 Taiwan         345
  🇰🇷 Coreia do Sul  714

## O que já está no feed (não repita)

  - [korea] After $1tr export milestone, Korea Customs Service turns to small exporters
  - [china] Gigabyte Traces Banned Nvidia Chips Reportedly Found in China to Customer in Malaysia
  - [korea] REG - Samsung Electronics Samsung Elec - SMSD - 2026 3Q Interim Business Report
  - [taiwan] A MediaTek, empresa de desenvolvimento de chips de IA apoiada pela Nvidia, busca empréstimo de US$ 1,4 bilhão 
  - [taiwan] Nvidia-backed AI chip designer MediaTek seeks $1.4 billion loan - Bloomberg News
  - [japan] Premium yellowtail fetches 3 mil. yen at auction in Japan's Ishikawa Pref.
  - [korea] North Korea’s Kim to Visit China for Possible Summit With Xi
  - [japan] Japan’s Factory Output Unexpectedly Dips After Inventory Buildup
  - [korea] National tax revenue exceeded 400 trillion won for the first time this year. It is analyzed that cor..
  - [korea] With the largest government budget ever worth 821 trillion won set for final deliberation by the Nat..
  - [korea] Korea Customs Service steps up war against drugs
  - [korea] Korea Customs Service expands global cooperation amid trade uncertainties
  - [japan] Bank of Japan Governor Ueda gives speech in Nagoya: ``We will make an appropriate decision, including next mon
  - [korea] The Korean economy is expected to record a high real growth rate of nearly 4% this year and next yea..
  - [japan] Bank of Japan Governor Ueda decides to raise interest rates, including at December meeting; caution about stoc
  - [china] China approves JV between CNPC Kunlun Manufacturing, Unitree and Beijing Fanjie Intelligent Technology
  - [japan] Taki Chemical Co Ltd - To Buy Back Up To 2.16 % Of Shares Worth 800 Million Yen
  - [japan] Bank of Japan Governor Kazuo Ueda gives a speech in Nagoya, reiterating his intention to raise the policy inte
  - [china] Gigabyte says it followed export rules after Shanghai server report
  - [china] Commentary: AI’s Weak Link Is Infrastructure, Not Chips
  - [korea] South Korea's Export Growth Likely Picked Up in November, Poll Shows — Market Talk
  - [japan] Bank of Japan Governor Ueda: Interest rate hikes will be “appropriately determined at every meeting, including
  - [japan] JGB yields rise after BOJ chief signals December rate hike
  - [japan] Stock price rose by more than 1,300 yen, recovered to the 60,000 yen level, bought orders for AI and semicondu
  - [japan] Japan Housing Starts Fall More Than Expected In October
  - [japan] USD/JPY Weekly Outlook: Fed Hikes, AI Volatility and a Sleeping Yen
  - [china] China continues anti-dumping duties on polyphenylene sulfide imports
  - [japan] Bank of Japan Governor says he will make an appropriate decision at every meeting, including the next one, to 
  - [china] Chinese banks to cut rate on interbank demand deposits, sources say
  - [japan] “Two-year government bond auctions are weak, fluctuating due to Bank of Japan governor's remarks” Ushi-san Kum
  - [japan] Stock prices “will rise significantly in the long run” Bank of Japan Governor Ueda (Jiji Press)
  - [japan] Bank of Japan Director Kamiyama emphasizes the role of central bank money in tokenized finance (new economy)
  - [japan] At 3 p.m., the dollar was stuck at around 159 yen, the Bank of Japan governor's remarks were as expected, and 
  - [china] China’s Factory Activity Slump Comes With Deflationary Fears
  - [japan] BOJ’s Ueda Gives Speech That Reinforces December Rate Hike View
  - [japan] Auction Result of 2-Year JGBs on November 30, 2026 (For JGB Market Special Participants)
  - [japan] BOJ chief signals strong chance of December rate hike By Reuters
  - [japan] BOJ Governor Signals Possible December Rate Hike — Update
  - [japan] Bank of Japan Governor Ueda ``appropriate decision'' on interest rate hike included in decision at December me
  - [japan] Prime Minister Takaichi “aims to pass the remaining bills during the session” with consumption tax reduction b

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
      "published_utc": "2026-11-30T09:33:19+00:00",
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

