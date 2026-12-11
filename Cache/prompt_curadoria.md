atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-11T15:42:42.308888+00:00
Total: 3000 manchetes

  🇯🇵 Japão          925
  🇨🇳 China          913
  🇹🇼 Taiwan         304
  🇰🇷 Coreia do Sul  858

## O que já está no feed (não repita)

  - [japan] Japan ramps 5-year defense budget to $413bn under dual US, China pressure
  - [china] Beijing Yandong Micro Electronic's Unit To Invest In Company For Wafer Manufacturing Production Line Project
  - [china] A lot of information! The central bank has just spoken! Comprehensive use of RRR and interest rate cuts to fir
  - [japan] Japan to spend 66.3 trillion yen on defense over 5 years
  - [japan] Japanese Forex Intervention Less Likely For Now, Commerzbank Says — Market Talk
  - [china] The central bank has deployed five key tasks in 2027: cutting reserve requirements and interest rates, and sta
  - [japan] House of Councilors special committee rejects bill related to consumption tax reduction for food products What
  - [japan] Japan ramps 5-year defense budget to $413bn under duel US, China pressure
  - [japan] Japan to spend 66.3 trillion yen on defense over next 5 years
  - [japan] Concord Biotech Reports Completion Of Japan Regulatory Inspection At Unit-I API Manufacturing Facility In Dhol
  - [japan] Japan's Takaichi announces $413bn defense budget for next five years
  - [japan] Japan sets ¥66.3 trillion defense budget over five years
  - [japan] Japan PM commits 66 trillion yen to defense over 5 years
  - [china] Next week, 256 billion yuan of reverse repos will mature in the central bank’s open market
  - [taiwan] Taiwan Semiconductor's November sales show AI spending continues, Wedbush says
  - [japan] BOJ likely to raise key rate next week
  - [japan] Yomiuri: Japan Govt Eyes Defense Budget of Around 65 Trillion Yen Over 5 Fiscal Years
  - [china] Chinese premier chairs State Council executive meeting
  - [japan] Takaichi’s fiscal alchemy gets new reality check
  - [china] Regarding RRR and interest rate cuts, the central bank’s latest statement
  - [china] Central Bank: Comprehensive use of multiple monetary policy tools such as reserve requirement ratio and intere
  - [china] Minério de ferro tem queda semanal conforme esperanças de novos estímulos na China diminuem
  - [japan] Japan nears passage of consumption tax cut on food
  - [china] China's stock exchanges release bond financing guidelines for home developers
  - [china] Central Bank: Comprehensive use of various monetary policy tools such as RRR cuts and interest rate cuts to ma
  - [china] The Party Leadership Group of the National Bureau of Statistics conveyed and studied the spirit of the Central
  - [china] Central Bank: Comprehensive use of various monetary policy tools such as reserve requirement ratio and interes
  - [japan] Finance Minister Katayama and Defense Minister Koizumi enter the official residence to discuss defense spendin
  - [japan] Consumption tax reduction bill rejected by House of Councilors special committee, ruling party says “pass it i
  - [china] OpenAI sets up first mainland China subsidiary with supply chain focus - report
  - [china] Jiangsu Wuyang Automation Control Technology Plans To Invest 1.5 Billion Yuan In Project
  - [china] China Longyuan Power Logs November 2026 Power Generation 7.2 Million Mwh
  - [china] China's Top Meeting Signals Measured Policy Stance in 2027 — Market Talk
  - [japan] [Correcting uneven distribution of tax revenue] Tokyo refutes the opinion of the Ministry of Internal Affairs 
  - [japan] Yomiuri: Suzuki Looks to the Skies, Aims for 35 Billon Yen Revenue Through Next-generation Mobility by FY30
  - [china] China Signals Stimulus Status Quo Heading Into 2027
  - [china] China blue chips post weekly loss on AI jitters
  - [japan] Japan not liable for accidents in US nuclear project it finances, trade minister says
  - [japan] The weakest yen since July this year, Finance Minister Katayama and Treasurer Mimura put a check on it
  - [japan] India's tech hub courts Japanese chip investment at Semicon event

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
      "published_utc": "2026-12-11T15:42:42+00:00",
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

