atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-02T10:22:48.272580+00:00
Total: 3000 manchetes

  🇯🇵 Japão          974
  🇨🇳 China          947
  🇹🇼 Taiwan         323
  🇰🇷 Coreia do Sul  756

## O que já está no feed (não repita)

  - [china] Central Bank: Net investment in open market government bond sales in November was 150 billion yuan
  - [china] 18:05:18 [Central Bank: Net withdrawal of 200 billion yuan from medium-term lending facility (MLF) in November
  - [japan] Yen Falls Sharply, Putting Markets on Intervention Watch — Update
  - [japan] Minister of Finance considers the form of support for people who are not eligible for the consumption tax redu
  - [japan] This year's dish is ``immoral gourmet food.'' Is this due to the backlash from high prices and the desire to s
  - [china] Huang Says Nvidia Chips Were Diverted to China, Reversing Denials
  - [korea] S Korea Plans Reform of EV Subsidies and Tax Relief Policies to Counter CN Carmakers
  - [china] Syngenta Group to raise $300 million in yuan bond, term sheet shows
  - [japan] Meiji Restoration Co-Representative Fujita: “Resources for defense expenses should be raised through administr
  - [china] China stocks consolidate, tech shares outperform on chipmaker gains
  - [japan] Japanese Yen's Slide Raises Intervention Risk — Market Talk
  - [taiwan] Fubon Financial: Record 9M subsidiary growth and FVOCI gains lifted total earnings to TWD 249.98bn
  - [korea] South Korean Won-Yen Rate Hits 19-Year Low for Second Day
  - [korea] Tmc Co Ltd To Invest 41.7 Billion Won In Mv Cable Manufacturing Plant
  - [japan] Collateral Accepted by the Bank of Japan (End of Nov.)
  - [japan] Japanese Government Bonds Held by the Bank of Japan
  - [japan] Key Points of the 101st Meeting of JGB Investors
  - [china] NVDA, AMD, MU, SMCI Slide Overnight: Retail Weighs DOJ’s Move To Subpoena Nvidia In China Chip-Smuggling Probe
  - [taiwan] Taiwan's central bank set to raise rates twice by end Q1 2027: Fubon Financial
  - [korea] Prices rise 60% in North Korea, currency depreciates significantly, 20x wages may be an influence, Bank of Kor
  - [china] Acconeer Receives Order From Chinese Xinyuan
  - [china] Acconeer receives USD 390,000 order from Chinese Xinyuan
  - [korea] Hong Kong’s PAG revives sale of Seoul office tower housing Toss Bank
  - [japan] Japan futures rebound to two-week high as oil jumps, yen weakens
  - [japan] Japan's Nikkei ekes out gain even after traders book profit from AI, chip stock moves
  - [korea] BOK Estimated South Korea's Potential Growth Rate at 2.3% a Year in 2021-2025
  - [korea] BOK Estimates South Korea's Potential Growth Rate at 2.4% a Year in 2026-2028
  - [korea] Bank of Korea Raises Estimates of South Korea's Potential Economic Growth
  - [china] China tech giants Tencent, Alibaba & ByteDance shift 2027 Nvidia budgets to domestic chips - Reuters
  - [japan] Dollar holds near 21-month high, yen faces rising intervention risk
  - [japan] Dollar steady at near 21-mth high on rate hike bets; yen at intervention levels By Investing.com
  - [japan] Asia FX weakens with yen above 160; dollar steady as rate hike bets persist By Investing.com
  - [korea] Prices rise 60% in North Korea, Bank of Korea
  - [china] Sunac China registers computing-power unit as developers eye AI infrastructure
  - [china] Asian equities advance on U.S. tech strength as investors await China PMI and U.S. jobs figures
  - [korea] South Korea's Core Inflation Could Accelerate to 3% Through April — Market Talk
  - [china] China hits back at US ‘risk’ warning as trade truce deadline looms
  - [japan] Analysis-Bank of Japan faces pressure on messaging, rate-hike plans from hawkish Fed and strong dollar
  - [korea] Prices rise 60% in North Korea, currency depreciates significantly, wages 20 times more likely to be an influe
  - [japan] Intervention Unlikely to Halt Yen's Latest Slide — Market Talk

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
      "published_utc": "2026-12-02T10:22:48+00:00",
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

