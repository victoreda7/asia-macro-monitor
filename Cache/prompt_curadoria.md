atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-09T23:22:43.741571+00:00
Total: 3000 manchetes

  🇯🇵 Japão          917
  🇨🇳 China          916
  🇹🇼 Taiwan         310
  🇰🇷 Coreia do Sul  857

## O que já está no feed (não repita)

  - [china] Nvidia files delayed quarterly report as governance, China chip scrutiny mounts
  - [korea] The interest rate gap between Korea and the US is 1%p again... Bank of Korea and Federal Reserve “tightening u
  - [japan] Japan Producer Price Data Due On Thursday
  - [korea] The U.S. base interest rate enters the 4% range and will be raised twice more next year... The Bank of Korea's
  - [korea] Samsung makes a $14.5 billion bet that the AI bottleneck is no longer just chips
  - [korea] Korea-US interest rate gap widens to 1.00%p... When will Han Eun's next 'Homi'?
  - [taiwan] Nvidia Says Potential Fines & Penalties Related To Taiwan Export Control Compliance Matter Are Possible And Co
  - [korea] US interest rates rise again... Interest rate difference between Korea and the US is 1%p, will the Bank of Kor
  - [japan] BOJ to raise rates in December and twice more to reach 2% next year: Reuters poll
  - [china] Nvidia Files Delayed Quarterly Report Amid Growing Governance Concerns, Chip Scrutiny in China
  - [japan] BOJ to raise rates in December and twice more to reach 2% next year
  - [korea] The interest rate gap between Korea and the United States is again 1%p... The Bank of Korea is expected to con
  - [japan] Yen Reaches Weakest Level Since July as Fed Hikes Interest Rates
  - [china] Nvidia files delayed quarterly report amid growing governance concerns and scrutiny over chips in China
  - [japan] US dollar jumps against yen after Fed delivers hawkish rate hike
  - [japan] What is the "important statement" hidden in the "boring" memoir of Bank of Japan Governor Kuroda? Why he “dest
  - [korea] The U.S. is likely to raise it twice more next year... Bank of Korea interest rate 3.75%
  - [japan] Earnings are at record highs, and major securities companies with strong financial results are being asked wha
  - [japan] Aozora Bank is back from a huge deficit...President Omi reveals a growth strategy and unique profit model diff
  - [japan] Yen hits 4-month low against dollar after Fed rate hike
  - [china] Tariffs, high raw material prices, Chinese competitors...Mazda President Katsuhiro Mogo talks about management
  - [japan] Fed chair expresses ``strong confidence'' in Bank of Japan governor's decision (Reuters)
  - [japan] Fed's Warsh expresses confidence in Japan central bank chief
  - [japan] Food service industry affected by consumption tax cut, support measures solidified, coupon issuance support al
  - [japan] Consumption tax reduction bill: Ruling party says it will be voted on tomorrow, but opposition parties will no
  - [japan] Warsh: lot of confidence in judgment of BoJ’s Ueda
  - [japan] Japan drone supply chain takes root in nation's automaking hub
  - [china] Chinese robot developers stumble despite fancy dance moves
  - [japan] Tokyo Electron Stocks Slide 8.03% as Nvidia Filing Doubts Hit Asian Chip Equipment Names
  - [china] Huida chips flow into China Rubio: US export controls must be implemented | International
  - [china] Rubio Calls for Review of AI Chip Diversion to China
  - [korea] BMO seeks to grow EM currency trading with push in Brazil, Korea - Bloomberg News
  - [china] US STATE DEPT'S RUBIO Q&A: SHOULDN'T SURPRISE ANYONE THAT CHINA AND OTHER COUNTRIES WANT ACCESS TO MOST ADVANC
  - [china] Nvidia Stock Rises. Megaspeed Distances Itself From China Chip Allegations
  - [japan] US keeps defense spending pressure on Japan, eyeing China's rise
  - [japan] Yen Weakens as Fed Decision Looms, Raising Intervention Risk
  - [china] US STATE DEPT'S RUBIO Q&A: TO KNOW A LOT MORE SOON ABOUT NVIDIA CHIP LEAKAGE TO CHINA; INVESTIGATIONS UNDER WA
  - [china] US STATE DEPT'S RUBIO Q&A: NEED TO ENFORCE EXPORT CONTROL LAWS SO CHINA CAN'T 'UNFAIRLY' PULL AHEAD IN ARTIFIC
  - [korea] Korea's two state-run banks IBK, KDB plan merger of life insurance subsidiaries
  - [korea] RBC Capital maintains SK hynix at Outperform, keeps price target at $200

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
      "published_utc": "2026-12-09T23:22:43+00:00",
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

