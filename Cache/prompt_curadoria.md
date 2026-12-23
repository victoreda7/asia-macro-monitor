atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-23T14:32:51.748025+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1071
  🇨🇳 China          908
  🇹🇼 Taiwan         321
  🇰🇷 Coreia do Sul  700

## O que já está no feed (não repita)

  - [japan] Extraordinary Diet session adjourned; consumption tax reduction law, quota reduction law, etc. passed; ministe
  - [japan] Next fiscal year economic growth rate expected to be around +1.4% in real terms Consumption tax reduction effe
  - [korea] 174 public institutions in South Korea will be relocated to local central bank employees take to the streets t
  - [japan] Outline of second supplementary budget bill revealed: gasoline price support and cyber countermeasures
  - [japan] The total budget bill for next year is expected to be around 151.7 trillion yen, the highest ever.The newly es
  - [china] Rare-Earth Stocks Rally as China Weighs Retaliation Over U.S. Chip Curbs
  - [korea] Micron, SanDisk and SK Hynix Stocks: Why Memory Chips Are Back in Focus
  - [china] China fines two Japanese firms over gallium exports
  - [china] Reuters: China considers expanding rare earth export controls in retaliation for US chip bill | International
  - [japan] Rustomjee developer Keystone Realtors joins hands with Japan's Marubeni to explore real estate investments
  - [taiwan] Qnity Electronics To Acquire Taiwan Campus For $38 Mln To Expand AI Chip Capacity
  - [korea] S.Korea to relocate BOK from Seoul despite strike threat; KIC to move closer to NPS
  - [taiwan] Qnity Enters Agreement To Acquire Taiwan Campus To Meet AI Demand For Advanced Chips And Advanced Packaging
  - [taiwan] TSMC to issue NT$6.9 billion in green bonds
  - [japan] Japan's draft FY 2027 budget to total record-high 151.7 tril. yen: Takaichi
  - [taiwan] Qnity Electronics to Invest $38 Million in Taiwan Semiconductor Expansion
  - [taiwan] Qnity Electronics invests $38M to expand semiconductor manufacturing and R&D in Taiwan
  - [taiwan] Qnity to acquire Taiwan campus for $38M to expand chip capacity
  - [taiwan] Qnity Electronics: $38M Strategic Investment to Expand Co's Advanced Semiconductor Manufacturing and R&D Capab
  - [taiwan] Qnity Enters Agreement To Acquire Taiwan Campus To Meet Accelerating AI Demand For Advanced Chips And Advanced
  - [korea] BOK union marches toward presidential office after head-shaving protest
  - [taiwan] AI drives 33rd consecutive month of industrial production growth
  - [china] MP, USAR, CRML Rise As China Reportedly Weighs Broader Rare-Earth Curbs Over US Chip Bill, Including Possible 
  - [china] Bessent Signals Higher Limits on Nvidia H200 Exports to China
  - [china] AM Markets: China weighs chip curbs, Trump reviews bill, and more
  - [china] Major chip-gear makers facing revenue risks from tighter US curbs on China
  - [china] Nvidia and AMD Lead Chip Stocks Sell-Off as Congress Targets China Chip Exports
  - [korea] Korea’s EA Asset Management to acquire real estate specialist Metheus Asset Management
  - [korea] South Korean plan to move central bank out of Seoul sparks union protest
  - [china] FACTBOX Major chip-gear makers facing revenue risks from tighter US curbs on China
  - [korea] (LEAD) BOK says it will explain position throughout relocation process
  - [china] Major chip equipment makers face revenue risks from tighter U.S. restrictions on China
  - [japan] Prime Minister Takaichi held a press conference regarding the closing of the 222nd extraordinary Diet session,
  - [china] Shenzhen Injoinic Technology To Obtain 65% Stake In Semiconductor Company
  - [china] China Imposes Record Fines on Japan Firms Over Mineral Exports
  - [china] China Petroleum Engineering Jan-Nov New Contracts Totalled 130.0 Billion Yuan
  - [china] Trump warns China chip export bill could spark trade war - report
  - [china] China Mulls Rare Earth Curbs Over US Chip Bill, Reuters Says
  - [japan] Japan eyes record $938 billion budget, limits borrowing on strong tax revenue
  - [japan] [Wentz & Fujimoto's portfolio - Thorough analysis! ] Has the “seed” of money become a “bud” in 2026? / 4 NISA 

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
      "published_utc": "2026-12-23T14:32:52+00:00",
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

