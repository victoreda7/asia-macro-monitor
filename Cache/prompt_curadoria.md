atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-13T23:39:31.962913+00:00
Total: 3000 manchetes

  🇯🇵 Japão          934
  🇨🇳 China          911
  🇹🇼 Taiwan         303
  🇰🇷 Coreia do Sul  852

## O que já está no feed (não repita)

  - [china] US and India should invest together to break China's grip on supply chains
  - [japan] Takaichi seeks to win over Trump on Japan's defense spending at G20
  - [taiwan] Good Morning World" Scholars believe that the central bank has a high chance of raising interest rates on the 
  - [china] Weekly Recap: November sales hit 13.8 billion yuan and Site P1 tender win
  - [china] Weekly Recap: Chairman released from detention and 470m yuan supply deal
  - [japan] BoJ Tankan Survey Due On Monday
  - [japan] Consumption tax reduction bill voted on today at plenary session, opposition parties protest as ``unprecedente
  - [japan] Housing and infrastructure crisis behind Spain's economic boom "shifting to the right"...People's dissatisfact
  - [japan] 〈Converting from LCD to AI semiconductors〉 Renesas to acquire Sharp Kameyama factory, steering toward expansio
  - [china] Congress advances AI chip-tracking legislation to combat smuggling into China
  - [china] Greer defends tighter U.S. chip export controls despite China’s retaliation threats
  - [china] US Won’t Bow to China Threats Over Chip Curbs, Trade Chief Says
  - [china] Funding rules tightened amid KMT’s China visit issue
  - [japan] Interest rates likely to rise, housing loan burden
  - [china] China releases a signal of monetary policy easing in 2027. The central bank is planning to cut interest rates 
  - [china] Good weekend! National Standing Committee, major deployment! The central bank and the Ministry of Finance, the
  - [japan] H.K. activist fund files 441 bil. yen suit against former Nidec executives
  - [korea] South Korea's Chief of Staff Lim to Front-Load 825 Trillion Won Budget in First Half
  - [korea] “Struggling Just to Stay Afloat, Let Alone Grow” ... Corporate Bond Issuance for Investment Hits 10-Year Low
  - [japan] Prime Minister Takaichi held a press conference regarding his attendance at the G20 Miami Summit, etc.
  - [japan] Japan, Ecuador move toward trade talks as Tokyo expands South American ties
  - [china] Pakistan seeks Africa-style zero-tariff with China; experts skeptical
  - [japan] BOJ and Japan banks race to catch up on tokenized deposits
  - [china] BOMESC Signs LNG Plant Modules Construction Contract With JGC Fluor Worth 1.2-1.7 Bln Yuan
  - [korea] Samsung weighs $226 million investment in AI chipmaker Rebellions - Yonhap
  - [korea] Samsung Electronics weighs investment in fabless firm Rebellions: sources
  - [china] China Details Fiscal Priorities, Sets Out to Clear Overdue Bills
  - [china] Iran war deepens energy crisis as U.S. claims China oil exports cut off
  - [japan] Bank of Japan is likely to raise interest rates to 1.5%; loan households in their 30s will have to pay an addi
  - [japan] What percentage is the ``10-year floating'' December bond for individuals? Long-term interest rates fall despi
  - [japan] [October retail prices] A bowl of tempura bowl eaten out is the highest in Yamagata City at 1,450 yen. Tokyo's
  - [china] David Sacks Warns Of 'Very High Chance' Of US-China Trade War In 2027 — 'People Are Sleeping'
  - [taiwan] Scholars believe that the central bank has a high chance of raising interest rates by half a percentage on the
  - [china] Canada seals India trade deal after China outreach, as Trump tariff threat looms
  - [korea] Samsung Electronics to map out 2027 business strategy at global meetings
  - [japan] Expectations of an additional interest rate hike by the Bank of Japan in December have suddenly emerged...The 
  - [korea] SK Hynix leveraged ETF crash triggers regulatory crackdown across Asia
  - [japan] Clarifying the government's supplementary budget, where the actual situation was unknown, and the wasteful use
  - [japan] [Weekly Financial Issue] Following the US, Europe, the UK, and Japan are also expected to increase interest ra
  - [korea] South Korea's High-Precision Map in Google's Hands by Next Year... Export Approved, but What if Conditions Are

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
      "published_utc": "2026-12-13T23:39:32+00:00",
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

