atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-17T05:52:46.373389+00:00
Total: 3000 manchetes

  🇯🇵 Japão          994
  🇨🇳 China          910
  🇹🇼 Taiwan         305
  🇰🇷 Coreia do Sul  791

## O que já está no feed (não repita)

  - [japan] BOJ Board Votes in Focus for Clues on Government's Policy Stance — Market Talk
  - [japan] Bank of Japan holds decision meeting, likely to raise policy interest rate to around 1.5%; final decision to b
  - [china] U.S., China Likely to Extend Trade Truce Soon — Market Talk
  - [china] Chinese companies hunt for access to AI chips in cat-and-mouse game with US
  - [korea] Samsung to expand Texas chip investment to $133 billion, add three more plants
  - [japan] Expert analyzes the possibility of the Bank of Japan's "interest rate hike": "The timing and prices are influe
  - [china] China tech shares inch higher on chip hopes; broader market flat
  - [japan] Japan's crude import price hits yen record at $125.73 a barrel
  - [taiwan] TSMC plans US$22.6 billion 2nm chip fab in Texas
  - [taiwan] TSMC Shares Climb After $22.6 Billion Investment Plan in Texas
  - [taiwan] TSMC Shares Climb After $22.6 Bln Investment Plan in Texas
  - [china] NVDA Stock Rises Overnight: Scott Bessent Signals Potential China Chip Export Flexibility As New Generations E
  - [china] PBOC Fixes Yuan Stronger Than Estimates, First Time Since March
  - [korea] Samsung to increase AI chips investment in Texas to $133 billion
  - [japan] Explainer-Japan’s yen intervention dilemma: When to act, and will it work?
  - [japan] Japan interest rates could climb above 2% next year, economists say
  - [china] China's yuan heads for 11th straight day of losses despite PBOC signal
  - [japan] Consumption tax reduction on food items will affect restaurants
  - [japan] Japan's FY 2027 new debt issuance seen around 40 trillion yen, Bloomberg reports
  - [korea] Why is Samsung Electronics stock rallying today?
  - [japan] Auction Result of 20-Year JGBs on December 17, 2026
  - [japan] [Tokyo Foreign Exchange] Dollar, low 162 yen level = small movement as we wait and see before the Bank of Japa
  - [japan] Bank of Japan monetary policy meeting likely to raise interest rates to around 1.5% (TV Asahi (ANN))
  - [china] Zoom CEO Eric Yuan sells nearly $2 million in company stock
  - [korea] Notcoin: Upbit schedules NOT spot trading against KRW and USDT - By 17 Dec 2026
  - [japan] Bank of Japan preview December: 25 bps rate hike on tap, outlook in focus
  - [japan] Bank of Japan Kochi Branch economic survey improves for 2 consecutive quarters [Kochi] (RKC Kochi Broadcasting
  - [japan] BOJ starting meeting to decide policy rate
  - [japan] Bank of Japan is expected to decide to raise interest rates three times a year for the first time in 37 years.
  - [taiwan] Real Estate Agent: Some banks are planning to raise mortgage interest rates after the central bank's Board of 
  - [japan] Japan futures hit fresh 15-year high as oil rises, yen weakens
  - [japan] Stock price rose by more than 1,500 yen at one point, buying orders centered on semiconductor-related stocks
  - [japan] Rising Japanese yields spur comeback in retail yen investment products
  - [japan] Bank of Japan Monetary Policy Meeting: Policy Rate Likely to Rise to Around 1.50% (TV Asahi Network (ANN))
  - [japan] Bank of Japan monetary policy meeting likely to raise policy rate to around 1.50% (TV Asahi (ANN))
  - [japan] Hedge Funds Boost Yen Shorts as Intervention Risks Mount
  - [china] On December 17, the central bank launched a 262.5 billion yuan overnight reverse repurchase operation.
  - [taiwan] TSMC Gains 3.5%; Foxconn Technology Up 1.9%
  - [china] The central bank launched a 262.5 billion yuan overnight reverse repurchase operation in the open market
  - [taiwan] Impact of "election interference" by Taiwanese Yakuza, China, and collusion of generated AI...Japan is not unr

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
      "published_utc": "2026-12-17T05:52:46+00:00",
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

