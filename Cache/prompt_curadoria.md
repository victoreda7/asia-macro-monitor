atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-11T00:12:44.272380+00:00
Total: 3000 manchetes

  🇯🇵 Japão          902
  🇨🇳 China          920
  🇹🇼 Taiwan         310
  🇰🇷 Coreia do Sul  868

## O que já está no feed (não repita)

  - [china] Chinese car export exceeds 10 million units for the first time
  - [taiwan] Sinbon sees semiconductor equipment demand through 2030, capex over 5x
  - [korea] Korea-US interest rate gap widens to 1%p... The Bank of Korea imposes an additional increase on household loan
  - [japan] Nikkei May Fall After U.S. Inflation Raises Prospects of Fed Tightening — Market Talk
  - [china] China Reaffirms Pledges to Cut Rates, Maintain Fiscal Deficit
  - [china] Trump Says US Will Extend Its Trade Truce With China
  - [japan] Yen exchange rate temporarily fell to the low 161 yen level to the dollar, the weakest yen level in about 4 an
  - [china] China’s Strategy in the Race for AI Chip Supremacy
  - [japan] Last-minute adjustments to vote on consumption tax reduction bill, ruling party considering extending session
  - [japan] [October Retail Prices] Shoe heel repair costs are 1,680 yen per pair in Tokyo's wards, 440 yen higher than fi
  - [china] China announces economic policy for next year “Expanding domestic demand and paying close attention to the imp
  - [taiwan] SpaceX Gets a Gift as TSMC Takes Swipe at Equipment Suppliers — Barrons.com
  - [japan] Bank of Japan will discuss raising policy interest rate to 1.5% at next week's decision meeting, first rate hi
  - [japan] BOJ Watchers Expect Rate Hikes in Both December and March
  - [japan] Bank of Japan's Monetary Policy Board Meeting: Policy Rate to be Raised to 1.5% in Response to Upside Risks to
  - [china] China says it will aim for more balanced trade, as another Trump-Xi meet looms
  - [china] Nvidia To Tighten Grip On AI Hardware, Retaining Ownership To Curb China Chip Smuggling: NVDA Stock Erases Gai
  - [taiwan] TSMC Stocks Move Lower as November Revenue Rises 63.5% but Trails October
  - [japan] Bank of Japan's monetary policy meeting adjusts by raising policy interest rate to 1.5%... to respond to the r
  - [korea] SK hynix Stocks Climb 3.17% After Giving Back Half of a 6.75% Intraday Surge
  - [china] Trump says US will extend China trade truce ahead of Xi meeting
  - [china] Huang tells lawmakers Nvidia to tighten controls on China's access to AI chips
  - [china] Nvidia CEO to tell lawmakers he used ’poor judgment’ and lay out plan to limit China’s access to chips
  - [china] Trump says US will extend trade truce with China
  - [japan] Japan poised to tighten money-laundering safeguards at unlisted firms
  - [china] Nvidia's chief executive must tell parliamentarians that he made an “error of judgment” and present a plan to 
  - [china] Seacon Shipping Group Says Subsidiary Enters Loan Agreement With Industrial Bank Shanghai Branch
  - [japan] Local Fiscal Council: Tokyo Metropolitan Government’s proposal for specific measures to review the allocation 
  - [china] Hong Yuan 3Q 2026: Revenue $41.02K, EPS ($0) — 10-Q Summary
  - [china] Midday Need to Know: Broadcom rallies, Nvidia chip prices surge on China black market, & more
  - [china] Nvidia’s Jensen Huang faces classified Capitol Hill interview over AI chip sales to China
  - [china] Brazil may break G20 consensus in Miami and line up with China, Canada on US tariffs
  - [taiwan] Taiwan ministry rejects TSMC founder Morris Chang's power shortage claim
  - [japan] India's Assam invites Japanese supply chain investment ahead of Tata chip plant start
  - [japan] TIMEE: Record Q2 margin funds growth while a new hiring service targets JPY 10 billion
  - [china] Breaking | Trump says US will extend China trade truce ahead of G20 meeting with Xi in Miami
  - [china] Trump says US will extend China trade truce ahead of G20 meeting with Xi
  - [china] Nvidia AI Chips Are Selling for $2.7 Million on China Black Market
  - [taiwan] TSMC Revenue Cools in November, Still Up 64% on Year
  - [china] Trump signals extended China trade truce, soybean purchases, and Fed frustration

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
      "published_utc": "2026-12-11T00:12:44+00:00",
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

