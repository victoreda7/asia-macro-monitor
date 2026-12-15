atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-15T08:52:42.860443+00:00
Total: 3000 manchetes

  🇯🇵 Japão          951
  🇨🇳 China          941
  🇹🇼 Taiwan         297
  🇰🇷 Coreia do Sul  811

## O que já está no feed (não repita)

  - [korea] Kye-Ryong Construction Industrial Co Ltd To Acquire 24.7 Billion Won Worth Of Shares In Subsidiary Kr D&D Co
  - [taiwan] Cathay Gold revised up Taiwan's economic growth forecast to 13.1% and estimated that the central bank may rais
  - [china] Chip Curbs Could Make 2027 Tough Year for China's AI Industry — Market Talk
  - [china] DeepSeek's New Model May Encourage Chinese AI Labs to Use Domestic Chips — Market Talk
  - [china] China's DeepSeek Releases AI Model Upgrade Trained on Nvidia, Huawei Chips — Update
  - [china] China Industrial Output Growth Decelerates; Retail Sales Remain Weak
  - [korea] Bank of Korea sees lingering inflation risks despite split on rate hike pace, minutes show
  - [china] Key facts: NVIDIA disclosed probes; 71%–72% margin forecast; China shipments halted for four products
  - [korea] South Korea's LG Innotek announces investments in chip packaging component
  - [china] Exclusive-Nvidia halts China shipments of several AI chips that meet US export rules, sources say
  - [korea] “Spreading of semiconductor effect in domestic demand? Still insufficient”… Interest rates raised in November,
  - [china] The central bank launched a 500 billion yuan buyout reverse repurchase operation today
  - [japan] The ins and outs of Japan's food tax cut
  - [china] Nvidia Reportedly Extends AI Chip Payment Terms For Top Customers – Stops Sale Of Approved Chips To Chinese Cu
  - [korea] Bank of Korea Expects Inflation to Remain Elevated Through 2027
  - [korea] Bank of Korea returns to physical gold purchases after 13-year hiatus
  - [japan] Exclusive-Japan to delay replacing Aegis destroyers as budget pressures bite, sources say
  - [korea] (LEAD) BOK sees inflation staying above target for considerable period
  - [china] After 3 months, the central bank rarely restarted 14-day reverse repurchase! DR001 fell below the key position
  - [korea] Samsung restricts smart glasses at chip facilities days after launching its own
  - [korea] Kospi Falls on Heavy Foreign Selling; Bank, Chip Stocks Retreat
  - [japan] JGB yields bounce from 7-month lows, curve flattens ahead of BOJ meeting
  - [japan] ``No breaking news'' after historic vote for the first time in 47 years, consumption tax cut ``reversal'' reve
  - [japan] Real estate brokerage company asks new graduates to discuss cancellation of contract, citing ``stagnation in m
  - [japan] [Topical topic on Yahoo!com] "Compared to other countries, wages in Japan cannot keep up with price increases"
  - [japan] “How do companies decide prices?” Thoughts from Nobel Prize research that had a great influence on the Bank of
  - [china] China's DeepSeek Releases AI Model Upgrade Trained on Nvidia, Huawei Chips
  - [korea] Chip boom-driven inflationary pressures to intensify next year: BOK
  - [china] Asia stocks slip as China macro data disappoints; markets eye G20 summit and major rate decisions
  - [china] Property Sector May Become More Resilient in China's Top-Tier Cities — Market Talk
  - [china] China’s Industrial Output Growth Slows, Missing Forecasts
  - [korea] BOK sees inflation staying above target for considerable period
  - [korea] S. Korea becomes 2nd largest exporter of cosmetics in 2025
  - [japan] [October retail prices] One day medical checkup is the highest in the wards of Tokyo at 61,600 yen. 14,300 yen
  - [japan] Ishihara Chemical Co Ltd - To Expand Buy Back Limit To Up To 10.72%, 4.35 Billion Yen From Previous 2.20%, 1 B
  - [china] Nvidia Halts China Shipments of U.S.-Compliant AI Chips, Sources Say
  - [japan] December 2026 Bank of Japan Policy Meeting Preview - Organizing the highlights of this meeting [Sumitomo Mitsu
  - [japan] December 2026 Bank of Japan Policy Meeting Preview - Organizing the highlights of the meeting [Sumitomo Mitsui
  - [korea] SK hynix eyes Japan expansion as AI memory race intensifies
  - [china] Nvidia halts China shipments of AI chips that comply with U.S. rules- Reuters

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
      "published_utc": "2026-12-15T08:52:43+00:00",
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

