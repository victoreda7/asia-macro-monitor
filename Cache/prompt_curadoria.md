atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-01T16:42:46.760792+00:00
Total: 3000 manchetes

  🇯🇵 Japão          990
  🇨🇳 China          950
  🇹🇼 Taiwan         330
  🇰🇷 Coreia do Sul  730

## O que já está no feed (não repita)

  - [japan] Japan to set first defense export target at $6.3bn by 2035
  - [china] Jen-Hsun Huang declares: Huida complies with US export controls and does not believe Huang Le is a Chinese spy
  - [korea] JP Morgan maintains BOK Financial at Neutral, lowers price target to $140 from $145
  - [taiwan] AMTD Digital's subsidiary TGE Adds UK and Taiwan as Newest Editions for L'Officiel
  - [japan] Yen on the brink as Japan weighs December rate hike
  - [china] US firms use Chinese AI, Jensen Huang’s return, new tariffs: 7 US-China relations reads
  - [taiwan] Eurozone inflation fell to 3.7% in November, still above central bank target | International
  - [china] Australian Dollar Rises After China PMI Data
  - [china] China's BYD sales growth slows as export momentum weakens
  - [taiwan] Entegris Announces Major Expansion of CMP Pad Manufacturing Capacity in the U.S. and Taiwan
  - [taiwan] Taiwan's manufacturing slows amid concerns over AI development
  - [china] The important, yet untold, story of Chinese students abroad
  - [japan] Chubu economic community orders monetary policy to Bank of Japan governor, calls for attention to small and me
  - [japan] France opposes extending Made in Europe car scheme to Japan, South Korea, says industry minister
  - [korea] Homeplus’ sole suitor bets on real estate to rescue Korean retailer
  - [china] The United States blocks the back door of China's overseas computing power and affirms Singapore's cooperation
  - [japan] France opposes extension of Made in Europe car scheme to Japan, South Korea, says industry minister
  - [japan] Proposed tax reduction of up to 100,000 yen per year for use of babysitters, etc. Tax reform next year
  - [china] GDS Holdings: Xu Ye Is Currently CEO and Executive Director of True Light (Shanghai) Private Equity Fund Manag
  - [taiwan] Multi-national festival central banks take a look at images of Trinidad and Tobago carnival banknotes | Sankei
  - [china] China and Hong Kong stocks halt three days of gains as investors await more stimulus
  - [japan] Yen Falls to 820-Won Range per 100 Yen, Lowest in 19 Years
  - [korea] One Bailey Down 1.8 Billion Won, Hannam The Hill Up 2.7 Billion Won ... Seoul Home Prices at Opposite Extremes
  - [china] Atividade industrial na China cresce no ritmo mais lento em três meses, mostra PMI privado
  - [japan] Loss of about 11 million yen on FX on the day of the Bank of Japan meeting...A trader who traded in large lots
  - [japan] Liberal Democratic Party work team: Source of funds for consumption tax reduction: “Fund balance is basically 
  - [china] China Manufacturing Gauge Shows Slowest Activity in Three Months
  - [china] Hundsun Technologies plans 300 million yuan investment in Ant Group affiliate OceanBase
  - [china] Despite US scrutiny, China pours billions into optical chips for AI data centres
  - [japan] [Changes in the “world of interest rates”] Why are credit unions and credit unions struggling behind the scene
  - [japan] USD/JPY: Dollar’s Rate Advantage Bites Again — Yen Bears Eye 160
  - [taiwan] In line with international traceability management, the eel fry fishing traceability and export system will be
  - [japan] Bloomberg: Bank of Japan officials believe it is highly likely to raise interest rates in December | Internati
  - [korea] SK Hynix nega notícia de que planeja iniciar a construção de uma fábrica de chips em Ohio ainda este ano
  - [korea] SK Hynix denies report it plans to start building Ohio chip plant this year
  - [china] China imposes export controls on some legged robots, Yushu Technology's stock price falls | Cross-Strait
  - [japan] Miki Watanabe, worried about the Bank of Japan's debt surplus and hyperinflation as stock prices plummet, from
  - [japan] Miki Watanabe, Managers' Perspective (Sankei Shimbun): Bank of Japan is worried about excessive debt and hyper
  - [china] China, Hong Kong stocks snap three-day rally as investors await more stimulus
  - [korea] Renault Korea's sales surge 15.5% in November on strong exports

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
      "published_utc": "2026-12-01T16:42:46+00:00",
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

