atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-07T22:34:19.840425+00:00
Total: 3000 manchetes

  🇯🇵 Japão          927
  🇨🇳 China          931
  🇹🇼 Taiwan         312
  🇰🇷 Coreia do Sul  830

## O que já está no feed (não repita)

  - [korea] Weekly Recap: SK hynix target cuts and Solidigm drops New York NAND plant
  - [japan] Financial Services Agency to ease conditions for non-bank funds to enter the money lending industry
  - [taiwan] <Two days left> ``Major flaws'' found in late Nvidia report, ``re-examination'' of Taiwan... Japan is also bei
  - [japan] Will the bursting of the AI ​​investment bubble hit Japan in 2027? A forecast for the future of semiconductor 
  - [china] The reality of Nvidia's efforts to combat ``China smuggling'' of semiconductors... AI equipment worth 130 bill
  - [china] Hong Kong developers make contrarian bet on mainland China property market
  - [japan] Consumption tax reduction bill: National Komeito's support fails, and independents are encouraged
  - [china] Nvidia made secret deal with China to bypass US export controls
  - [china] Nvidia made secret China deal to circumvent US export controls: report
  - [china] Zylox-Tonbridge Medical Technology Co. Says Quanwei Yuan Resigns As CFO
  - [china] The Chinese Communist Party's fiscal policy for 2027 is "more proactive and effective fiscal policy," with the
  - [japan] Japan PM says 2-earner, 2-child family may get up to 280,000 yen annually
  - [china] UK Trade Secretary Reynolds Hints at China Trade Talks Next Year
  - [china] Yuan Cheng Cable's Consortium To Acquire 43.3% Stake In Zhongfu Carbon Fiber Core Cable Technology
  - [china] Bloomberg: EU plans to introduce tariffs and export controls to reduce dependence on China | International
  - [japan] Liberal Democratic Party Policy Research Council Chairman Kobayashi meets with Komei Secretary-General Nishida
  - [china] Jet engine maker CFM says China Southern has chosen LEAP engines for more than 60 Airbus aircraft
  - [china] Yuan bonds edge ahead of euro market to become second largest in world
  - [china] Yuan Borrowing Booms Even as Foreign Demand Wanes, BIS Says
  - [japan] 685A Share Price & One Yen Corporate Bond ETF Live Chart
  - [japan] Yakiniku, etc. “Shift to domestic production” due to weak yen
  - [japan] [October retail prices] A sandwich eaten out costs 898 yen in the wards of Tokyo, 113 yen higher than a year a
  - [taiwan] TSMC No. 1 in odd-lot transaction value on 1st day of new mechanism
  - [china] China Affirms Monetary, Fiscal Policy Stances at Key Meeting
  - [korea] Bernstein cuts price targets on Samsung, SK hynix, and CXMT shares
  - [china] China property shares soar after Politburo pledges support
  - [japan] Japan's FY LNG handling volume rises 3% on higher imports, external trade, JOGMEC says
  - [taiwan] Taoyuan Metro to upgrade mobile payments; expects rollout by March
  - [china] China pledges to modernise factories as US trade truce nears expiry
  - [korea] REG - Samsung Electronics Samsung Elec - SMSD - Response to Inquiry Disclosure Request(Undetermi.)
  - [china] Table: Yuan Jen Enterprises Nov Rev NT$652.9M Vs NT$619.2M
  - [taiwan] Taiex posts 4th steepest daily fall amid U.S. chip export concerns
  - [japan] Yen market: Small price movements “Government/Bank of Japan intervention warning, buying and selling mix”
  - [china] China property stocks jump as Politburo pledges support for housing, capital markets
  - [korea] Pension insurance published interest rate lower than base interest rate
  - [korea] Starknet: Upbit Opens STRK/KRW Spot Trading - By 07 Dec 2026
  - [japan] Consumption tax reduction bill agreed upon on the 9th question-and-answer session, House of Councilors Liberal
  - [taiwan] Cathay Pacific: Taiwan has the conditions to raise interest rates by the end of the year and economic growth r
  - [china] EU to Launch Tariff, Export Curb Plan to Break China Dependence
  - [china] China will accelerate the transformation of its economic structure and move toward aggressive fiscal policy ne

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
      "published_utc": "2026-12-07T22:34:20+00:00",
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

