atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-24T21:42:53.754211+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1051
  🇨🇳 China          955
  🇹🇼 Taiwan         320
  🇰🇷 Coreia do Sul  674

## O que já está no feed (não repita)

  - [china] Trump to sign bill restricting China’s access to AI chips; Beijing warns of countermeasures By Reuters
  - [china] The shock of China's car exports exceeding 10 million units a year...Historical level exceeding Japan's peak b
  - [japan] Japan to raise Coast Guard budget amid security tension
  - [china] Trump to sign bill restricting China’s access to AI chips; Beijing warns of countermeasures
  - [japan] Office vacancies in the city center are doing well with a vacancy rate of 0.87%, but 2027 will be a "year of p
  - [japan] Japan's car part imports jump 70% in 5 years as automakers turn to China
  - [japan] Next year's budget bill to be approved by Cabinet today General account will be approximately 151.7 trillion y
  - [china] Rare-Earth Stocks Retreat After US-China Trade Truce Extension
  - [china] Trump to sign China AI chip crackdown bill despite retaliation threat
  - [china] Trump to Sign Legislation Restricting Chip Exports to China Despite Concerns — WSJ
  - [taiwan] Cathie Wood Buys $9 Million of TSMC Stock Ahead of a Big December
  - [korea] SK Hynix Puts $10 Billion Into an AI Fund, About Two Weeks' Profit
  - [korea] Samsung Earns 99% of Its Profit From Chips as Stock Rises 1.6%
  - [china] Factbox-Major chip-gear makers facing revenue risks from tighter US curbs on China
  - [china] Major chip equipment makers face revenue risks from tighter U.S. restrictions on China
  - [china] Dollar heads for best year since 2022 on Fed rate outlook, yuan gains
  - [china] Trump says he will sign law restricting China’s access to US AI chips, NBC News reports By Reuters
  - [china] US, China agree to extend trade truce for six months despite chip tensions
  - [china] EM Stocks, Currencies Gain as US-China Trade Truce Extended
  - [china] Wall Street rises on Christmas Eve as U.S.-China trade truce lifts sentiment
  - [korea] SK Hynix Bets $10 Billion on AI Beyond Memory Chips
  - [china] Central Bank: Launch 200 billion yuan MLF operation on December 25, with a term of 1 year
  - [china] U.S. and China extend trade truce London and Paris stock markets close higher | Securities
  - [china] USA Rare Earth Stock Volatile After US, China Extend Trade Truce
  - [korea] SK Hynix Takes Its AI Ambitions in an Unexpected Direction
  - [japan] Tokyo startup Atom teams with chipmaker Renesas on robots made in Japan, not China
  - [china] Stocks Advance After U.S., China Extend Trade Truce — 2nd Update
  - [china] Stocks get Christmas boost from US-China trade truce, dollar firm
  - [china] China Isotope & Radiation Corp Says Sichuan Tongyuan Registered Capital To Increase By RMB33.7 Million
  - [china] Rare earth stocks reverse gains on U.S.-China trade truce extension
  - [china] U.S.-China Trade Truce Extension a Relief for Grains — Market Talk
  - [korea] Micron, SanDisk and SK hynix Stocks Slide as China Chip War Threatens Memory Supply Chains
  - [china] Analysis of US chip export controls: China’s DUV manufacturing technology is still far behind | Cross-strait
  - [china] Wall Street rises on Christmas Eve as the U.S. and China extend trade truce
  - [china] Dollar eyes best year since 2022, yuan rises on trade truce
  - [china] Rare-Earth Stocks Slide After U.S., China Extend Trade Truce
  - [japan] Amid high prices, there is a movement to choose cheap second-hand items as Christmas presents
  - [japan] Preview: Forecasters See Slower Rise in Japan’s Retail Sales for November on Weaker Store, Auto Sales
  - [japan] Preview: Forecasters See Japanese Industrial Production Bouncing Back in November as Exports Resilient
  - [china] European shares inch towards 1-month highs as U.S.-China truce fuels 6-day rally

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
      "published_utc": "2026-12-24T21:42:54+00:00",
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

