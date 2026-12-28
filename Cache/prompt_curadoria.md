atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-28T14:32:50.019378+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1099
  🇨🇳 China          975
  🇹🇼 Taiwan         281
  🇰🇷 Coreia do Sul  645

## O que já está no feed (não repita)

  - [korea] Korean battery, solar firms stand to benefit as China tightens screws on excess capacity
  - [china] Wall St set for lower open as China AI chip bill, Cuba strikes rattle investors
  - [china] Greenland Mines Calls on Chipmakers to Back New Rare Earth Supply Amid China Export Concerns
  - [china] Nvidia in Focus as Trump Allows New China AI Chip Export Restrictions
  - [china] Wall Street set to open lower as US bill on AI chips for China and attacks on Cuba rattle investors
  - [china] Trump warns chip bill could make Chinese attack on Taiwan inevitable
  - [japan] Yen Falls Amid Rising Fx Intervention Signals
  - [china] Bitcoin Slips Under $50,000 as China Chip Curbs Dent Appetite
  - [china] China to adjust import tariff rates and tariff lines from 2027
  - [china] Wall Street futures fall as restrictions on China chips and attacks on Cuba
  - [japan] Battered yen draws record deposits in South Korea
  - [japan] Yomiuri: Japan to Revamp Retail JGBs with New Products, Lower Minimum Purchase Unit
  - [taiwan] Cathie Wood's weekly trades: buys $9M in Taiwan Semiconductor, trims Shopify, Tesla
  - [japan] Ethereum: JPYSC yen stablecoin enters public circulation - 06 Jan 2027
  - [china] Bitcoin slides to $48.3k as China chip curbs weigh on risk appetite
  - [japan] Yen Falls Against Majors
  - [china] Shares of rare earths companies rise after Trump allows China's AI chip bill to become law
  - [china] Rare earth stocks climb after Trump lets China AI chip bill become law
  - [china] Soybeans fall as Trump warns chip law to harm US-China relations
  - [japan] Bitcoin Fell Nearly 4% Last Time America Rescued the Yen, and That Level Is Close
  - [china] Hong Kong stocks fall, China retreats slightly as US restrictions on chips weigh
  - [japan] Main opinions from the Bank of Japan's December meeting: "We are not prejudged on the pace of interest rate hi
  - [korea] SK hynix starts mass production of HBM4E memory chip
  - [china] Weekly Recap: AMD posts record Q3 revenue and export act would bar its China processor sales
  - [china] China’s top state banks to boost 2027 cybersecurity budgets by up to 15% as AI hacking fears mount
  - [china] U.S. futures slide as Trump announces strike on Cuba; China AI chip curbs
  - [japan] Japan-Korea summit meeting to be held at Awara Onsen in Fukui Prefecture on the 8th of next month
  - [japan] Food prices will rise for more than 20,000 items in 2026 for the second consecutive year, with price hikes occ
  - [china] Released before the New Year! The central bank will carry out 200 billion yuan of reverse repurchase, analysis
  - [china] Trump Says He Will Let China Chip Bill Pass Without His Signature
  - [japan] Dollar strengthens amid fragile sentiment, yen on intervention watch By Reuters
  - [japan] Dollar strengthens amid fragile sentiment, yen on intervention watch
  - [china] China's November net gold imports via Hong Kong fall 17.8% m/m
  - [taiwan] In response to a half-digit interest rate hike, the central bank: From now on, it will adjust the interest rat
  - [china] China’s banks to boost cybersecurity budgets for 2027 amid AI threats - report
  - [china] The central bank will launch a 200 billion yuan 7-day reverse repurchase operation
  - [japan] The U.S. attacks Cuba and ``buys emergency dollars,'' causing the yen to weaken and the dollar to appreciate.
  - [china] China Tightens Corporate Payment Controls Following Cyberattacks
  - [japan] Bank of Japan December Decision Meeting Positive opinion on future interest rate hikes (ABEMA TIMES)
  - [japan] Prime Minister Takaichi held a press conference regarding the U.S. attack on Cuba, etc.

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
      "published_utc": "2026-12-28T14:32:50+00:00",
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

