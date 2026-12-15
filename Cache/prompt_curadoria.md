atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-15T00:22:42.891660+00:00
Total: 3000 manchetes

  🇯🇵 Japão          941
  🇨🇳 China          916
  🇹🇼 Taiwan         300
  🇰🇷 Coreia do Sul  843

## O que já está no feed (não repita)

  - [korea] Samsung E&A Co Wins 2.57 Trillion Won Construction Contract From Samsung Electronics For Pyeongtaek Chip Plant
  - [korea] Import prices fall sharply in Nov. on lower oil prices
  - [china] Sumitomo Metal to Form Chip-Making Materials JV With Chinese Companies
  - [taiwan] Semiconductor Supply Chain Reshaping: Precision Logistics Is Key to Resilience
  - [japan] Tankan (Dec.): Comprehensive Data Set
  - [china] China Unveils Major Tax Reform Plan in Move to Spur Consumption
  - [china] Turk Telekom expands club loan with yuan tranche
  - [china] China-Based JV Company to Manufacture Bonded SiC Substrates, Primarily for Chinese Market
  - [taiwan] Good Morning World》The world welcomes super central banks at the end of the year, Zhou Ying, Europe and Japan 
  - [taiwan] Analysis: Taiwan's AI supply chain faces a delayed reckoning as US chip controls test demand resilience
  - [china] The central bank will launch a 500 billion yuan buyout reverse repurchase operation
  - [korea] South Korea's November Import Prices Fall 4.1% for Second Month as Oil Plunges
  - [korea] SK Hynix to build semiconductor facility in Japan, Nikkei reports
  - [japan] Will the Bank of Japan become a central bank that can raise or lower interest rates? Investment in fiduciary c
  - [korea] South Korea's SK Hynix to build first-ever Japan chip fab
  - [japan] Japan-Italy Summit: Strong concerns expressed regarding preferential treatment for EVs?
  - [japan] Dollar climbs to kick off key week marked by Europe, UK, and Japan rate decisions
  - [china] Why "nuclear" and "America" ​​were not mentioned at the China-North Korea summit meeting, and the contents of 
  - [japan] Nomura HD President ``Rising interest rates give opportunities to bonds'', focusing on workplaces such as empl
  - [japan] How will the market move in 2027? Is the long-term interest rate of 3% predicted by three experts the new norm
  - [japan] How will the market move in 2027? Six experts make bold predictions for the Nikkei average stock price and exc
  - [korea] SK Hynix Plans To Build Its First Japan Chip Plant - Nikkei
  - [japan] 66% of children's SNS use should be regulated based on age, NHK poll
  - [japan] Consumption tax cut: Opportunity to switch to price tags: Office furniture majors take advantage of electronic
  - [japan] Food consumption tax reduction: focus on smooth implementation and policy effects
  - [japan] Yen's 160 Level May No Longer Be Line in the Sand for Intervention — Market Talk
  - [japan] How Japan's Takaichi outmaneuvered opposition to win key tax cut
  - [korea] SK hynix Stocks Climb 2.23% as Bargain Hunters Return to Korean Memory
  - [china] 500 billion yuan + 400 billion yuan! The central bank announced that it will launch reverse repurchase operati
  - [korea] REG - Leverage Shares PLC Leverage - 3x HNX3 $ Leverage - 3x HNX3 £ - Notice of Adjourned Meeting - 3x SK Hyni
  - [china] Chinese Offshore Yuan Falls to Three-Week Low Amid Dollar Rally
  - [korea] Samsung weighs $227 mn investment in S.Korean AI chip unicorn Rebellions
  - [china] Shenzhen Investment Says It Intends To Participate In Equity Investment Deal Involving Independent Third Party
  - [china] China Vows to Raise Fiscal Spending in 2027 to Support Growth
  - [japan] Panasonic: BSO shifts toward integrated, AI-enabled solutions, targeting JPY 500 billion+ AOP by FY 2033
  - [china] China Pledges Bigger Fiscal Spending in 2027 to Backstop Growth
  - [china] China Wan Tong Yuan (Holdings) Says No Progress In JV Company's Application For Cemetery JV Project Approvals
  - [china] 500 billion yuan + 400 billion yuan, the central bank announced that it will operate tomorrow!
  - [china] China’s new yuan loans rebound more than expected on policy support
  - [china] China could restrict rare earth exports if US passes new chip controls: analyst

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
      "published_utc": "2026-12-15T00:22:43+00:00",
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

