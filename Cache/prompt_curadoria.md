atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-28T05:32:52.109612+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1106
  🇨🇳 China          962
  🇹🇼 Taiwan         279
  🇰🇷 Coreia do Sul  653

## O que já está no feed (não repita)

  - [japan] BOJ December summary signals backing for further rate hikes while urging caution above 1.5%
  - [china] Trump will not sign China AI chip bill but will let it become law
  - [china] USAR, MP, UUUU Stocks Jump Overnight After Trump’s China Chip Move: Retail Traders Speculate Nvidia, Micron, S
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
  - [japan] “There is a big risk of not raising interest rates” Bank of Japan releases “main opinions” from December monet
  - [japan] Yen briefly hits 5-month low after BOJ policy signals
  - [japan] The summary of the opinions of the Bank of Japan's December meeting was released. Members are worried that the
  - [korea] Korean battery, solar firms stand to benefit as China tightens screws on excess capacity
  - [japan] Bank of Japan debated inflationary impact of weak yen, December summary shows
  - [japan] BOJ Flagged Concerns Over Weak Yen During December Meeting
  - [japan] Bank of Japan wary of upside risk of inflation, need to raise interest rates going forward
  - [china] On December 28, the central bank launched a 56 billion yuan overnight reverse repurchase operation.
  - [china] Weekly Liquidity Observation | As New Year’s Eve approaches, attention will be paid to the central bank’s shor
  - [korea] Most Asian currencies tread water, South Korean won weakens most
  - [korea] SKHY Stock In Focus: South Korean Giant Starts Mass Production Of New Memory Chip Ahead Of Schedule
  - [korea] Samsung Elec, SK hynix start week lower on U.S. chip curbs
  - [japan] ``Main opinions'' announced at the Bank of Japan's December meeting, ``There is still a considerable distance 
  - [japan] ``Main opinions'' released at Bank of Japan's December meeting, ``There is still a considerable distance to th
  - [korea] Hackers breached Samsung Electronics' systems by infiltrating vendor, MP says
  - [japan] Euro set for worst year since 2015; yen on intervention watch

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
      "published_utc": "2026-12-28T05:32:52+00:00",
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

