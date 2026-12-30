atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-30T04:12:50.020856+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1071
  🇨🇳 China          984
  🇹🇼 Taiwan         289
  🇰🇷 Coreia do Sul  656

## O que já está no feed (não repita)

  - [china] China's yuan hits 3-week high as central bank fixing breaches key threshold
  - [korea] Korea Western Power (KOWEPO) President Lee Jung-bok: “Not a Single Person Should Be Outside the Bounds of Safe
  - [japan] [Japanese stocks in 2027] Mr. Musha declares! The AI ​​bubble ``collapse theory'' is a ``lie'' / KIOXIA will `
  - [china] China's budgetary spending on health tops 10 trillion yuan in 2021-2025
  - [japan] Dollar's Gains Vs Yen Has Been Capped This Year — Market Talk
  - [china] China to Subsidize New Electric Cars and Pickups to Boost Sales
  - [china] China issues $6 billion in special bonds for goods trade-in funds
  - [china] Chinese chip designers CVA, XTX jump in Hong Kong trading debuts
  - [korea] Retail sales rise 2.1 pct in Nov. on delivery demand
  - [china] On December 30, the central bank launched a 211.5 billion yuan overnight reverse repurchase operation.
  - [japan] Yen Nears Previous Intervention Zone — Market Talk
  - [china] CHINA PBOC CONDUCTS CNY211.5 BLN VIA O/N REVERSE REPO WEDS
  - [china] China's yuan guidance fix breaches key threshold for first time since 2022
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.6998 WEDS VS 6.7002
  - [china] The central bank launched a 211.5 billion yuan reverse repurchase operation, with a net investment of 108.5 bi
  - [japan] Japan food price hikes to triple in early 2027
  - [korea] Industrial output rebounds in Nov.; retail sales, facility investment down
  - [china] Central Bank: On December 30, it launched a 211.5 billion yuan overnight reverse repurchase operation_Stock Ma
  - [china] Chinese chip designers CVA Innovation, XTX Technology surge in Hong Kong debuts
  - [taiwan] Key facts: TSMC reportedly plans 2027 wafer hikes; Goldman lifts target; ARK buys roughly $9M
  - [china] CX Daily: China’s GPU Rental Firms Face Growing Risks From New U.S. Chip Curbs
  - [taiwan] Chip security goes beyond PQC as EU CRA tests Taiwan IC design firms
  - [taiwan] Taiwan's high-end PCB shipments, prices rise as AI demand grows
  - [japan] Bank of Japan interest rate hike, rise in real estate prices, mortgage tax cuts, and expansion of iDeCo... Loo
  - [korea] (2nd LD) Industrial output rebounds in Nov.; retail sales, facility investment down
  - [japan] JGB Yields Fall as Chip Stocks Drop — Market Talk
  - [korea] South Korea's Solid Export Growth Likely Continued in December, Poll Shows — Market Talk
  - [korea] “If the Bank of Korea further increases the base interest rate, the interest burden will increase to 13 trilli
  - [japan] "Looking for a new home with two women and a cat" The contents of the "ideal home" they acquired by renovating
  - [korea] Key facts: SK hynix reports 104.6T won revenue, 83.3T won profit; starts HBM4E production
  - [china] Soybeans rally as Chinese demand eases fears of trade tensions
  - [china] To protect liquidity during the New Year, the central bank launched a 200 billion yuan seven-day reverse repur
  - [japan] The Bank of Japan’s “mysterious theory” of accelerating interest rate hikes even though the real GDP growth ra
  - [korea] Kiwoom Securities: “Earnings at Emart’s Key Subsidiaries Expected to Rebound”... Price Target Raised
  - [china] ‘Muddled middle’: the US AI chip dilemma – restrict China’s rise or keep selling to it?
  - [japan] Japanese paper industry fears steel sector's fate as China imports surge
  - [korea] SK hynix Stock: HBM4E Production Starts Early After an 80% Margin Quarter
  - [japan] In November, the Bank of Japan announced that there were 154,200 individual deposit accounts with 100 million 
  - [japan] The reason why the interest rate market is quiet despite the expansion of the national debt...The déjà vu-like
  - [japan] Why is the food consumption tax set at 1% instead of "zero"? Behind the scenes of Prime Minister Takaichi's ha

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
      "published_utc": "2026-12-30T04:12:50+00:00",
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

