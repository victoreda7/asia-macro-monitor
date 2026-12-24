atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-24T00:02:53.891368+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1069
  🇨🇳 China          913
  🇹🇼 Taiwan         322
  🇰🇷 Coreia do Sul  696

## O que já está no feed (não repita)

  - [korea] Key facts: SK hynix reports Q3 results; deals cover half of 2027-28 capacity; approves $10 billion AI plan
  - [korea] Key facts: Samsung revenue 195 trillion won; Italy fines €100,000; US bill may ease chip pressure
  - [japan] International Transactions in Securities (Weekly; based on reports from designated major investors)
  - [japan] Services Producer Price Index (Nov.)
  - [china] WHITE HOUSE/FLORIDA POOL REPORT: President Trump Q&A with reporters at 'Made in America' event; extends China 
  - [china] US and China agree 6-month extension to trade truce
  - [korea] SK Hynix says it will invest $10 billion in AI, semiconductors
  - [korea] “If interest rates rise by 0.75%p, apartment prices in Seoul will fall by 11%.”
  - [china] US-China trade truce extended 6 months to July 10, Bessent says
  - [japan] Japan Producer Price Data Due On Thursday
  - [china] US, China to Extend Trade Truce by Six Months, Bessent Says
  - [china] US and China agree on 6-month extension of Busan trade pact
  - [japan] Will "Osechi from the 100 yen range" become the new standard? Now is the time to enjoy the popular black beans
  - [china] U.S. and China agree to six-month trade truce extension, Bessent says
  - [china] U.S., China agree to extend trade truce by six months
  - [japan] Dark clouds hanging over Masayoshi Son's ``AI total bet investment''... Expectations and dangers of SoftBank G
  - [china] MP Materials and USA Rare Earth Climb as China Weighs Export Ban
  - [china] Lam Research Planned for Lower Sales in China Before the Export Bill Passed
  - [taiwan] TSMC Needs About $17 Billion in December to Reach Its Forecast Midpoint
  - [korea] SK Hynix Stock Trades Near 4.5 Times Earnings After an 80% Margin Quarter
  - [china] Trump Questions the Chip Bill, but Nvidia's $130 Billion Forecast Already Excludes China
  - [china] Almonty Indus Stock Jumps as China Considers Export Restrictions Before Deadline
  - [japan] Budget for next year is finalized General account is at record high Tax revenue also at record high
  - [japan] Diet adjourned to decide on budget; Minister of Education, Culture, Sports, Science and Technology Seki voices
  - [china] Exclusive-China weighs broader rare earth export curbs in showdown over US chip bill, sources say
  - [china] US Rare Earth Miners Soar After Reuters Report on China's Export Restrictions
  - [china] US rare earth miners rally after Reuters report on China export curbs
  - [korea] S.Korea to relocate BOK from Seoul despite strike threat; KIC to move closer to NPS
  - [japan] Yen Watchers Divided on Prospect for Currency to Rebound in 2027: JPY/USD
  - [china] Chip equipment stocks face biggest risk from tighter China export curbs
  - [china] US-China Chip Fight Spills Into Rare Earths — Why USAR Stock Is Surging
  - [korea] Korea’s EA Asset Management to acquire real estate specialist Metheus Asset Management
  - [china] Trump Wants Only Nvidia's Top Chips Kept From China
  - [china] China Moves to Extend Bitcoin Mining Ban Across Hardware Supply Chain
  - [china] Rare Earth Stocks Jump as China Threatens New Export Controls in AI Chip Battle
  - [china] Trump Signals Doubts Over Chip Curbs as China Weighs Retaliation
  - [china] The central bank launched an 800 billion yuan buyout reverse repurchase program and invested a net 300 billion
  - [japan] Japan Proposes Tighter Export Controls on Chips and Cloud Computing
  - [china] USAR jumps as China eyes rare earth export ban
  - [china] China Tian Yuan Healthcare Says Tian Yuan Manganese Transferred 62.54% Stake In Co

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
      "published_utc": "2026-12-24T00:02:54+00:00",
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

