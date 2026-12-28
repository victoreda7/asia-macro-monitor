atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-28T06:37:14.479121+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1104
  🇨🇳 China          965
  🇹🇼 Taiwan         279
  🇰🇷 Coreia do Sul  652

## O que já está no feed (não repita)

  - [japan] Kusuri No Aoki Holdings Co Ltd - To Buy Back Up To 6.02% Of Own Shares Worth 28.5 Billion Yen
  - [japan] Senshu Ikeda Holdings Inc - To Buy Back Up To 0.72% Of Shares Worth 10 Billion Yen
  - [china] Asian equities slide ahead of final trading week as softer China industrial data, U.S. chip curbs weigh on sen
  - [japan] US to relax rules on weapons exports to Japan, South Korea
  - [japan] JGB yield curve steepens in thin trade, market weighs BOJ's rate hike pace
  - [japan] Yen exchange rate 1 dollar = mid-162 yen level The weakest level of yen since the July intervention
  - [korea] Why US investors are paying 40% more for SK hynix shares
  - [china] Bitcoin slips below $48,500 as China chip curbs weigh on risk appetite
  - [korea] SK hynix begins mass production of 8-High HBM4E with over 16Gbps speeds
  - [japan] Risk-sensitive currencies slide on chip worries; yen on intervention watch
  - [japan] Japan retail sales slow to 2.2% Y/Y in November; industrial production ticks up 0.2% M/M
  - [korea] Incheon Handball Veteran Shim Jae-bok Starts Coaching, Calls Star a Guide
  - [korea] Protest against BOK relocation
  - [taiwan] The stock market crash drags down the consumer confidence index for three consecutive drops. Scholars reveal t
  - [japan] BOJ December summary signals backing for further rate hikes while urging caution above 1.5%
  - [china] Trump will not sign China AI chip bill but will let it become law
  - [china] USAR, MP, UUUU Stocks Jump Overnight After Trump’s China Chip Move: Retail Traders Speculate Nvidia, Micron, S
  - [china] Rising Chinese import prices threaten Europe’s cheap goods dividend
  - [china] China puts brakes on infrastructure spending splurge
  - [china] ``Tax revenues are rapidly increasing'' in China amid economic slowdown... Background to the shocking tighteni
  - [china] Weekly Recap: ASML's China service and IP may face risk and Trump backs tighter export rules
  - [china] China and Hong Kong stocks drop on US chip curb jitters
  - [korea] Seoul's housing market cools under Lee's crackdown, but only at top
  - [korea] Gov't dismisses allegations over motives behind BOK relocation
  - [japan] Concerns about yen depreciation due to interest rate hikes by US and European central banks Main opinions from
  - [china] Trump Signals He’ll Allow China Chip Curbs to Become Law
  - [korea] Why is SK Hynix stock sliding today?
  - [japan] Why is Japanese Yen US Dollar stock sliding today?
  - [china] China's yuan dips as US chip export bill weighs on sentiment
  - [china] Trump Reportedly Warns China Chip Export Legislation Risks World War III as Crypto Bettors Wager on Bill’s Fat
  - [korea] South Korea shares slip on chip export curbs
  - [japan] Stock prices fall, sell orders for semiconductor-related stocks
  - [china] The central bank launches 56 billion yuan overnight reverse repurchase operation
  - [japan] Will the Bank of Japan's rate hike continue in 2027? Prime Minister Takaichi's ``true intentions'' are questio
  - [china] China is no longer a "rule receiver"...The goal of Xi Jinping's "great power diplomacy" as seen in the China-R
  - [japan] Asia FX: Yen hits 5-month low as BOJ flags inflation risks from currency weakness
  - [japan] BOJ's Summary of Opinions Supports Continued Rate Increases — Market Talk
  - [japan] ``There is a big risk of not raising interest rates.'' Bank of Japan ``Main opinion'' ``We are still a long wa
  - [korea] Six Institutions, Including the BOK and KDIC, to Join Forces Against Relocation to Regional Areas
  - [japan] Prime Minister Takaichi held a press conference regarding the resignation of Minister of Education, Culture, S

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
      "published_utc": "2026-12-28T06:37:14+00:00",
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

