atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-22T03:32:50.160201+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1070
  🇨🇳 China          889
  🇹🇼 Taiwan         312
  🇰🇷 Coreia do Sul  729

## O que já está no feed (não repita)

  - [korea] Do-Geol Ahn "Bonk relocation to regional areas is separate from damage to monetary policy independence"
  - [china] U.S. Congress passes bill to tighten regulations on semiconductor exports to China and other countries
  - [japan] Finance Minister Katayama and other cabinet ministers hold talks to formulate budget for next year
  - [korea] Producer prices slow for the first time in four months...Bank of Korea: ``Price upward pressure remains unchan
  - [japan] Tokyu REIT - Oasis Active Value Two And Japan Active Value Fund One Commence Tender Offer For Tokyu Real Estat
  - [china] Chip Equipment Stocks Are Falling On New China Export Rules But Retail Traders Are Turning Bullish On AMAT, LR
  - [china] Chip Stocks Are Falling On New China Export Rules But Retail Traders Are Turning Bullish On AMAT, LRCX – EU Pu
  - [china] The central bank launched an overnight reverse repurchase operation of 247 billion yuan today, and the latest 
  - [taiwan] TSMC reassures China's automotive chipmakers, targets N3A cooperation in 2027
  - [korea] Bank of Korea staff cry foul over proposed move out of Seoul
  - [korea] South Korea upgrades 2027 growth outlook as AI chip demand surges
  - [korea] Most Asian currencies rangebound; South Korean won leads losses
  - [china] Congress Unanimously Passes Sweeping China Chip Crackdown, Drawing Europe’s Ire: ‘Unnecessary And Ill-Advised’
  - [korea] South Korea Raises Growth, Inflation Forecasts for 2026, 2027
  - [japan] Oasis Management To Launch Tender Offers For Three Japanese Reits Worth Up To About 274 Billion Yen, Nikkei Sa
  - [korea] South Korea’s central bank hits out at government over possible relocation
  - [korea] South Korean shares edge down after US approves chip control bill
  - [korea] South Korea sees stronger economic growth next year, aims to target inequality
  - [china] Chinese regulator to penalise fintech company over how it disclosed Nvidia chip purchase
  - [china] Chinese Chip Equipment Stocks Broadly Higher
  - [china] CHINA PBOC CONDUCTS CNY247 BLN VIA O/N REVERSE REPO TUES
  - [china] On December 22, the central bank launched a 247 billion yuan overnight reverse repurchase operation.
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7060 TUES VS 6.7083
  - [japan] Japan Inc's $160bn overseas borrowing binge runs into a sliding yen
  - [korea] South Korea Creates 4.5% Emergency Credit, Eases Youth Housing Loan Rules [2027 Economic Policy Direction]
  - [korea] Korea Raises Growth Outlook as Chip Boom Boosts Domestic Demand
  - [china] Central Bank: On December 22, it launched a 247 billion yuan overnight reverse repurchase operation_Stock Mark
  - [japan] 48% reduction adjustment for the entire “Drug Price Revision”, with some hikes due to high prices
  - [china] The Central Bank of China: Today it launched a 247 billion yuan overnight reverse repurchase operation, with a
  - [korea] Byeong-do Han said, “The Bank of Korea has to be in Seoul to protect its monetary policy independence.”
  - [china] The central bank launches 247 billion yuan overnight reverse repurchase operation
  - [japan] The Bank of Japan raised its policy interest rate to 1.5%, but the Bank of Japan's rate hike still has a long 
  - [korea] Bank of Korea relocation to regional areas, moving towards ‘spatial decentralization’ of the central bank
  - [japan] Bank of Japan Monetary Policy Meeting (December 2026) - An additional 0.25% interest rate hike decided as expe
  - [japan] Bank of Japan Accounts (December 20)
  - [korea] Coway Co., Ltd. Reports BEREX Revenue of KRW 720.6B, Expands Globally
  - [korea] Byeong-do Han said, “The independence of the Bank of Korea’s monetary policy cannot be maintained unless it is
  - [china] US lawmakers vote for sweeping controls on AI chip exports to China
  - [japan] Japan bond yields rise with US rates on tightening bets
  - [korea] Bank of Korea, “Price stability in the second half of 2028”… With a base interest rate of 3.25%, the loan inte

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
      "published_utc": "2026-12-22T03:32:50+00:00",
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

