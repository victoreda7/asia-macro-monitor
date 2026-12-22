atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-22T10:12:52.461412+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1063
  🇨🇳 China          897
  🇹🇼 Taiwan         311
  🇰🇷 Coreia do Sul  729

## O que já está no feed (não repita)

  - [china] Exclusive-Intel wins major China AI chip commitments as Nvidia falters
  - [japan] Nissan Labour Union To Ask For Base Salary Increase Of 15,000 Yen Or More Per Month For 2027, Nikkei Says
  - [japan] Bank of Japan Likely to Raise Rate in March — Market Talk
  - [korea] Korea to cut industrial electricity rates outside Seoul as incentives to non-capital regions
  - [china] Wilmar International Appoints Kuok Meng Yuan As Deputy COO
  - [china] Chinese automakers gain market share in Europe ahead of import cap
  - [taiwan] Taiwan firms to comply with new U.S. chip export rules: Ministry
  - [japan] Yen market: Small price movements, cautious trading due to concerns about foreign exchange intervention
  - [china] The United States will pass the AI ​​chip export control bill. China’s Ministry of Commerce: Countermeasures w
  - [japan] Japan-Palau Summit Meeting: President of Palau “supports Japan’s decision on three security documents”
  - [japan] The Bank of Japan made the right decision to raise interest rates, and the overall impact will be neutral - Ke
  - [japan] The U.S. will pass the chip export control bill, Tokyo Vitron Technology and Nikon may be affected | Technolog
  - [taiwan] Taiwan's export orders in November reached a record level, with the fastest pace of growth on record, driven b
  - [taiwan] Taiwan November export orders hit record level at fastest pace on record from solid AI demand
  - [china] U.S. Congress passes bill to tighten regulations on semiconductor exports to China and other countries
  - [taiwan] Taiex ends down as U.S. House passes chip export control bill
  - [japan] The United States passes the chip export control bill and Japan worries about damaging the independent decisio
  - [china] Shanghai Pharmaceuticals Holding, Partners To Set Up Innovation Industry Investment Fund
  - [korea] Instead of Cutting Industrial Electricity Rates... Will Household Rates Be Adjusted?
  - [korea] “If the Bank of Korea lowers the reserve ratio, there are concerns about a decline in trust in monetary policy
  - [korea] Samsung, SK Hynix shares fall as US House passes China AI chip export controls
  - [japan] Japan Says US Chip Curbs Could Hurt Other Nations’ Sovereignty
  - [japan] Japan Says US Chip Curbs Could Hurt Others’ Sovereignty
  - [taiwan] Taiwan November export orders jump 79.4% year-on-year
  - [japan] Kurabo Industries Ltd. - To Buy Back Up To 5.0% Of Own Shares Worth 8.2 Billion Yen Before Market Open On Wedn
  - [korea] “Relocation of the Bank of Korea requires prior consultation and public discussion… Claims that monetary polic
  - [japan] Japanese Government Bonds Held by the Bank of Japan
  - [japan] JGB Monthly Newsletter (December 2026)
  - [china] Key facts: GSK gets EU Bexsero approval; names Keyuan for Shingrix; agrees to end potential China RSV tie
  - [china] Key facts: Intel's China chip orders pending; deposits may fund plants; Seeking Alpha keeps Buy
  - [china] Key facts: AMD revenue rises 45%, guides about $17 billion; Act could bar China chip sales
  - [china] Ibiden Says US Chip Demand Leaves No Room for Chinese Customers
  - [korea] Samsung Likely to Overtake SK Hynix as World's Largest HBM Vendor in 2027 — Market Talk
  - [japan] Oasis Active Value Two Launched Tender Offer For Fukuoka REIT Corp At 187,600 Yen Per Investment Unit, Filing 
  - [japan] Oasis Active Value Two - Launched Tender Offer For Comforia Residential REIT Inc For 99,600 Yen Per Investment
  - [china] China Slams US ‘Frenzy’ of Chip Curbs, Vows Countermeasures
  - [china] Reckitt cuts 2026 sales growth outlook as China trading weakens in Q4
  - [japan] Oasis Active Value Two Says Launched Tender Offer For Tokyu REIT Inc For 203,000 Yen Per Investment Unit
  - [china] Chinese Semiconductor Stocks Fall After U.S. House Passes New Chip-Export Restrictions
  - [china] Financial Times: China convenes chip manufacturers to assess the impact of the new US chip export control law 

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
      "published_utc": "2026-12-22T10:12:52+00:00",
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

