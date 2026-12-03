atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-03T10:42:44.981555+00:00
Total: 3000 manchetes

  🇯🇵 Japão          980
  🇨🇳 China          930
  🇹🇼 Taiwan         310
  🇰🇷 Coreia do Sul  780

## O que já está no feed (não repita)

  - [korea] South Korea Budgets 1.4 Trillion Won for Strategic Export Fund, but Law Stalls
  - [korea] Export Access for K-Home Appliances and Cosmetics in Ecuador Expands
  - [china] Nvidia lawyer says Chinese tech giants gave US government feedback on planned chip sale guardrails
  - [china] Central Bank: Launching 800 billion yuan buyout reverse repurchase operation on December 4
  - [china] China's service sector growth accelerates, but employment falls, private PMI shows
  - [taiwan] Taoyuan airport passenger traffic expected to hit 50 million in December
  - [japan] Informants questioned at House of Councilors special committee Opinions on support payments based on income an
  - [china] The central bank will launch an 800 billion yuan buyout reverse repurchase operation on December 4
  - [japan] Japan-Korea summit meeting to be held at a hot spring area in Fukui Prefecture early next month
  - [japan] Japanese Yen Could Strengthen Against Dollar After Fed Rate Decision — Market Talk
  - [china] China Southern Power Grid Energy Storage's Subsidiary To Invest In Pumped-Storage Power Station
  - [japan] Cool Japan Mechanism in the red to be abolished
  - [korea] Amazon teams up with Samsung, SK Hynix on HBM4, HBM4E for next AI chip
  - [japan] Japan’s Waning Power to Defend Yen Raises Intervention Bar
  - [china] Central Bank: Will carry out 800 billion yuan buyout reverse repurchase operation for a period of 3 months
  - [china] Central Bank: Will carry out 800 billion yuan buyout reverse repurchase operation with a period of 3 months
  - [china] The central bank will launch an 800 billion yuan buyout reverse repurchase operation
  - [china] Central Bank: Launching 800 billion yuan buyout reverse repurchase operation on December 4 with a period of 3 
  - [china] MAC questions Beijing's motives behind Taitung fruit import measures
  - [korea] Semiconductor Boom Pushes South Korean Won-Dollar Rate Into 1,310s for First Time in Two Years
  - [korea] South Korea's Record Budget Brings Local Funding Gains, but Airport Plans Stall
  - [taiwan] Ruentex Development: Attributable profit reached TWD 13.995bn alongside a residential pipeline above NT$150bn
  - [korea] 30 Trillion Won to Be Poured Into Lee Jae Myung-Style Public Housing Next Year
  - [china] BeOne Medicines Likely Shielded From Trade Tensions With China — Market Talk
  - [japan] [Topics on Yahoo! Comments] "The limits of the Bank of Japan's interest rate hikes and measures to counter hig
  - [china] China Could Cut Next Year's Growth Target at December Political Meetings — Market Talk
  - [japan] Warren Buffett "repeatedly recommended investments" during his lifetime: 10% of his cash goes into short-term 
  - [japan] Sendai City Council December regular meeting opens to submit supplementary budget bill that includes costs to 
  - [japan] House of Councilors Liberal Democratic Party, National Relations Committee Chairman, consumption tax reduction
  - [japan] Fed Signals Key For Direction of Yen — Market Talk
  - [korea] S. Korean won hits 26-month high against US dollar
  - [japan] Huang Faces Senate and USD/JPY Nears Intervention Territory
  - [japan] Mabuchi Motor - To Buy Back Up To 3.0% Own Shares Worth 12.789 Billion Yen On Tostnet-3
  - [korea] Hyundai Motor Completes Ulsan EV Plant, Leading Future Mobility Manufacturing Innovation
  - [korea] Paradise Co Ltd To Acquire Real Estate Worth 220 Billion Won
  - [china] China Central Bank Chief Touts Sound Financing for Nation’s AI
  - [korea] South Korea’s Financial Services Commission Budget More Than Doubles as 3% Loans Launch
  - [korea] Hyundai Motor Company Stock 12‑Month Price Target Cut to KRW 478,166.67, Implies 75% Upside
  - [japan] NIPPON STEEL CORP. Stock 12‑Month Price Target Raised to JPY 764.55, Implies 10% Upside
  - [japan] Dollar hits 20-mth high on rate hike bets; yen on intervention watch By Investing.com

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
      "published_utc": "2026-12-03T10:42:45+00:00",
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

