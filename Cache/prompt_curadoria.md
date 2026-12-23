atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-23T04:52:52.426728+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1071
  🇨🇳 China          901
  🇹🇼 Taiwan         320
  🇰🇷 Coreia do Sul  708

## O que já está no feed (não repita)

  - [korea] JP Morgan, Bank of Korea warn of conflict over local relocation... “Confidence in monetary policy may be shake
  - [japan] Bank of Japan's "convenient demographics" double standard of labor shortage and weak consumption (TBS CROSS DI
  - [japan] [Breaking News] Next fiscal year's budget bill will be the highest ever at 151.7 trillion yen Prime Minister T
  - [japan] [Breaking news] Prime Minister Takaichi announces next year's budget plan to be 151.7 trillion yen, the larges
  - [japan] Initial budget proposal for fiscal year 2027 is 151.7 trillion yen, the largest ever, Prime Minister Takaichi 
  - [japan] Prime Minister Takaichi's budget proposal for next year is expected to total 151.7 trillion yen
  - [japan] Total expenditures in FY2017 general account budget bill expected to reach record high of 151.7 trillion yen -
  - [china] China's yuan inches higher as traders await US inflation data
  - [taiwan] U.S. chip export control measures Shi Zhenrong: AI chips all rely on Taiwan and the impact should not be signi
  - [japan] Preliminary calculation for 2027, the highest in the past is 151 trillion yen. The Prime Minister of Takashima
  - [japan] Japan's new government debt for next fiscal year will total 39.5 trillion yen
  - [japan] Summary of the October BOJ meeting Opinion on the importance of 2% price stability
  - [china] The Year Record Exports Couldn't Fix China's Broader Economic Troubles — WSJ
  - [japan] Japan Data Preview: Forecasters Look for a Hot Tokyo CPI Report
  - [japan] Japan Data Preview: Forecasters See Another Steady Employment Reading
  - [korea] South Korean government says central bank to leave Seoul
  - [korea] Bank of Korea staff vow ‘all-out war’ as government confirms relocation plan
  - [china] New US Chip Curbs Undercut Trade Truce, Daring China to Hit Back
  - [korea] South Korea promotes the relocation of 174 public institutions to local central banks to go to Sejong City | I
  - [japan] Voices from multiple Bank of Japan members calling for early interest rate hike (Kyodo News)
  - [korea] The Bank of Korea said, “If you raise the base interest rate by 0.75%, apartment prices in Seoul will drop by 
  - [japan] Stock prices fall Sell orders centered on semiconductor-related stocks
  - [japan] The Bank of Japan's monetary policy meeting in October left interest rates unchanged, with some voices favorin
  - [korea] South Korea to Move Central Bank Out of Seoul
  - [china] The central bank launches 117 billion yuan overnight reverse repurchase operation
  - [korea] The Bank of Korea states, "If the base interest rate is raised by 0.75 percentage points, Seoul apartment pric
  - [japan] Japan's Nikkei retreats as drop in US chip stocks hits technology sector
  - [korea] BOK sees potential financial stability risks from cyberthreats, AI slowdown, private-sector debt
  - [japan] The government tends to be optimistic in its economic forecasts, but can a private think tank make the right p
  - [korea] The two faces of the Bank of Korea’s base interest rate hike… Lower apartment prices in Seoul and increase hou
  - [korea] Sejong, embraced by the Bank of Korea, leaps forward as an ‘economic and administrative capital’
  - [korea] Bank of Korea warns of potential risks in stabilizing the financial system... Beware of household loans and re
  - [japan] Japan to reclaim 3.5 trillion yen for next budget, TV Asahi reports
  - [korea] Bank of Korea union responds to confirmation of relocation to Sejong, “Now it’s war…all-out war with the gover
  - [japan] Japan Auto Production Could Be Disrupted by Rare Earths Shortage — Market Talk
  - [japan] BOJ agreed to keep raising rates, some want hike to neutral ’soon’, October minutes show
  - [korea] BOK: “A 0.75-Percentage-Point Rate Hike Would Lower Seoul Apartment Prices by 11.3% After Two Years”
  - [japan] It is important to keep inflation at 2%; interest rate hikes should not be overly cautious; Bank of Japan Octo
  - [japan] Japan's Mercian to export affordable domestically-produced wine to Taiwan
  - [korea] The Bank of Korea said, “A 0.75% point increase in interest rates has the effect of reducing apartment prices 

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
      "published_utc": "2026-12-23T04:52:53+00:00",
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

