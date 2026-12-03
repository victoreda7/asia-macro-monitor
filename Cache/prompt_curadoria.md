atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-03T00:52:47.397945+00:00
Total: 3000 manchetes

  🇯🇵 Japão          980
  🇨🇳 China          937
  🇹🇼 Taiwan         324
  🇰🇷 Coreia do Sul  759

## O que já está no feed (não repita)

  - [japan] Intervention Trigger Not Yet in Sight for Yen — Market Talk
  - [korea] Gov't tightens oversight of cross-border crypto transfers under new FX rules
  - [korea] Foreign reserves rise for 2nd month in Nov. on increased foreign currency deposits
  - [japan] Japan's services expansion slows to six-month low in November, PMI shows
  - [japan] What do you pay most attention to as the impact on your daily life of the Bank of Japan's additional interest 
  - [korea] Outreach Counseling for Stalking Victims, Expanded Childcare Services ... Ministry of Gender Equality and Fami
  - [korea] KONA I Shares Hit Limit as Local Currency Budget Rises 123%
  - [japan] Bank of Japan likely to raise interest rates further to curb price inflation to 1.5% at December meeting (Jiji
  - [japan] Tragedy that befell a couple in their 60s with assets of 50 million yen who moved from a high-end nursing home
  - [japan] International Transactions in Securities (Weekly; based on reports from designated major investors)
  - [japan] Sources of Changes in Current Account Balances (Projections for Dec.)
  - [japan] Nikkei May Remain Rangebound Amid Uncertainty Over Energy Costs — Market Talk
  - [korea] ‘Record-High’ 825 Trillion Won Budget Bill Passes National Assembly ... 4 Trillion Won Higher Than Government 
  - [korea] South Korea's Bigger 2027 Budget May Have Limited Growth Impact — Market Talk
  - [japan] US expects Japan to increase defense spending
  - [china] Nissan Chemical to make materials in China for local chip production
  - [japan] Japan's Rapidus to postpone mass production of high-end AI chips
  - [japan] Bank of Japan likely to raise interest rate further to 1.5%
  - [japan] Bank of Japan likely to raise interest rate further to 1.5% in December meeting (Jiji Press)
  - [japan] [Illustrated] Bank of Japan likely to raise interest rates further to 1.5% to curb price inflation - December 
  - [japan] USD/JPY at 161.48 Tests the Limits of US-Japan Intervention Tolerance
  - [japan] Japan blue chips lost in translation as 10% make English reporting errors
  - [japan] Yen’s Slide Past 160 Tests Tokyo as Traders Eye Fed Decision: JPY/INR
  - [taiwan] Ayar Labs And Mediatek Collaborate To Tape Out Portfolio Of Optical Engines On Tsmc’S Coupe Platform
  - [china] US lawmakers say Nvidia's top lawyer was frank when answering questions about chip flow to China
  - [japan] Hon Hai prepares for the end of "NVIDIA's strongest", all-out strategy to fully support Google's proprietary s
  - [japan] Dollar pinned at near 21-month high, yen consolidates in intervention territory
  - [japan] Yen exchange rate: Temporarily in the mid-161 yen range to $1, with heightened concerns about market intervent
  - [japan] Finance Minister Katayama and U.S. Treasury Secretary Bessent arrange for online meeting
  - [japan] "Prices in France are high" In my home country "about 870 yen" → less than half the price in Japan What surpri
  - [taiwan] Inflation employment data supports European stocks to close higher | Securities
  - [china] China's Crude Imports Return to Prewar Levels in November, Data Shows
  - [japan] Takaichi's tax cut push crowds out plans for more defense spending
  - [japan] Yen falls past 161 to dollar as strong US economy bolsters greenback-buying
  - [japan] SBI VC Trade plans Bitcoin-backed yen loans for 2027
  - [japan] 160 yen level again! The weak yen is putting an end to the Takaichi administration. Shift to aggressive fiscal
  - [china] QSR: Growth targets remain intact as franchising, China expansion, and brand execution drive the next phase
  - [japan] Dollar edges up on Fed hike expectations, yen breach of 161 puts intervention in focus
  - [taiwan] Buffett's TSMC puzzle: out of the stock, not out of Arizona
  - [korea] South Korea to Boost Record Budget, Cut Bond Sales on Chip Boom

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
      "published_utc": "2026-12-03T00:52:47+00:00",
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

