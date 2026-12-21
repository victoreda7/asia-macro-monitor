atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-21T07:32:45.618794+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1092
  🇨🇳 China          876
  🇹🇼 Taiwan         313
  🇰🇷 Coreia do Sul  719

## O que já está no feed (não repita)

  - [japan] Ministry of Health, Labor and Welfare adjusts new investment framework in next fiscal year's budget proposal t
  - [korea] South Korea freezes Q1 2027 electricity rates, mulls doubling fuel-cost cap
  - [japan] BOJ to raise rates to 2.0% next year then pause, ex-central bank policymaker says
  - [japan] Dollar's Bias Against Yen Remains Upward, Technical Analysis Suggests — Market Talk
  - [korea] South Korean shares surge over 2% as chipmakers rally on strong export data
  - [china] Bank Indonesia, Hong Kong Monetary Authority launch framework to promote use of rupiah and offshore yuan
  - [korea] '200 Trillion Won' National Growth Fund Takes Root ... Expands South Korea's Growth Potential Through AI, Semi
  - [japan] Next fiscal year budget proposal adjusted to total over 150 trillion yen Budget request exceeds 143 trillion y
  - [china] Asia markets rise on Wall Street momentum; China keeps LPRs unchanged
  - [japan] Interview: Will the Bank of Japan raise interest rates to 2% in the first half of next year, then wait and see
  - [china] Global Steel Demand Likely Supported Despite Weaker Chinese Consumption — Market Talk
  - [korea] Hyundai Motor Company Jumps 14% on CES Hopes, Prompting Profit-Taking; SK hynix Back in the Shopping Cart [Wha
  - [china] China to resume sulphuric acid exports from 2027, consultancy SMM says
  - [japan] Japan chip-gear stocks slump on worries over US export restrictions
  - [korea] Presidential office rebukes BOK over relocation opposition, questions independence concerns
  - [japan] Activist Palliser says Hirose Electric undervalued, seeks 200 billion yen buyback By Investing.com
  - [china] Opinion: China Has a Prudent Blueprint for Consumption Tax Reform
  - [korea] Samsung, SK hynix eye 60% jump in chip spending amid memory crunch
  - [korea] Qualitas Semiconductor Wins 664 Million Won Order
  - [china] Chinese chip players seek Japan expansion despite risks on both sides
  - [japan] Activist Palliser says Hirose Electric undervalued, seeks 200 billion yen buyback
  - [japan] U.S. Department of Commerce adds three AI-related Japanese companies to export restrictions
  - [japan] Japan targets over 150 trillion yen in combined budget proposals, TBS reports By Investing.com
  - [china] Tim Scott Questions Whether Howard Lutnick Told ‘The Whole Truth’ in Nvidia-China Chip Hearing
  - [korea] Exports up 83.5 pct in first 20 days of Dec. on strong chip demand
  - [japan] Japan targets over 150 trillion yen in combined budget proposals, TBS reports
  - [korea] Samsung forecast to overtake SK hynix in global HBM market in 2027
  - [japan] December 2026 Bank of Japan Policy Meeting Review - Summary of this meeting and future market outlook [Sumitom
  - [korea] South Korea Trade Agency Names AI, Power Grids, Shipbuilding, Defense as 2027 Export Bets
  - [korea] Asian currencies mixed as dollar retreats; Korean won remains under pressure
  - [japan] Balance of the Fiscal Loan Fund (End of November 2026)
  - [korea] Kakao Pay, Coinbase To Collaborate On KRW Stablecoin Business To Enhance Tech And Global Reach
  - [japan] Japan eyes combined budgets of over 150 trillion yen, TBS says
  - [china] U.S., China Likely to Extend Trade Truce Ahead of January Deadline — Market Talk
  - [japan] [Original] Next year's budget proposal and this year's supplementary budget proposal will be adjusted to a com
  - [japan] Japan's Marubeni to launch real estate fund in India
  - [china] The central bank reveals five major risks in the development of AI. China’s expansion into non-U.S. markets ma
  - [china] The central bank reveals risks in the development of AI. China’s expansion into non-U.S. markets may crowd out
  - [taiwan] Luxury home lines raised by tens of millions! Yongqing Housing: Transaction volume of mid- to high-priced resi
  - [china] U.S. Blacklists Entities Supplying China With AI Chips, Cloud Compute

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
      "published_utc": "2026-12-21T07:32:45+00:00",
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

