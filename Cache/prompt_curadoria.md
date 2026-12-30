atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-30T00:22:51.427294+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1074
  🇨🇳 China          983
  🇹🇼 Taiwan         285
  🇰🇷 Coreia do Sul  658

## O que já está no feed (não repita)

  - [korea] South Korea's Solid Export Growth Likely Continued in December, Poll Shows — Market Talk
  - [japan] "Looking for a new home with two women and a cat" The contents of the "ideal home" they acquired by renovating
  - [korea] Key facts: SK hynix reports 104.6T won revenue, 83.3T won profit; starts HBM4E production
  - [china] Soybeans rally as Chinese demand eases fears of trade tensions
  - [japan] The Bank of Japan’s “mysterious theory” of accelerating interest rate hikes even though the real GDP growth ra
  - [china] To protect liquidity during the New Year, the central bank launched a 200 billion yuan seven-day reverse repur
  - [korea] Kiwoom Securities: “Earnings at Emart’s Key Subsidiaries Expected to Rebound”... Price Target Raised
  - [china] ‘Muddled middle’: the US AI chip dilemma – restrict China’s rise or keep selling to it?
  - [japan] Japanese paper industry fears steel sector's fate as China imports surge
  - [korea] SK hynix Stock: HBM4E Production Starts Early After an 80% Margin Quarter
  - [japan] In November, the Bank of Japan announced that there were 154,200 individual deposit accounts with 100 million 
  - [japan] The reason why the interest rate market is quiet despite the expansion of the national debt...The déjà vu-like
  - [japan] Why is the food consumption tax set at 1% instead of "zero"? Behind the scenes of Prime Minister Takaichi's ha
  - [taiwan] TSMC Stock: Reported 10% Price Hike Comes With Factories 97% Full
  - [korea] CXMT’s five-year market impact on Samsung, SK Hynix and Micron
  - [japan] Japan's paper industry fears repeat of steel crisis as China imports surge
  - [japan] In November, the Bank of Japan announced that there were 154,200 individual savings accounts with 100 million 
  - [japan] Japan business leaders more bullish on economic growth than 3 months ago: poll
  - [japan] Japan business leaders more bullish on economic growth than 6 months ago: poll
  - [china] Soybeans rally as Chinese demand tempers fears of trade tensions
  - [china] China to Subsidize New Electric Cars and Pickups to Boost Sales
  - [china] China makes progress in recording, review of fiscal and budgetary matters
  - [china] China's budgetary spending on health tops 10 trillion yuan in 2021-2025
  - [china] China Feihe Says Subsidiary Subscribes Citic Bank Wealth Management Product For RMB500 Million
  - [taiwan] Trump’s remarks raise concerns in Taiwan over US policy shift
  - [korea] Korea's ‘anti-stock price suppression’ law to cover subsidiaries, sub-subsidiaries to prevent loopholes
  - [taiwan] Taiwan customs seeks foster families for 9 Labrador puppies
  - [china] Soybeans steady as Chinese demand tempers fears of trade tensions
  - [taiwan] Taiwan Warns Trump That America's AI Ambitions Need Its Chips
  - [china] The central bank issued both long and short tools to protect funds and stabilize the new year.
  - [china] UK parliament to snub Chinese premier during visit
  - [japan] Interest rate hike? Is the yen weak? [Mr. Daisuke Karakama] | Business | Toyo Keizai Online
  - [korea] The 435 Trillion Won Battle in Nvidia’s Shadow: Samsung or SK Hynix?
  - [china] China manterá política de comércio de bens de consumo em 2027, diz órgão estatal de planejamento
  - [china] Chinese shipyards capture 94% of global car carrier orders as EV exports fuel dominance
  - [china] Chinese shipyards capture 94% of global car carrier orders amid EV export boom
  - [korea] SK Hynix Accelerates AI Memory Production With 20% Efficiency Gain
  - [china] Transuite.org Subsidiary Partners to Develop China EV Charging Stations, Targeting Up to 100,000 Chargers
  - [japan] Food prices to increase by March next year for about 3 times the number of items Will be brought forward befor
  - [taiwan] REG - Hon Hai Prec.Ind.Co - Subsidiary obtaining Shares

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
      "published_utc": "2026-12-30T00:22:52+00:00",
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

