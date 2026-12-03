atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-03T03:02:56.929935+00:00
Total: 3000 manchetes

  🇯🇵 Japão          989
  🇨🇳 China          933
  🇹🇼 Taiwan         319
  🇰🇷 Coreia do Sul  759

## O que já está no feed (não repita)

  - [china] China's yuan firms after premier signals confidence on growth
  - [japan] Japan services PMI hits six-month low in November
  - [china] October shipments of foreign-branded phones in China rise 25% y/y, CAICT data shows
  - [china] China’s central bank to assess AI impact, keep policy supportive, governor says
  - [korea] South Korean won up, Philippine peso down among Asian currencies
  - [china] China RatingDog services PMI rises as official gauge slips into contraction
  - [korea] “300,000 won a month for lunch alone”… Service prices are a drag on price stability in South Korea (JoongAng I
  - [japan] Tepco To Establish A New Holding Company To Consolidate Its Subsidiaries In Areas Other Than Nuclear Power, Ni
  - [china] China’s services activity growth quickens, but employment falls, private PMI shows
  - [japan] US, JP Finance Ministers to Hold Online Meeting Today, Expected to Discuss Yen Depreciation
  - [china] The central bank launched a 451 billion yuan overnight reverse repurchase operation today
  - [japan] Japan, US finance chiefs to hold online meeting Thursday as yen slumps
  - [japan] Long-Term JGB Yields Rise as AI Stocks Gain — Market Talk
  - [china] CHINA PBOC CONDUCTS CNY451 BLN VIA O/N REVERSE REPO THURS
  - [china] On December 3, the central bank launched a 451 billion yuan overnight reverse repurchase operation.
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7052 THURS VS 6.7079
  - [japan] Announcement of 5-year JGBs to Be Issued in December 2026
  - [japan] Japan MOF To Auction Y2.5T Of 5-Year Govt Bonds Dec 10
  - [korea] Kospi, Nikkei rise; Asian markets edge higher even as chip sell-off weighs on AI stocks
  - [korea] South Korea approves record budget increase for next year
  - [taiwan] Taiwan machinery industry sees stronger growth ahead as machine tools recover
  - [japan] Inflation is latest buzzkill for Japan’s year-end party season
  - [japan] Japan's Rapidus To Postpone Mass Production Of High-End Ai Chips, Nikkei Reports
  - [japan] Japan’s inflation mindset
  - [japan] Intervention Trigger Not Yet in Sight for Yen — Market Talk
  - [korea] South Korea passes the 2027 budget bill with a record scale of 100 trillion yen, highest net increase and incr
  - [korea] Gov't tightens oversight of cross-border crypto transfers under new FX rules
  - [korea] Foreign reserves rise for 2nd month in Nov. on increased foreign currency deposits
  - [japan] Japan's services expansion slows to six-month low in November, PMI shows
  - [japan] What do you pay most attention to as the impact on your daily life of the Bank of Japan's additional interest 
  - [korea] Outreach Counseling for Stalking Victims, Expanded Childcare Services ... Ministry of Gender Equality and Fami
  - [korea] KONA I Shares Hit Limit as Local Currency Budget Rises 123%
  - [japan] What do you pay most attention to as the impact on your daily life of the Bank of Japan's additional interest 
  - [japan] Bank of Japan likely to raise interest rates further to curb price inflation to 1.5% at December meeting (Jiji
  - [korea] [Beyond the Rainbow Gate] Recent news on the base interest rate, which rose three times in the second half of 
  - [japan] Tragedy that befell a couple in their 60s with assets of 50 million yen who moved from a high-end nursing home
  - [japan] International Transactions in Securities (Weekly; based on reports from designated major investors)
  - [japan] Sources of Changes in Current Account Balances (Projections for Dec.)
  - [japan] Nikkei May Remain Rangebound Amid Uncertainty Over Energy Costs — Market Talk
  - [korea] ‘Record-High’ 825 Trillion Won Budget Bill Passes National Assembly ... 4 Trillion Won Higher Than Government 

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
      "published_utc": "2026-12-03T03:02:57+00:00",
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

