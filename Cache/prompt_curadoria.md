atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-17T09:02:40.510690+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1005
  🇨🇳 China          891
  🇹🇼 Taiwan         305
  🇰🇷 Coreia do Sul  799

## O que já está no feed (não repita)

  - [korea] GenLayer: Bithumb opens GEN/KRW spot trading - 17 Dec 2026
  - [taiwan] Taiwan's Central Bank Raises Rates for First Time in Over Two Years
  - [taiwan] Taiwan central bank raises rates to 2.125% for first time since 2024
  - [korea] BOK union threatens general strike over proposed relocation to Sejong; incumbent, ex-BOK chiefs cry foul
  - [taiwan] Taiwan hikes benchmark interest rate, as expected
  - [taiwan] Yongqing Housing Survey: Some banks are planning to raise interest rates after the central bank meeting. House
  - [japan] [Tokyo Foreign Exchange] Dollar, low 162 yen level = small movement in the final stage as we wait for the Bank
  - [china] China tech shares inch higher on chip hopes; broader market flat
  - [japan] Bank of Japan likely to raise interest rates for the first time in three months Expert: ``Interest rate hikes 
  - [china] Bitcoin recovers $45,000 as tech stocks rise amid US-China chip optimism
  - [china] Bitcoin reclaims $45K as tech stocks rally on US-China chip optimism
  - [japan] Bank of Japan monetary policy meeting begins; final decision on whether to raise interest rates for the third 
  - [taiwan] Hitachi And Toshiba Sign An Additional Contract For 12 High-Speed Trainsets For Taiwan At Approximately 124 Bi
  - [japan] [October retail prices] The cost of a single car wash in Tokyo's wards is 1,651 yen, the highest among the 47 
  - [china] Key facts: NVIDIA suspends some China shipments; Run:ai review annulled; shareholders sue
  - [korea] Roughly One in Three Units at Raemian One Bailey, a ‘Symbol of Gangnam Home Prices,’ Is Listed for Sale
  - [taiwan] U.S. lifts import restrictions on Taiwan-made Giant bicycles
  - [japan] Japan futures hit fresh 15-year high as oil rises, yen weakens
  - [korea] SK Hynix joins TSMC, ASML push for 12-inch EUV masks
  - [china] Beijing confirms further extension of US-China trade truce
  - [korea] SK Hynix Unveils Next-Generation HBM STCO Platform Linking Devices To AI Systems
  - [china] Trump tells Reuters he is open to AI safeguards if China agrees; trade truce uncertain
  - [japan] Bank of Japan December Tankan Business conditions DI worsens in Kagawa, improves in Shikoku (KSB Seto Inland S
  - [japan] Bank of Japan raises policy rate to 1.5%, suppressing prices, highest level in 31 years (Kyodo News)
  - [korea] “More serious than interest rate intervention”… Controversy over the independence of the Bank of Korea sparked
  - [japan] Agreed on financial burden of support based on income: “2/3 national and 1/3 local”
  - [japan] Developments in Real Exports and Real Imports
  - [japan] Stronger Japan Inflation Likely to Cement BOJ Rate-Hike View — Market Talk
  - [japan] Rising Inflation Pressures in Japan Point to Rate Hike — Market Talk
  - [japan] Bank of Japan's additional interest rate hike, long-term interest rates may rise again - Chairman of the Japan
  - [taiwan] Why is TSMC stock surging today?
  - [japan] Explainer-Japan’s yen intervention dilemma: When to act, and will it work?
  - [japan] Government presents 14 areas of special account budget proposal, investment quota recommended by Prime Ministe
  - [japan] Bank of Japan to raise interest rates to 1.5% for the first time in 37 years (Jiji Press)
  - [taiwan] Government Yuan: Taiwan and the United States maintain close communication on export controls and continue to 
  - [china] State Dept. cable revealed "systemic, industrial-scale diversion" of Nvidia chips to China - CBS News
  - [korea] Bank of Korea staff protest possible relocation, union threatens walkout
  - [korea] Kospi Rises for Second Consecutive Session; Chip, Bank Stocks Advance
  - [japan] Noritake Co Ltd - To Buy Back Up To 4% Of Shares Worth 5 Billion Yen
  - [japan] [Tokyo Foreign Exchange] Dollar, low 162 yen level = small movement ahead of Bank of Japan results announcemen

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
      "published_utc": "2026-12-17T09:02:40+00:00",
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

