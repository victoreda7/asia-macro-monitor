atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-02T16:22:44.257685+00:00
Total: 3000 manchetes

  🇯🇵 Japão          972
  🇨🇳 China          949
  🇹🇼 Taiwan         325
  🇰🇷 Coreia do Sul  754

## O que já está no feed (não repita)

  - [china] QSR: Growth targets remain intact as franchising, China expansion, and brand execution drive the next phase
  - [japan] Dollar edges up on Fed hike expectations, yen breach of 161 puts intervention in focus
  - [korea] South Korea to Boost Record Budget, Cut Bond Sales on Chip Boom
  - [japan] Yen’s Slide Past 160 Tests Tokyo as Traders Eye Fed Decision: JPY/INR
  - [china] SY: Aesthetic revenue doubled, while restructuring charges drove a CNY 290m net loss
  - [japan] SMBC Nikko aims to hit 100 billion yen revenue with Jefferies JV, CEO says
  - [korea] South Korea’s Budget Backs 210,000 More Jobs, 6% Childcare Subsidy Rise
  - [korea] Uber adds Motional's driverless Hyundai robotaxis in Las Vegas
  - [korea] South Korea takes measures to counter the flood of Chinese EVs
  - [china] Fitch Says China Real Estate Issuers Sector Outlook Deteriorating Office, Retail Rental Market Conditions Seen
  - [china] US parliamentarians will question Nvidia's legal director about chip smuggling to China
  - [china] US lawmakers to question Nvidia general counsel over chip smuggling to China
  - [taiwan] AMTD Digital's subsidiary TGE Announces Expansion on Taiwan Strategy
  - [japan] North Korean leader Kim visits China - Ask experts about the possibility of a US-North Korea summit meeting
  - [japan] USD/JPY tops ¥160 with no intervention, Citi eyes ¥164 trigger By Investing.com
  - [china] Sales of Tesla electric vehicles made in China fall 1.1% in November year-on-year
  - [japan] USD/JPY tops ¥160 with no intervention, Citi eyes ¥164 trigger
  - [japan] Dollar firm on Fed hike bets, yen at 161 puts Japan intervention in focus
  - [korea] Bless: Bithumb Schedules BLESS/KRW Spot Trading - 02 Dec 2026
  - [japan] Yen intervention could be a bit further off
  - [japan] Yomiuri: Trial Holdings Taps Singapore Sovereign Wealth Fund for 36.8 Billion Yen, Eyes Opening New Stores
  - [japan] Yen Falls Amid Risk-on Mood
  - [china] Lawmakers set to grill Nvidia general counsel on chip smuggling to China
  - [japan] On Yen-tervention Watch Again — WSJ
  - [japan] This year's dish is ``immoral gourmet food.'' Is this due to the backlash from high prices and the desire to s
  - [korea] Chip boom lifts South Korea’s potential growth for first time in two decades
  - [japan] Yen Falls Against Majors
  - [china] China's central bank buys net 150 billion yuan of sovereign bonds in November
  - [china] Central Bank: Net investment in open market government bond sales in November was 150 billion yuan
  - [china] The central bank withdrew a net 200 billion yuan from MLF in November and invested a net 584.7 billion yuan in
  - [taiwan] ANZCham urges closer energy, supply chain cooperation with Taiwan
  - [china] Central Bank: Net withdrawal of 200 billion yuan from medium-term lending facility (MLF) in November
  - [china] 18:05:18 [Central Bank: Net withdrawal of 200 billion yuan from medium-term lending facility (MLF) in November
  - [japan] Yen Falls Sharply, Putting Markets on Intervention Watch — Update
  - [japan] Minister of Finance considers the form of support for people who are not eligible for the consumption tax redu
  - [china] Huang Says Nvidia Chips Were Diverted to China, Reversing Denials
  - [korea] S Korea Plans Reform of EV Subsidies and Tax Relief Policies to Counter CN Carmakers
  - [korea] South Korea's Parties Reach 825 Trillion-Won Budget Deal, Compromise on Future Fund
  - [china] Syngenta Group to raise $300 million in yuan bond, term sheet shows
  - [japan] Meiji Restoration Co-Representative Fujita: “Resources for defense expenses should be raised through administr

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
      "published_utc": "2026-12-02T16:22:44+00:00",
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

