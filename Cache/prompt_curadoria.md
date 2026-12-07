atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-07T09:32:53.189382+00:00
Total: 3000 manchetes

  🇯🇵 Japão          929
  🇨🇳 China          927
  🇹🇼 Taiwan         314
  🇰🇷 Coreia do Sul  830

## O que já está no feed (não repita)

  - [japan] Yen market: Small price movements “Government/Bank of Japan intervention warning, buying and selling mix”
  - [china] China property stocks jump as Politburo pledges support for housing, capital markets
  - [korea] Pension insurance published interest rate lower than base interest rate
  - [korea] Starknet: Upbit Opens STRK/KRW Spot Trading - By 07 Dec 2026
  - [japan] Consumption tax reduction bill agreed upon on the 9th question-and-answer session, House of Councilors Liberal
  - [taiwan] Cathay Pacific: Taiwan has the conditions to raise interest rates by the end of the year and economic growth r
  - [china] China will accelerate the transformation of its economic structure and move toward aggressive fiscal policy ne
  - [japan] Liberal Democratic Party and Restoration Executives confirm policy to do their best to pass consumption tax re
  - [china] China Affirms Monetary, Fiscal Policy Stances at Key Meeting
  - [china] China vows to push industrial upgrading as exports carry its economy
  - [china] China's November forex reserves fall more than expected
  - [japan] BOJ set to hike rates in December, cautious on further moves: Reuters By Investing.com
  - [korea] Unpaid customs taxes top W1.5tr, 13 delinquents account for 78%
  - [japan] [Topics on Yahoo! Comments] "Relationship between Bank of Japan interest rate hikes and active fiscal policy" 
  - [china] Market analysts react to China's Politburo statement
  - [japan] BOJ set to hike rates in December, cautious on further moves: Reuters
  - [china] GAC to Sell Logistics Subsidiary as Losses Mount
  - [china] China's central bank adds to gold reserves for 25th consecutive month
  - [japan] BOJ set to raise rates in December, cautious of back-to-back hike, sources say
  - [korea] Samsung And SK Hynix Reportedly Face Pricier Parts — China’s Micron Rival Tops AI Memory Yield Estimates
  - [japan] JBCC Holdings Inc - To Buy Back Up To 1.0% Own Shares Worth 1 Billion Yen
  - [japan] Bank of Japan likely to raise interest rate to 1.5% at December meeting, government also willing to accept - s
  - [korea] Kim Jin-il, member of the Monetary Policy Committee: “The interest rate outlook dot plot is a double-edged swo
  - [china] HKMA introduces offshore yuan 7-day liquidity tender facility
  - [japan] Stock values ​​fall; selling continues mainly in semiconductor-related stocks
  - [korea] Due to the increase in the base interest rate, deposit interest rates also ‘rise’… Deposits pouring in at 4%
  - [korea] Tes Co Wins 18.4 Billion Won Order To Supply Semiconductor Manufacturing Equipment To Sk Hynix
  - [japan] The specific methods of monetary policy should be left to the Bank of Japan - Chief Cabinet Secretary Kihara (
  - [korea] Kim Jin-il, member of the Bank of Korea’s Monetary Policy Committee, “We cannot repeat the mistake of subprime
  - [taiwan] TSMC accelerates US expansion in US$265 billion complex with Trump support
  - [china] China’s Politburo vows more proactive fiscal, monetary policies for 2027
  - [china] Table: King Yuan Electronics Nov Rev NT$4.47B Vs NT$3.29B
  - [china] The Political Bureau of the Communist Party of China discussed the 2027 economy and emphasized expanding domes
  - [china] China’s exports seen extending solid momentum in November: Reuters poll
  - [china] Asian stocks mostly lower as AI jitters linger; eyes on China trade and inflation data
  - [korea] Samsung Electronics Nothing Decided On Acquisition Of U.S. Data Centre Cooling System
  - [japan] Japan, US will coordinate closely on recent yen falls, PM Takaichi says
  - [china] China to Strengthen Stock Market Stabilization Mechanism, Politburo Says
  - [china] Breaking | Politburo vows to secure jobs, stabilise the economy amid domestic, global uncertainty
  - [china] China’s Politburo vows to secure jobs, stabilise economy ahead of party congress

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
      "published_utc": "2026-12-07T09:32:53+00:00",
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

