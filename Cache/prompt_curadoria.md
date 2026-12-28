atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-28T08:22:53.533701+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1102
  🇨🇳 China          966
  🇹🇼 Taiwan         279
  🇰🇷 Coreia do Sul  653

## O que já está no feed (não repita)

  - [korea] Korean battery, solar firms stand to benefit as China tightens screws on excess capacity
  - [china] Trump will not sign China AI chip bill but will let it become law
  - [korea] Construction, manufacturing jobs shrink amid automation, weak domestic demand
  - [china] Trump Signals He’ll Allow China Chip Curbs to Become Law
  - [china] Key facts: NVIDIA China licenses barred Jan. 1; revenue up 103%; House passed export bill
  - [korea] South Korea shares slip on chip export curbs
  - [korea] Why is Samsung Electronics stock sliding today?
  - [japan] Stock price decline Sell orders for semiconductor-related stocks
  - [korea] SK Hynix Begins Mass Production Of Next-Gen HBM4E DRAM For AI Ahead Of Schedule
  - [japan] Asia FX: Yen approaches five-month low as BOJ flags inflation risks from currency
  - [korea] Seoul shares fall over 2% on chip export curb woes
  - [japan] Japan's November oil imports rise 5.3% y/y as US shipments surge
  - [china] U.S. stock futures fall as Trump lets China AI chip bill become law
  - [china] BYD’s Stella Li Challenges Trump on Chinese EVs, Says US Automakers Can’t Compete Globally, Takes Swipe at Tes
  - [japan] Risk-sensitive currencies slide on chip worries; yen on intervention watch
  - [japan] Yen Slides to Weakest Since July in Thin Holiday Trading
  - [korea] (LEAD) Seoul shares fall over 2 pct on chip export curb woes
  - [japan] Japan's Nikkei closes lower on chip sector concerns
  - [korea] Institutions Buy 1.9 Trillion Won, but Samsung Electronics and SK hynix Drag KOSPI Below 5,200
  - [china] Bitcoin Slips Under $50,000 as China Chip Curbs Dent Appetite
  - [korea] Seoul shares fall over 2 pct on chip export curb woes
  - [korea] (URGENT) Seoul shares fall over 2 pct lower on chip-export curb woes
  - [japan] Kusuri No Aoki Holdings Co Ltd - To Buy Back Up To 6.02% Of Own Shares Worth 28.5 Billion Yen
  - [japan] Senshu Ikeda Holdings Inc - To Buy Back Up To 0.72% Of Shares Worth 10 Billion Yen
  - [china] Asian equities slide ahead of final trading week as softer China industrial data, U.S. chip curbs weigh on sen
  - [japan] US to relax rules on weapons exports to Japan, South Korea
  - [japan] JGB yield curve steepens in thin trade, market weighs BOJ's rate hike pace
  - [japan] Yen exchange rate 1 dollar = mid-162 yen level The weakest level of yen since the July intervention
  - [korea] Samsung Electronics Co., Ltd. President Lee Won-jin: “TVs Will Go Beyond Simple Recommendations to Become Devi
  - [korea] Why US investors are paying 40% more for SK hynix shares
  - [china] Bitcoin slips below $48,500 as China chip curbs weigh on risk appetite
  - [korea] SK hynix begins mass production of 8-High HBM4E with over 16Gbps speeds
  - [japan] Japan retail sales slow to 2.2% Y/Y in November; industrial production ticks up 0.2% M/M
  - [korea] Incheon Handball Veteran Shim Jae-bok Starts Coaching, Calls Star a Guide
  - [taiwan] The stock market crash drags down the consumer confidence index for three consecutive drops. Scholars reveal t
  - [japan] BOJ December summary signals backing for further rate hikes while urging caution above 1.5%
  - [china] USAR, MP, UUUU Stocks Jump Overnight After Trump’s China Chip Move: Retail Traders Speculate Nvidia, Micron, S
  - [china] Rising Chinese import prices threaten Europe’s cheap goods dividend
  - [china] China puts brakes on infrastructure spending splurge
  - [china] ``Tax revenues are rapidly increasing'' in China amid economic slowdown... Background to the shocking tighteni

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
      "published_utc": "2026-12-28T08:22:53+00:00",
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

