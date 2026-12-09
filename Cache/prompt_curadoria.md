atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-09T18:22:45.189993+00:00
Total: 3000 manchetes

  🇯🇵 Japão          914
  🇨🇳 China          924
  🇹🇼 Taiwan         310
  🇰🇷 Coreia do Sul  852

## O que já está no feed (não repita)

  - [china] US STATE DEPT'S RUBIO Q&A: SHOULDN'T SURPRISE ANYONE THAT CHINA AND OTHER COUNTRIES WANT ACCESS TO MOST ADVANC
  - [japan] US keeps defense spending pressure on Japan, eyeing China's rise
  - [china] US STATE DEPT'S RUBIO Q&A: TO KNOW A LOT MORE SOON ABOUT NVIDIA CHIP LEAKAGE TO CHINA; INVESTIGATIONS UNDER WA
  - [china] US STATE DEPT'S RUBIO Q&A: NEED TO ENFORCE EXPORT CONTROL LAWS SO CHINA CAN'T 'UNFAIRLY' PULL AHEAD IN ARTIFIC
  - [korea] Korea's two state-run banks IBK, KDB plan merger of life insurance subsidiaries
  - [korea] RBC Capital maintains SK hynix at Outperform, keeps price target at $200
  - [china] Europe Readies 'Kill Switch' to Counter Chinese Imports — WSJ
  - [china] ASML Says US Chip Curbs Could Backfire by Helping China
  - [china] RERE: FY 2026 revenue outlook nears CNY 27 billion as international growth and returns advance
  - [china] Megaspeed Denies Authorizing Chinese Executive to Divert Nvidia Chips to China — WSJ
  - [china] 'Draconian' U.S. Rules Aimed at Choking Chinese AI Hit Chip Equipment Stocks — WSJ
  - [korea] The outlook for the US Federal Reserve's interest rate hike in December is favorable... The impact of the dome
  - [china] EU Chiefs Plan to Meet China’s Xi at G20 as Trade Tensions Grow
  - [korea] Battery manufacturer LG Energy Solution resumes operations at all factories after cyber attack
  - [japan] Yen Falls Amid Global Central Bank Rate Tightening Risks
  - [china] EU Proposes Emergency 'Kill Switch' Cutoff to Counter Chinese Imports — WSJ
  - [japan] Support payments based on income will be adjusted so that the fiscal burden is 2 for the national government a
  - [japan] Japan govt. mulls defense funding without tax hike for now
  - [japan] Yen Falls Against Majors
  - [taiwan] Taiwan exports extend record growth streak to 37 months, top US$800 billion
  - [japan] Yomiuri: Team from Japan's Ruling Party to Urge Roadmap for Tokenizing JGBs
  - [japan] Japan's Security Debate: Defense Budget, Non-Nuclear Policy in Focus - Today's Close-Up | NHK WORLD-JAPAN
  - [japan] Yen Weakens as Fed Decision Looms, Raising Intervention Risk
  - [japan] Yomiuri: Japan's Defense Ministry Seeks 9.5 Billion Yen to Support Industry
  - [china] China and Hong Kong stocks fall as optimism about measures and inflation declines
  - [china] Producer inflation in China decreases in November with falling oil prices and weak demand
  - [japan] Finance Minister Katayama: “Maximum amount to be paid to approximately 14 million people” when pre-introductio
  - [japan] Domestic Demand For Japanese Bonds Could Rise, Lifting Yen — Market Talk
  - [china] Sanhe Tongfei Refrigeration Plans To Invest About 650 Million Yuan In Project
  - [japan] Japanese Yen Falls Ahead of Fed Decision — Market Talk
  - [china] Beijing Capital Development Plans Bond Issuance
  - [korea] Citi predicts the Bank of Korea's base interest rate to be 3.50% next year... “Maintain until the end of the y
  - [china] China/Hong Kong stock market closes = decline due to decline in policy expectations, weak price statistics als
  - [taiwan] Taiwan November exports surge again but miss market forecast
  - [japan] Yen price declines due to expectations that interest rate hikes will accelerate in the US
  - [china] Gotion High Tech Says Unit Plans To Raise Up To 6.3 Billion Yuan Via Capital Increase, Introduction Of Strateg
  - [china] China Inflation Edges Down; Factory Gate Inflation Eases On Commodity Prices
  - [china] China producer price index registers drop after four months
  - [japan] Asian currencies mixed as kiwi extends gains after RBNZ hike; yen weakens By Investing.com
  - [korea] Samsung Electronics Targets AI Infrastructure Lead With 19 Trillion-Won Modexus Deal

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
      "published_utc": "2026-12-09T18:22:45+00:00",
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

