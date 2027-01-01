atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2027-01-01T03:22:56.561074+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1047
  🇨🇳 China          980
  🇹🇼 Taiwan         297
  🇰🇷 Coreia do Sul  676

## O que já está no feed (não repita)

  - [korea] AI drives South Korea's exports to exceed US$1 trillion for the first time in 2026, estimated to rank fourth i
  - [korea] Korea's monthly exports hit $141.3b in December on record chip sales
  - [korea] South Korea's Exports Hit Record in 2026 on Chip Boom — WSJ
  - [korea] South Korea's consumer price inflation rate rises 2.7%, the highest level in three years...Oil prices rise due
  - [korea] South Korea exports post best year in more than half a century on AI boom
  - [korea] South Korea's Exports Hit Record $1.193 Trillion in 2026 on Chip Boom
  - [korea] S. Korea's monthly exports hit US$141.3 bln in Dec. on record chip sales
  - [korea] South Korea trade surplus hits record high in Dec on strong exports
  - [korea] South Korea December exports +103.3% y/y, beats forecasts
  - [korea] Key facts: Apple reportedly agreed to pay Samsung about 30% more for memory chips; neither company publicly co
  - [korea] Key facts: SK hynix starts HBM4E mass production; plans $6.9 billion ASML spend in 2 years
  - [japan] BREAKING NEWS: Japan PM renews pledge to fight inflation in 2027 with consumption tax cut
  - [china] India is happy to manufacture for the West – but it won’t cut China out
  - [japan] Yen closes 2026 at 40-year-end low against dollar, but not weakest major currency
  - [japan] Yen ends 2026 at 40-year-end low against dollar, but not weakest major currency
  - [japan] Takaichi's reelection bid tested by inflation, local elections, scandals
  - [china] China passes financial sector law to tighten oversight, protect investors
  - [japan] QUICK SPARK: Japan Opens Door to 9 Tema ETFs Covering Semiconductors, AI, Next-Gen Tech
  - [china] China's response to export controls is a 'wild card,' but AI demand is unchanged: Ives
  - [taiwan] What keeps Taiwan's AI supply chain growing over 50% through Nvidia's transition?
  - [china] Alibaba’s Chip Unit Targets Telecom Sales Ahead of Listing
  - [japan] Prime Minister Takaichi’s New Year’s impressions: “The first year of responsible and proactive fiscal policy”
  - [japan] Prime Minister Takaichi's New Year's comments: ``The first year of responsible and proactive fiscal policy''..
  - [china] ‘Immediate squeeze’: why China is exposed to the impact of new US copper tariffs
  - [china] Chinese premier chairs State Council executive meeting
  - [china] China strips Politburo member under investigation of parliamentary post
  - [china] China's AI Dreams Hit Foreign-Equipment Wall and a Spare-Part Crisis as US Export Curbs Loom: Report
  - [korea] Micron, SK Hynix in focus as report says DRAM contract prices flatlined in December
  - [korea] Apple Reportedly Agrees to Pay Samsung 30% More for Memory Chips
  - [china] What horses, rubber and engineers taught China about supply chains
  - [japan] Yen Weakness Keeps Expectations of Possible BOJ Intervention Alive — Market Talk
  - [china] China's chipmakers remain reliant on foreign equipment as US export curbs loom: report
  - [taiwan] Zhibang was confirmed not to be subject to US export controls, thanking Taiwan and the US for their help in cl
  - [japan] Yomiuri: Skylark CEO Warns Japan's Consumption Tax Cut Could Spark a Restaurant Survival Race
  - [china] Facing US tariff threats, Beijing and Ottawa deepen trade truce through 2028
  - [taiwan] The Ministry of Economic Affairs has added exclusive product numbers for drone components to improve the accur
  - [taiwan] REG - Hon Hai Prec.Ind.Co - Subsidiary acquires real estate use rights assets
  - [china] The central bank launched 993.5 billion yuan in overnight reverse repurchase, and the New Year's Eve funds end
  - [china] The People's Bank of China's net investment in reverse repurchase was 782 billion yuan on the day, and its net
  - [japan] Yomiuri: Daiwa Securities Group to Raise Online Securities-backed Loan Cap to 1 Billion Yen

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
      "published_utc": "2027-01-01T03:22:56+00:00",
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

