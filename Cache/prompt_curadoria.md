atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-29T02:52:51.622930+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1089
  🇨🇳 China          985
  🇹🇼 Taiwan         278
  🇰🇷 Coreia do Sul  648

## O que já está no feed (não repita)

  - [korea] South Korean local governments distribute up to 300,000 won ``Lunar New Year's living support money'' per pers
  - [japan] Strategists Expect Japan to Wait for More Yen Weakness Before Intervening
  - [japan] Food prices to increase by March next year for about 3 times the number of items Will be brought forward befor
  - [korea] Pressure For Micron And SK Hynix, But A Boon For Apple? Pentagon Removes China’s Biggest DRAM Supplier From Mi
  - [china] On December 29, the central bank launched a 103 billion yuan overnight reverse repurchase operation.
  - [china] How Chinese Carmakers Are Avoiding Europe's Tariffs: Building EVs in Spain — WSJ
  - [korea] Samsung Electronics to support global expansion of 15 startups at CES 2027
  - [china] Nanjing Opens Redemption for First Token Vouchers, Offering Up to 5 Million Yuan per Entity
  - [china] CHINA PBOC CONDUCTS CNY103 BLN VIA O/N REVERSE REPO TUES
  - [china] The central bank launched a 303 billion yuan reverse repurchase operation, with a net withdrawal of 153 billio
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7002 TUES VS 6.7017
  - [china] The central bank launched a 103 billion yuan overnight reverse repurchase operation today
  - [china] The central bank launches 103 billion yuan overnight reverse repurchase operation
  - [china] Chinese chip designer Alkaidsemi, battery materials maker Kunlun rise in Hong Kong debuts
  - [korea] Korea's ‘anti-stock price suppression’ law to cover subsidiaries, sub-subsidiaries to prevent loopholes
  - [japan] Dollar stands strong as strikes on Cuba lift safe-haven demand, yen lingers
  - [china] Key facts: BYD begins upgrades for about 3 million China cars; buys Brazil lithium rights; Stella Li says it w
  - [taiwan] Key facts: TSMC; ARK bought 25,733 depositary shares; Q4 revenue forecast at $52.3B-$54.3B
  - [china] Rare-Earth Stocks Rally as China Expected to Counter U.S. Chip Controls
  - [korea] South Korea Business Confidence Posts Biggest Drop in Nearly Two Years in December
  - [korea] S. Korea's chip boom set to extend into 2027, but challenges remain
  - [korea] South Korea's December Inflation Likely Above 2% Target — Market Talk
  - [korea] Key facts: SK hynix spent about 40 trillion won; signed 14 deals; began HBM4E production
  - [korea] Lee Yeon-bok, Lu Ching Lai Join Restaurant Battles on Culinary Class Wars 3
  - [japan] Average Contract Interest Rates on Loans and Discounts (Nov.)
  - [china] How did Germany end up importing more machinery from China than it exports?
  - [korea] Weekly Recap: SK hynix posts record third-quarter results and completes buyback early
  - [japan] Yen Slides to Weakest Since July in Thin Holiday Trading
  - [china] Trump to Let China Chip Curbs Become Law, Testing Trade Truce
  - [china] SA analyst: U.S.-China tensions raise fresh inflation and Fed concerns
  - [taiwan] TSMC Needs About NT$546 Billion in December Sales to Reach Its Forecast Midpoint
  - [china] Wall Street retreats with restrictions on chip exports to China and attack on Cuba reducing risk appetite
  - [china] Project reformulates the export of chips by the USA and restricts the sale of equipment to China
  - [china] How China Can Hit Back at US Over New AI Chip Curbs
  - [china] How Tighter China Chip Rules Could Actually Help Bloom Energy Stock — Barrons.com
  - [taiwan] Cathie Wood Buys $9 Million in TSMC Stock, Trims Tesla and Nvidia
  - [china] It's not just chips - how new controls on exports to China could hit the broader AI trade
  - [china] China's rare-earth exports to Japan drop 45% nearly 1 year after new curbs
  - [china] EU wheat tracks Chicago lower as US-China trade tensions weigh
  - [korea] SK hynix Stock Falls 3.7% With Its 20 Trillion Won Buyback Finished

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
      "published_utc": "2026-12-29T02:52:51+00:00",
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

