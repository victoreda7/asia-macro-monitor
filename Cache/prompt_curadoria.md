atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-12T18:49:09.296759+00:00
Total: 3000 manchetes

  🇯🇵 Japão          929
  🇨🇳 China          919
  🇹🇼 Taiwan         307
  🇰🇷 Coreia do Sul  845

## O que já está no feed (não repita)

  - [china] US-China AI safety talks falter under fresh chip export curbs
  - [china] China convoca GM e outras montadoras dos EUA por projeto de lei sobre segurança de veículos conectados
  - [japan] National Secretary General Shinba consumption tax reduction bill “Accept the committee’s rejection and make a 
  - [china] Cream Puffs, Shrimp Chips, and Massive Lines: Inside China's Fresh Snack Craze — Barrons.com
  - [china] China calls on GM and other US automakers to discuss bill on connected vehicle safety
  - [japan] U.S. "encouraged" by Japan's higher defense spending plan: spokesman
  - [taiwan] Lin Jialong meets with Ito Yasuichi and hopes that Taiwan and Japan will accelerate the promotion of the Econo
  - [japan] The 10-minute meeting that decided the fate of the Bank of Japan: Why did Governor Shirakawa go to the Liberal
  - [china] UN Security Council should respect Sudan's sovereignty in adjusting sanctions regime: Chinese envoy
  - [taiwan] Wei Shangao takes over from Pelosi and advocates strict control of AI chip exports
  - [china] Central Bank: Strengthen financial support for the real economy! Comprehensive use of various monetary policy 
  - [korea] Addition of "Malatan" and exclusion of "bracken" to Korean price survey...Reflecting changes in household cons
  - [japan] [October retail prices] One serving of ginger-grilled set meal is the highest in Fukui City at 1,463 yen. The 
  - [japan] The dangerous logic of the "debt arms expansionists" who seek defense spending of 70 trillion to 80 trillion y
  - [korea] Semiconductor, Leveraged ETFs Draw 53 Trillion Won in U.S. Overnight Trading's First Week
  - [japan] Ahead of tax cuts, moves to bring forward food price increases
  - [korea] Shin Hyun-song “I brought a hoe to the office”… Suggestion of further increase in base interest rate
  - [korea] [Exclusive] Samsung Electronics Chairman Lee Jae-yong's Eldest Daughter Joins Google in Silicon Valley
  - [china] US battery probe poses new tariff threat for China and Asian suppliers
  - [china] China authorizes seven more Brazilian establishments to export meat, says ministry
  - [japan] [October retail prices] The cost of replacing tatami mats in the wards of Tokyo is 10,143 yen per tatami mat, 
  - [japan] Japan's social support for foreigners lags as rules tighten
  - [china] Nvidia’s China Chip Controversy Exposes Deep Cracks in US Export Policy
  - [china] China clears Minerva, MBRF meat plants for exports
  - [china] Fitch 2027 Chemical Demand To Be Constrained By Weak Property Sector In China, Rising Interest Rates, High Hyd
  - [japan] Extension of Diet session; focus on plenary vote on consumption tax reduction bill
  - [japan] Will many restaurants close down due to the consumption tax cut? Restaurant chains are already implementing "s
  - [japan] Japan's next 5-year defense spending to rise by 50% to 66.3 trillion yen
  - [japan] Reasons why housing loans are becoming more and more 50 years old...The Bank of Japan warns of the risks of ul
  - [japan] Japan tightens controls on purchases of security-sensitive land
  - [china] China's cotton production in 2026/27 is expected to fall by 4%, and imports by 11%
  - [japan] Consumption tax reduction bill rejected by House of Councilors special committee, ruling party says “pass it i
  - [japan] Japan sets ¥66.3 trillion defense budget over five years By Investing.com
  - [china] China's 2026/27 cotton output seen falling 4%, imports down 11%
  - [china] Minerva unit in MT obtains authorization to export beef to China
  - [china] Brazil's Minerva says Mato Grosso beef plant cleared to export to China
  - [taiwan] Commentary: Electronics and biotech industries converge to reshape Taiwan's medical supply chain
  - [china] Caught Between Trump and China, Japan to Boost Defense Spending — WSJ
  - [korea] South Korea's SK Hynix to build chip-packaging plant in Malaysia
  - [taiwan] TSMC Just Delivered Welcome News for Nvidia Stock Investors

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
      "published_utc": "2026-12-12T18:49:09+00:00",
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

