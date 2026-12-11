atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-11T06:52:55.873087+00:00
Total: 3000 manchetes

  🇯🇵 Japão          920
  🇨🇳 China          909
  🇹🇼 Taiwan         309
  🇰🇷 Coreia do Sul  862

## O que já está no feed (não repita)

  - [japan] Corporate Price Outlooks Key Focus in BOJ Tankan — Market Talk
  - [japan] BOJ Tankan Expected to Back Rate-Hike Case — Market Talk
  - [china] Ohashi Technica Inc - Notice Concerning Liquidation Of Consolidated Subsidiary In China
  - [korea] SK Group chairman sees robust memory chip demand backed by AI agents, humanoid robots
  - [china] Soybeans set for weekly gain on robust exports, China trade optimism
  - [japan] Ex-BOJ official sees policy rate rising to 1.5%
  - [japan] Consumption tax reduction bill Ruling party proposes multiple votes and continues talks House of Councilors sp
  - [china] China Resumes US Sorghum Purchases Before Expected Trump-Xi Meet
  - [china] China blue-chips head for weekly loss as AI jitters hit tech
  - [japan] Semiannual Report on Currency and Monetary Control (Summary)
  - [taiwan] TSMC housewives turn entrepreneurs in Arizona makeover
  - [china] Brazil raises $674 million in debut yuan bond issuance in China
  - [china] The unexpired balance of MLF of the People's Bank of China remains at 7.2 trillion yuan, and the next maturity
  - [china] Yuan dips to three-week low as dollar strength, weak fixing weigh
  - [china] Sands China Hosts 'Hygiene Kit Build' for 13th Consecutive Year
  - [japan] Asian currencies slide as dollar eyes seventh weekly gain; yen near four-month low By Investing.com
  - [japan] JGB Yields Drop, Though Early 2027 Uptrend Expected — Market Talk
  - [japan] Asian currencies slide as dollar eyes seventh weekly gain; yen near four-month low
  - [japan] BOJ's Premature Rate Increases Could Derail Japan Investment Cycle — Market Talk
  - [japan] Japan core inflation seen above BOJ price target for third month: Reuters poll
  - [japan] Regional companies will continue to raise wages ``at the same level as this year'' in FY2027 - Bank of Japan s
  - [japan] Local companies will continue raising wages ``at the same level as this year'' in FY2027 - Bank of Japan surve
  - [japan] Itochu, Others To Acquire Singapore-Based Bw Epic Cosan For About 100 Billion Yen, Nikkei Says
  - [japan] Yen Weakness Is Likely Result of Sluggish Investment in Japan — Market Talk
  - [china] Analysis: China Targets Housing Glut in Renewed Push to Revive Property Market
  - [taiwan] The Central Bank convened the Board of Supervisors on the 17th and the All-China Federation of Real Estate Bro
  - [japan] BOJ Likely to Raise Rate Next Week, With More Hikes in March, June — Market Talk
  - [china] Xi Puts AI Job Risks on China’s Economic Agenda for First Time
  - [japan] Bank of Japan likely to raise policy interest rate to around 1.5% at next week's monetary policy meeting (NTV 
  - [japan] Bank of Japan Monetary Policy Meeting to discuss interest rate hike from 17th
  - [china] 25 years on, China's WTO accession fuels debate as its trade surplus swells
  - [china] Nvidia Chip Prices Jump 30% in China Black Market After US Curbs
  - [china] Iron ore heads for weekly loss as China stimulus hopes fade
  - [korea] TSLA, SPCX Slip Overnight As Terafab, Samsung And TSMC Reportedly Vie For Chip Talent — Gary Black Sees Merger
  - [japan] Japan’s senior finance ministry officials warn speculators after Yen stumbles past 161
  - [korea] SK hynix to build memory chip packaging plant in Malaysia
  - [china] Mainland China's new export tax rebate system is on the way, Zicheng calls on Taiwanese businessmen to re-exam
  - [japan] NVIDIA CEO “Strengthening measures such as understanding the location of semiconductors”
  - [korea] Samsung, SK hynix to amass $272bn in surplus funds: BOK
  - [china] As the U.S. Tightens AI Chip Export Licensing, China Accelerates Its Domestic Computing Foundation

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
      "published_utc": "2026-12-11T06:52:56+00:00",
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

