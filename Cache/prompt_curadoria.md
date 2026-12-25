atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-25T06:22:50.743065+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1066
  🇨🇳 China          955
  🇹🇼 Taiwan         318
  🇰🇷 Coreia do Sul  661

## O que já está no feed (não repita)

  - [china] Concerns grow over ``NVIDIA semiconductors in Iranian drones'' China seeks use in nuclear weapons facilities, 
  - [japan] Cabinet decision on tax reform outline, correction of tax revenue disparity, EV tax system, etc.
  - [china] Trump to sign bill restricting China’s access to AI chips; Beijing threatens retaliation By Reuters
  - [korea] South Korea customs agency says suspected AI hack exposed data of about 860,000 people
  - [japan] Bank of Japan releases results of connection experiment for on-chain support for central bank money (new econo
  - [japan] Ministry of Land, Infrastructure, Transport and Tourism will offer 10-year fixed rate as a countermeasure agai
  - [japan] Japan's unemployment rate rises to 2.5% in November
  - [japan] Are you in your 20s and 30s in a pinch with “50-year loan x full variable”? The housing loan situation has cha
  - [japan] Takaichi: Budget will drive growth, help fiscal stability
  - [japan] High city finance leaves behind “responsibility” budget proposal for FY2017 (Jiji Press)
  - [japan] TOKYO MARKET CLOSE-FX market action subdued on Christmas
  - [china] China Pledges Faster Fiscal Spending in 2027 to Bolster Economy
  - [china] China strengthens fiscal measures to expand consumption and private investment, Ministry of Finance's 27-year 
  - [japan] JGBs edge up, yen hovers near intervention zone in holiday-thinned trading
  - [china] What has Trump said on bill passed by Congress to restrict China’s access to AI chips?
  - [china] China stocks head for worst week in two months as tighter US chip curbs hit sentiment
  - [japan] Budget 151.7 trillion yen! If the Takaichi administration's aggressive fiscal policy is not stopped, Japan wil
  - [china] Trump confirmed it! The "Chip Export Control Act" will be signed｜China counterattacks! Intended to commemorate
  - [japan] Japan to keep regular bond issuance unchanged, boost retail JGB sales
  - [china] Chinese rare earth stocks rally as U.S. chip curbs raise retaliation risk
  - [japan] Iraqi Prime Minister to visit Japan next month for first summit in 9 years
  - [china] China Says US Chip Curbs Will Backfire, Spurring Breakthroughs
  - [japan] Tokyo's inflation rate exceeds 3%, the fastest growth rate this year, adding momentum to the Bank of Japan's c
  - [japan] Interest rate hike Changes in mortgage loan situation for young people
  - [china] Kevin O'Leary Warns Cutting China Off From US Chips Could Backfire: 'The Risk You Have Is They Win'
  - [china] China's yuan weakens as US chip curbs threaten renewed trade tensions
  - [japan] Japan’s record budget rides tax windfall, but long-term fiscal risks loom
  - [japan] Japan’s Cabinet Approves Record $937 Billion Budget for FY2027
  - [japan] Japan’s Cabinet Approves Record $937 Billion Budget for FY27
  - [china] China hits Japanese-owned firms with $77mn fines over unlicensed gallium exports
  - [japan] Interest rate hike impacts people in their 20s and 30s, experts point out
  - [taiwan] TSMC widens foundry lead as AI boom lifts rivals
  - [japan] [Breaking News] Prime Minister Takaichi's ``Responsible and Proactive Fiscal First Year Budget'' Cabinet appro
  - [china] Release of market stabilizing message: Meeting between the Governor of the People’s Bank of China and the Chai
  - [japan] Consumer price index for December in Tokyo's 23 wards increased by 3.1% compared to the same month last year
  - [japan] [Live] Next year's budget bill approved by cabinet, total amount 151,658.7 billion yen, largest ever
  - [china] The People's Bank of China launched a 200 billion yuan MLF operation, halving the maturity amount, and the unm
  - [japan] Cabinet approved the second supplementary budget bill for this fiscal year, totaling 14,105.5 billion yen
  - [china] CHINA PBOC CONDUCTS CNY18 BLN VIA O/N REVERSE REPO FRI
  - [china] On December 25, the central bank launched an overnight reverse repurchase operation of 18 billion yuan.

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
      "published_utc": "2026-12-25T06:22:51+00:00",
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

