atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-17T02:52:43.972315+00:00
Total: 3000 manchetes

  🇯🇵 Japão          985
  🇨🇳 China          914
  🇹🇼 Taiwan         308
  🇰🇷 Coreia do Sul  793

## O que já está no feed (não repita)

  - [japan] Bank of Japan is expected to decide to raise interest rates three times a year for the first time in 37 years.
  - [taiwan] Real Estate Agent: Some banks are planning to raise mortgage interest rates after the central bank's Board of 
  - [japan] Japan futures hit fresh 15-year high as oil rises, yen weakens
  - [japan] Stock price rose by more than 1,500 yen at one point, buying orders centered on semiconductor-related stocks
  - [japan] Rising Japanese yields spur comeback in retail yen investment products
  - [japan] Bank of Japan monetary policy meeting likely to raise policy rate to around 1.50% (TV Asahi (ANN))
  - [china] On December 17, the central bank launched a 262.5 billion yuan overnight reverse repurchase operation.
  - [taiwan] TSMC Gains 3.5%; Foxconn Technology Up 1.9%
  - [china] The central bank launched a 262.5 billion yuan overnight reverse repurchase operation in the open market
  - [taiwan] Impact of "election interference" by Taiwanese Yakuza, China, and collusion of generated AI...Japan is not unr
  - [taiwan] TSMC confirms new $22.6 billion factory in Texas
  - [korea] Protest against reported BOK relocation
  - [china] CHINA PBOC CONDUCTS CNY262.5 BLN VIA O/N REVERSE REPO THURS
  - [korea] Samsung Electronics Expands U.S. Investment in Texas to 181 Trillion Won, Adds Three More Plants
  - [taiwan] TSMC confirma nova fábrica de US$ 22,6 bilhões no Texas
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7087 THURS VS 6.7061
  - [japan] Announcement of 2-year JGBs to Be Issued in January 2027
  - [japan] Japan MOF To Auction Y2.8T Of 2-Year Govt Bonds Dec 24
  - [china] China sets yuan midpoint firmer than expected for first time since March
  - [china] The central bank launched a 262.5 billion yuan overnight reverse repurchase operation with an operating intere
  - [korea] S. Korean economy growing at solid pace, while consumption slows: finance ministry
  - [korea] Samsung Electronics plans nearly $96b in additional US chip investment in Texas
  - [japan] Yen Consolidates as BOJ's Two-Day Meeting Kicks Off — Market Talk
  - [japan] [Tokyo Foreign Exchange] Dollar, low 162 yen level = flat pending the outcome of the Bank of Japan meeting (9:
  - [japan] Interest Rate (December 16 2026)
  - [japan] JGB Futures Fall, Tracking Declines in Treasurys — Market Talk
  - [china] Trump tells Reuters he is open to AI safeguards if China agrees; trade truce uncertain
  - [china] Lutnick, Commerce Department Deputies Presided Over Lax Enforcement of Flow of Chips to China, Sources Say — W
  - [china] Chinese companies hunt for access to AI chips in cat-and-mouse game with US
  - [japan] International Transactions in Securities (Weekly; based on reports from designated major investors)
  - [taiwan] Apple, AMD, Broadcom and Qualcomm cheer TSMC's 2nm Texas fab. Nvidia is missing
  - [china] China Leans on Novel Chip Designs to Outsmart US Tech Curbs
  - [taiwan] TSMC Announces Plan To Build And Operate An Advanced Semiconductor Fab In Texas
  - [china] China Says Trump Vowed to ‘Cooperate’ on Chips at Xi Dinner
  - [japan] Neither fiscal collapse nor national debt collapse...The "real risks" that await Prime Minister Takaichi's "re
  - [japan] Well, the Financial Services Agency will also see it as a problem... If the interest rate is 4%, the interest 
  - [japan] Kyocera President Sakushima talks about the path to doubling profit margins and improving ROE, and rebuilding 
  - [japan] The "28-year cliff" approaching, with daily sales on a "shrinking balance" and Tohan on an "expansion path", t
  - [korea] Samsung Stocks Rise 1.34% in Seoul as Chip Export Hopes Offset Heavy Foreign Selling
  - [japan] Bank of Japan holds monetary policy meeting, final decision on interest rate hike expected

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
      "published_utc": "2026-12-17T02:52:44+00:00",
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

