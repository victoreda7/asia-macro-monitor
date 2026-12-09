atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-09T00:53:37.305645+00:00
Total: 3000 manchetes

  🇯🇵 Japão          932
  🇨🇳 China          910
  🇹🇼 Taiwan         311
  🇰🇷 Coreia do Sul  847

## O que já está no feed (não repita)

  - [japan] Why the Bank of Japan communicated its interest rate hike policy to the government (Hiroyuki Kubota) - Expert
  - [korea] South Korea's Pemtron eyes Taiwan base to tap HBM, ABF substrate inspection demand
  - [korea] Seoul shares open lower ahead of Nvidia's earnings, Fed rate decision
  - [korea] Govt. seeks to maintain balance in trade ties with US amid uncertainties: finance minister
  - [korea] South Korean trade minister says US chip investment decisions should be left to firms
  - [japan] Japan manufacturers’ confidence eases from five-year high in December: Reuters poll
  - [korea] South Korea calls Trump's chip policy 'contradictory'
  - [korea] (LEAD) Korean economy grows faster than expected in Q3 on strong exports, investment: BOK
  - [japan] [October Retail Prices] A plate of curry and rice eaten out in 81 cities is 1,218 yen in Kagoshima, the highes
  - [korea] South Korea Q3 GDP revised higher as AI chip demand drives export strength
  - [korea] Key facts: Samsung-Modexus $14.5B deal; stock up, DRAM hikes, HBM talks
  - [japan] November money stock M2 +1.5% year-on-year = Bank of Japan (Reuters)
  - [korea] South Korean won remains undervalued despite rally to a two-year high, S&P economist says
  - [korea] Samsung Electronics to buy Modexus Solutions for $14.5 billion in its biggest acquisition
  - [japan] Nikkei May Fall Amid Caution Ahead of Fed Rate Decision — Market Talk
  - [korea] South Korea's Real GDP Grew 1.1% Quarter on Quarter in Q3
  - [korea] Samsung Electronics to Acquire Cooling Systems Maker Modexus Solutions for $14.46 Billion
  - [korea] Samsung Electronics: Affiliate to Buy 100% Stake in U.S. Data Center Cooling Firm Modexus
  - [korea] Samsung Electronics to Acquire Modexus Solutions for KRW19.019T
  - [korea] Samsung Electronics vai adquirir a Modexus Solutions por US$ 14,5 bilhões, em sua maior aquisição
  - [korea] Samsung Electronics vai adquirir a Modexus Solutions por US$ 14,5 bilhões
  - [korea] Samsung Electronics to buy Modexus Solutions for $14.5 billion
  - [korea] South Korea Q3 GDP +1.1% q/q, beats earlier estimates
  - [korea] Korean economy grows faster than expected in Q3 on strong exports, investment: BOK
  - [korea] (URGENT) Korean economy grows faster than expected at 1.1 pct rate in Q3: BOK
  - [china] Jen Says AI Could Push China's Trade Surplus Near $3 Trillion
  - [china] U.S. Accuses Chinese Executive of Helping Megaspeed Divert Nvidia Chips — WSJ
  - [china] Stephen Jen Warns AI May Hand China $3 Trillion Trade Surplus
  - [china] DOJ indicts Chinese executive who helped divert Nvidia chips to China
  - [china] Chinese experts installed machinery at Iranian factory run by aerospace firm subject to US sanctions, sources 
  - [japan] Funding sources for defense costs: A plan to look ahead without increasing taxes for the time being, governmen
  - [japan] Ruling party seeks vote on consumption tax reduction bill on the 11th, intensifying battle over end of session
  - [china] Nvidia Faces Fresh Scrutiny As U.S. Charges Three In Alleged China Chip Diversion Scheme
  - [japan] <The end of the Reiwa rice turmoil> The reason why a major rice wholesaler turned from its highest profits to 
  - [china] China’s Inflation Likely Eased in November, Caixin Survey Shows
  - [china] The US Department of Justice indicts the CEO and owner of a Chinese company on suspicion of violating export c
  - [japan] Tokyo Electron Ltd. Stock 12‑Month Price Target Cut to JPY 14,980.95, Implies 80% Upside
  - [japan] Advantest Corp. Stock 12‑Month Price Target Cut to JPY 45,681.82, Implies 64% Upside
  - [china] Applied Materials Stocks Fall 2.97% as Export Bills Target China Equipment Sales
  - [china] Megaspeed-linked Chinese CEO charged in alleged $2.5B Nvidia chip diversion scheme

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
      "published_utc": "2026-12-09T00:53:37+00:00",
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

