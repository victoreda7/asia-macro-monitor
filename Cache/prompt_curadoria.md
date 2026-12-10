atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-10T10:32:44.932826+00:00
Total: 3000 manchetes

  🇯🇵 Japão          920
  🇨🇳 China          897
  🇹🇼 Taiwan         306
  🇰🇷 Coreia do Sul  877

## O que já está no feed (não repita)

  - [china] China Pledges to Strengthen Evaluation, Response to Impact of Artificial Intelligence on Employment
  - [china] China to Strengthen Employment-First Policy
  - [china] China Says It Plans to Maintain Yuan Exchange Rate Basically Stable
  - [china] China Plans to Guide Financial Institutions to Increase Support for Technological Innovation, Service Consumpt
  - [china] China Says Will Utilize Monetary Policy Tools Including Cuts on RRR and Interest Rates
  - [china] China Pledges Moderately Loose Monetary Policy
  - [china] China to Optimize Fiscal Expenditure, Increase Transfer Payments to Local Governments
  - [china] China Pledges Appropriate Fiscal Deficit, Debt Scale, Fiscal Expenditure
  - [china] China Pledges to Take More Proactive, Effective Fiscal Policy
  - [japan] Food consumption tax reduction bill Official agreement reached by ruling and opposition parties after question
  - [japan] Bank of Japan to raise interest rate to 1.5% to curb inflation once every three months (Mainichi Shimbun)
  - [china] Chinese leaders pledge to maintain proper levels of fiscal deficit and spending in agenda-setting meeting
  - [japan] [The key to a "reversal" in Japanese stocks] Factors behind the "slow return" of the Nikkei Stock Average/What
  - [china] China shares rise as bets on chipmakers rise after tighter US restrictions
  - [taiwan] The Swiss National Bank keeps interest rates unchanged at 0% and closely monitors the risk of rising inflation
  - [taiwan] Machine Tool Association: Exports of complete machines and components increased monthly in November, market de
  - [korea] The interest rate gap between Korea and the US has widened again... Bank of Korea predicts ‘austerity’ next ye
  - [japan] Bank of Japan discusses interest rate hike policy at December meeting 1.25% → 1.5% to prevent price rise from 
  - [china] Nvidia Chip Prices Jump 30% in China Black Market After US Curbs
  - [china] Advanced Chip Packaging, Testing Seen Critical to China's Supply Chain — Market Talk
  - [japan] Prime Minister Takaichi held a press conference regarding the detention of Japanese nationals in Russia.
  - [china] Commentary: Better Lives Are China’s Best Economic Stimulus
  - [japan] Dollar firms after Fed’s hawkish hike; weak yen spurs trader caution By Reuters
  - [taiwan] Cactus and chips is TSMC's Arizona special dish
  - [korea] “Samsung Electronics and SK hynix Have 363 Trillion Won in Surplus Cash... Incentives Needed to Boost Dividend
  - [korea] Korea-U.S. Rate Gap Widens to 1 Percentage Point Again ... BOK Weighs Further Tightening Amid Weak Consumption
  - [china] For the first time, China's automobile export volume exceeded 10 million units, an annual increase of 62.4% fr
  - [korea] S.Korea’s auto rental sector pushes back as lawmakers seek tenfold tax hike for $1.6 bn revenue
  - [taiwan] Taiwan's trade surplus tops NT$6 trillion on strong chip, server exports
  - [china] Table: Yuan Ding Investment Corp. Nov Rev NT$2.01B Vs NT$1.79B
  - [china] China's overall tariff level drops to 7.3 pct 25 years after WTO accession
  - [japan] Bank of Japan to raise interest rate to 1.5%, warning of upward movement in prices, December meeting (Jiji Pre
  - [japan] BOJ to raise policy rate to 1.5%, poised to continue hikes in 2027
  - [japan] Japan Faces 2027 Test as BOJ Pushes Rates Toward Neutral
  - [china] Table: Chun Yuan Steel Industry Nov Rev NT$2.10B Vs NT$2.06B
  - [taiwan] Machinery Association: Export value hit a new high in November, growing for 22 consecutive months | Industrial
  - [taiwan] TSMC's 4Q Revenue Likely Weighed by China Shipment Halt — Market Talk
  - [korea] Due to additional U.S. tightening, the interest rate gap between Korea and the U.S. increases by 1% again... B
  - [taiwan] TSMC November revenue up 63.5%, highest ever for month
  - [japan] Japan futures rise for fourth session, hit 2-month high on weaker yen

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
      "published_utc": "2026-12-10T10:32:45+00:00",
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

