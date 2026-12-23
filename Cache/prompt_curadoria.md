atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-23T11:12:49.701022+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1078
  🇨🇳 China          902
  🇹🇼 Taiwan         313
  🇰🇷 Coreia do Sul  707

## O que já está no feed (não repita)

  - [korea] Korea’s EA Asset Management to acquire real estate specialist Metheus Asset Management
  - [korea] (LEAD) BOK says it will explain position throughout relocation process
  - [china] Major chip equipment makers face revenue risks from tighter U.S. restrictions on China
  - [china] Major chip-gear makers facing revenue risks from tighter US curbs on China
  - [china] Shenzhen Injoinic Technology To Obtain 65% Stake In Semiconductor Company
  - [china] China Imposes Record Fines on Japan Firms Over Mineral Exports
  - [china] China Petroleum Engineering Jan-Nov New Contracts Totalled 130.0 Billion Yuan
  - [china] Trump warns China chip export bill could spark trade war - report
  - [china] China Mulls Rare Earth Curbs Over US Chip Bill, Reuters Says
  - [japan] Japan eyes record $938 billion budget, limits borrowing on strong tax revenue
  - [japan] [Wentz & Fujimoto's portfolio - Thorough analysis! ] Has the “seed” of money become a “bud” in 2026? / 4 NISA 
  - [china] Weekly Recap: Applied Materials reports record revenue and shares fall on China export threat
  - [china] Weekly Recap: AMD faces China export ban proposal and expects quarterly AI growth in 2027
  - [china] Hua Hong Grace Semiconductor To Inject 7.5 Billion Yuan Into Units
  - [japan] Yomiuri: Japan Raises 2030 Overseas Infrastructure Order Target to 50 Trillion Yen
  - [china] China mulls broader restrictions on rare earth exports: sources
  - [china] Exclusive-China weighs broader rare earth export curbs in showdown over US chip bill, sources say
  - [china] China fines two Japanese companies 12.5 billion yen for unauthorized export of gallium
  - [korea] DGrid AI: Bithumb lists DGAI for spot trading in Korean won - 23 Dec 2026
  - [japan] Next fiscal year's budget proposal is 151.7 trillion yen, an increase of nearly 30 trillion yen from the begin
  - [taiwan] The market is optimistic that gold prices will regain lost ground in 2027, with inflation and interest rate hi
  - [china] China weighs rare earth export ban in retaliation for U.S. chip bill - report
  - [china] Trump Says Bill Restricting Chip Exports to China Will Likely Cause Trade War— WSJ
  - [china] Table: King Yuan Electronics 3Q Net Profit NT$2.64B Vs NT$2.30B
  - [china] Table: King Yuan Electronics 2Q Net Profit NT$2.49B Vs NT$2.18B
  - [china] China mulls broader export restrictions on rare earths amid impasse over US chip bill: sources
  - [korea] “Seoul Home Prices Plunge 11% When Rates Rise by 0.75 Percentage Points”
  - [korea] “When interest rates rise by 0.75%, Seoul housing prices drop by 11%.”
  - [japan] FY2027 budget proposal: Total 151.7 trillion yen, largest ever, expected to significantly increase tax revenue
  - [japan] Japan sees 1.4% economic growth in FY 2027 on tax cut boost
  - [korea] 70 former members of the Monetary Policy Committee also oppose the relocation of the Bank of Korea to Sejong… 
  - [china] China fines Japanese rare-earth companies over export violations
  - [japan] Everyone shares the idea of ​​continuing to raise interest rates. Minutes of the October meeting of the Bank o
  - [japan] Stock prices fall Sell orders centered on semiconductor-related stocks
  - [china] China to fine Japanese rare-earth companies over export violations
  - [japan] Total budget for FY2017, record high of 151 trillion yen, government bond issuance of 39 trillion yen, tax rev
  - [korea] South Korea shares end higher after Trump comments on chip export bill
  - [korea] The Bank of Korea said, “Increasing the base interest rate by 0.75% will have the effect of reducing apartment
  - [korea] The Bank of Korea said, “If the interest rate is raised by 0.75% point, housing prices in the metropolitan are
  - [japan] Japan to keep long-term and super-long bond issuance steady in fiscal 2027, sources say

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
      "published_utc": "2026-12-23T11:12:49+00:00",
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

