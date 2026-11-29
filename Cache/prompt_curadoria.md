atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-11-29T04:52:47.098895+00:00
Total: 3000 manchetes

  🇯🇵 Japão          965
  🇨🇳 China          959
  🇹🇼 Taiwan         345
  🇰🇷 Coreia do Sul  731

## O que já está no feed (não repita)

  - [korea] Samsung Electronics plans to unveil first humanoid robot in January - Reuters
  - [japan] Consumption tax reduction related bill Ruling party seeks cooperation in enacting bill Opposition parties are 
  - [korea] Samsung Electronics prepares to launch its first humanoid robot
  - [korea] Samsung Electronics gears up for debut of its first humanoid robot
  - [japan] Japan's EV subsidy program runs dry, leaving dealers and drivers in lurch
  - [japan] Semiconductor design firm Arm's licensing revenue has increased by 50%; AI demand is "not slowing down at all"
  - [japan] [Serious Battle] Open AI vs. Apple, litigation battle over illegal use of confidential information and employm
  - [korea] Hyundai E&C offers 10-year rental housing in Uijeongbu
  - [japan] ``Population doesn't lie'', so we can survive by ``converting real estate into a trading company'' instead of 
  - [japan] The Bank of Japan meeting will be held from December 17th to 18th, and due to the previous interest rate hike,
  - [china] Although he received a great response by revealing the ``47 million unemployed'' who had disappeared from Chin
  - [japan] How did a small village with a population of only 110 become a "coveted luxury residential area"? "Unexpected 
  - [taiwan] KMT incumbent Chang San-cheng wins 2nd term as Taoyuan mayor (update)
  - [taiwan] KMT incumbent Chang declares reelection win in Taoyuan mayoral race
  - [china] Monthly report on total retail sales of consumer goods
  - [china] Consumer Price Index Monthly Report
  - [taiwan] Nvidia's Southeast Asia shipment freeze tests Taiwan's AI-server manufacturing hedge
  - [japan] Nissan Motor Co., Ltd. Stock 12‑Month Price Target Raised to JPY 363.21, Implies 40% Upside
  - [china] China’s import logistics demand falls 0.6% in January-October
  - [korea] Mr. A put 50 million won into a one-year term deposit with an annual interest rate of 3%. Six months..
  - [china] China Import Logistics Fell 0.6% in January-October, Xinhua Says
  - [japan] Bank of Japan will postpone interest rate hike in December due to falling stock prices Focus on Governor Ueda'
  - [china] Can this Chinese region turn longer weekends into faster economic growth?
  - [japan] Japan to tighten anime and game support under fund to boost its soft power
  - [japan] When the Bank of Japan raises policy interest rates, loan interest rates also rise, suppressing consumption an
  - [china] DeepSeek is China’s latest developer to worry about losing control of AI
  - [japan] 2026 Japanese Stock Summary and 2027 Outlook: Next steps influenced by “Bank of Japan interest rate hike” and 
  - [korea] SK hynix Speeds Up Share Buybacks After Sharp Stock Drop, Raising Daily Buy Orders to 700,000 Shares
  - [china] Bloomberg: Nvidia's chips found in data center in China | NHK WORLD-JAPAN News
  - [japan] Japan to scrutinize anime, game funding as budget requests surge
  - [japan] What is the "unexpected asset" that a former Bank of Japan investment professional is currently paying attenti
  - [japan] Why did “Kappa Sushi” fall into the red?
  - [korea] Samsung revamps chip division to sharpen its AI edge
  - [japan] Tokyo leads world in office rent, price growth as employers vie for prime space
  - [taiwan] Semiconductor competition between Taiwan and South Korea extends to the advanced packaging field! Samsung, TSM
  - [japan] Behind the Tamahome fraudulent billing issue is a "blind spot" in insurance industry regulation, and there is 
  - [japan] 505 yen lunch box excluding tax: ``505 yen if you take it home, 550 yen if you eat it inside'' Unable to shake
  - [japan] The consumer price index (excluding fresh food) in Tokyo's wards increased by 2.9%, expanding due to the end o
  - [china] Lithium Price Outlook as Sellers Target 80,000 Yuan After Failed Recovery
  - [japan] The cost was surprisingly high... The true nature of the "ominous dissonance" between the Liberal Democratic P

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
      "published_utc": "2026-11-29T04:52:47+00:00",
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

