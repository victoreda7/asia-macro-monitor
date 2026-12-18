atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-18T13:03:39.703192+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1084
  🇨🇳 China          895
  🇹🇼 Taiwan         307
  🇰🇷 Coreia do Sul  714

## O que já está no feed (não repita)

  - [japan] Minister of Land, Infrastructure, Transport and Tourism to strengthen housing loan reduction measures
  - [japan] UBS Expects BOJ to Raise Rates Again in Apr Next Year
  - [japan] Infrastructure export strategy revised to “2030 order value target of 50 trillion yen”
  - [china] Chinese Court Convicts Manufacturer for Counterfeiting Havells Trademark, Orders RMB 30,000 Compensation
  - [japan] JPMorgan, Bank of America help finance $21B Japan-backed U.S. chip project
  - [japan] BOJ Could Struggle to Raise Rates in 2027 After New Appointments — Market Talk
  - [china] Geely Holding - Announces Manufacturing Agreements In Europe And China
  - [japan] Bank of Japan Governor Ueda indicates intention to continue raising interest rates 7 times since taking office
  - [china] Micron shares slide as export curbs, weak China demand cloud outlook
  - [china] India tightens curbs on Chinese solar cells in clean energy projects from January 1
  - [japan] Banks continue to raise deposit interest rates
  - [china] Agricultural Bank Of China To Invest 5 Billion Yuan In China Internet Investment Fund
  - [china] Behind China’s renewed push to turn geopolitical turmoil into yuan gains
  - [china] The 10-Point: China Has the U.S. Over a Barrel in the Fight Over AI Chip Exports — WSJ Newsletter
  - [china] Insight: Behind China's renewed push to turn geopolitical turmoil into yuan gains
  - [japan] Tokyo Lifestyle Co., Ltd. Reports First Six Months of Fiscal Year 2027 Financial Results
  - [china] Micron shares fall as export restrictions and weak demand in China hurt outlook
  - [japan] In response to the Bank of Japan's interest rate hike, mega banks raise interest rates on ordinary deposits. M
  - [china] The central bank’s net investment in the open market this week was 390.5 billion yuan and reverse repurchase o
  - [china] The central bank invested a net 390.5 billion yuan in reverse repurchase operations in the open market this we
  - [china] China Returns to Fiscal Austerity With 2026 Growth Goal in Reach
  - [japan] 39 proposals were passed, including an additional supplementary budget totaling over 18.5 billion yen Kagoshim
  - [korea] Why is SK hynix stock sliding today?
  - [japan] Bank of Japan Raises Rates to Highest Since 1995 — WSJ
  - [japan] November consumer price index increased by 2.6% compared to the same month last year [Consumption sites]
  - [japan] Bank of Japan raises interest rate to 1.5% (Kyodo News): Governor: “Forex market trends are an important facto
  - [japan] [Details of press conference] Governor Ueda “Sustainably achieve the 2% price stability target”
  - [china] Beijing wants to exclude some investment from EU rules targeting foreign subsidies: source
  - [china] Exclusive | Beijing seeking exclusions from EU rules targeting foreign subsidies: source
  - [japan] [Yen depreciation will not end] Daisuke Karakama forecasts the dollar-yen exchange rate in 2027 / A “trigger” 
  - [japan] The Bank of Japan's monetary policy was out of control even before Governor Ueda took office #Expert Topic (Ke
  - [japan] Asia FX: Yen extends rebound after BOJ hike as dollar retreats from 21-month high By Investing.com
  - [china] NVIDIA stock rating reiterated by Raymond James amid China chip probe
  - [japan] Bank of Japan raises rates amid inflation pressure and yen weakness
  - [japan] Bank of Japan decides to raise policy interest rate to 1.5%, highest level in 31 years ``We also need to pay a
  - [japan] Yen firms as BOJ delivers expected hike, dollar eyes best run since 2023
  - [taiwan] Foxconn Group collaborates with investigation into alleged theft of Nvidia chips
  - [japan] Yen market price rises due to concerns about foreign exchange intervention
  - [japan] Bank of Japan raises rates to 31-year high, signals more hikes as yen risks mount
  - [korea] Hyundai nearly doubles data center budget on global backing in $9.7 bn Korean AI push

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
      "published_utc": "2026-12-18T13:03:40+00:00",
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

