atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-24T04:22:52.201315+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1064
  🇨🇳 China          926
  🇹🇼 Taiwan         317
  🇰🇷 Coreia do Sul  693

## O que já está no feed (não repita)

  - [japan] BOJ chief highlights AI as key factor affecting rate-hike pace, timing
  - [china] Shandong Iron And Steel Says To Repurchase Shares For Up To 150 Mln Yuan
  - [china] Chongqing Iron's Chairman Proposes Company To Repurchase Shares For Up To 1 Bln Yuan
  - [korea] The Bank of Korea said, “If the base interest rate is increased by 0.75%p, housing prices in the metropolitan 
  - [japan] AI, “key points” for deciding interest rate hikes and the Bank of Japan governor (Kyodo News)
  - [korea] [The Bank of Korea’s Warning ①] When interest rates rise… Housing prices in the metropolitan area fell 9.6%
  - [china] India can outperform China as AI shifts from chips to productivity gains, says Julius Baer
  - [china] US, China trade truce lends Christmas lift to stocks
  - [china] Yuan set for biggest jump in a month on US-China trade truce extension
  - [japan] Japan moving to new phase in digital finance, BOJ executive says
  - [japan] Auction Result of 2-Year JGBs on December 24, 2026
  - [china] China Fines Two Japanese Firms for Breaching Gallium Export Controls
  - [china] Asia stocks gain as U.S.-China trade truce extension lifts sentiment
  - [china] Rare-Earth Stocks Retreat After US-China Trade Truce Extension
  - [china] Copper rises as Chile orders mine closure, US-China trade truce extended
  - [china] Dow, S&P 500 Futures Climb, Nasdaq Futures Slip Overnight After China Trade Truce Ahead Of Christmas Weekend —
  - [japan] Japan futures rise as US-China trade truce extension lifts Shanghai market
  - [korea] SK Hynix says it will invest $10 billion in AI, semiconductors
  - [china] Stock prices rise, positive impression of US-China trade war ``truce''
  - [korea] Construction Contract Value Rises 28% in a Year to 77 Trillion Won in Q3 on Semiconductor Tailwinds
  - [korea] The Bank of Korea says 'we're not there yet' amid continued falling housing transactions... Will it be a monet
  - [china] US, China to extend trade truce for six months despite chip tensions
  - [japan] [Topical topics on Yahoo! Comments] "Gap between minimum wage and price increases" and "Sense of crisis over J
  - [china] MP, USAR, CRML, UAMY Stocks Tumble Overnight: Critical Metals CEO Says China Truce Won’t Fix Supply Chains – R
  - [korea] South Korean stocks rebound on tech rally amid US-China trade truce extension
  - [japan] Alpha HPA Approves Contract With Japanese Manufacturer For Spherical Alumina
  - [korea] SK Hynix Lines Up $10B For AI And Chips Push, Completes $15B Buyback Ahead Of Deadline
  - [taiwan] Cathie Wood Buys More TSMC Stock as Trump Questions Chip Curbs, Ark Trims Anthropic
  - [china] US, China extend trade truce by six months to July 2027 amidst chip export row
  - [china] The central bank launches 58.5 billion yuan overnight reverse repurchase operation in the open market
  - [china] CHINA PBOC CONDUCTS CNY58.5 BLN VIA O/N REVERSE REPO THURS
  - [china] On December 24, the central bank launched a 58.5 billion yuan overnight reverse repurchase operation.
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7040 THURS VS 6.7081
  - [korea] SK Hynix to Begin Next Year With $10 Billion AI Bet — Update
  - [china] The Central Bank of China: Today it launched a 58.5 billion yuan overnight reverse repurchase operation, with 
  - [china] Asian markets gain on Wall Street tech rally, US-China trade truce extension
  - [japan] Japan to keep annual government bond sales steady at $1 trillion in next fiscal year, document shows
  - [japan] Japan to more than double retail bond issuance in fiscal 2027, Bloomberg reports
  - [china] The central bank launched a 58.5 billion yuan overnight reverse repurchase operation in the open market on Dec
  - [china] Central Bank: On December 24, it launched a 58.5 billion yuan overnight reverse repurchase operation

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
      "published_utc": "2026-12-24T04:22:52+00:00",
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

