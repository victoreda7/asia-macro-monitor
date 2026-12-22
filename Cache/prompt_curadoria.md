atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-22T01:42:55.297508+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1079
  🇨🇳 China          885
  🇹🇼 Taiwan         311
  🇰🇷 Coreia do Sul  725

## O que já está no feed (não repita)

  - [china] On December 22, the central bank launched a 247 billion yuan overnight reverse repurchase operation.
  - [china] Central Bank: On December 22, it launched a 247 billion yuan overnight reverse repurchase operation_Stock Mark
  - [japan] 48% reduction adjustment for the entire “Drug Price Revision”, with some hikes due to high prices
  - [china] The Central Bank of China: Today it launched a 247 billion yuan overnight reverse repurchase operation, with a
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
  - [japan] Interest Rate (December 21 2026)
  - [korea] Lee Yeon-bok, Lu Ching Lai Join 160-Chef Restaurant Team Battle in Culinary Class Wars 3
  - [japan] Yen Consolidates, But May Weaken Amid Risk-on Sentiment — Market Talk
  - [china] China is strengthening the plumbing for global use of the renminbi
  - [korea] Key facts: SK hynix Q3 net profit falls 58%; supply booked to 2029, 2026 returns planned
  - [taiwan] Fees fell 0.67%. Investment advisory: Taiwan stocks focus on volume and US inflation data | Securities
  - [japan] Yen May Weaken Vs. Some Currencies Amid Risk Appetite — Market Talk
  - [china] Congress Clears Sweeping AI Chip Curbs For China After Nvidia Scandal
  - [taiwan] Good Morning World》The U.S. House of Representatives passed the chip export control bill to tighten the export
  - [china] THE UNANIMITY OF THE US HOUSE VOTE ON EXPORT CONTROLS, 331-0, SHOWS CONGRESSIONAL INTENT TO SEVER CHIP CONDUIT
  - [japan] Nissan Motor Co., Ltd. Stock 12‑Month Price Target Cut to JPY 325.93, Implies 43% Upside
  - [japan] Toyota Motor Corp. Stock 12‑Month Price Target Cut to JPY 3,941.48, Implies 19% Upside
  - [china] US Congress passes sweeping controls on chip exports to China
  - [korea] Weekly Recap: SK hynix Q3 revenue rises 32% and HBM supply booked through 2029
  - [korea] Producer prices drop in Nov. on cheaper agricultural, chemical products
  - [taiwan] Nvidia, Broadcom and TSMC: Finding Growth Stocks at Value Prices
  - [china] Kansai business delegation meets with Chinese vice prime minister, calls for relaxation of stricter export reg
  - [korea] Samsung Stock Jumps 4.2% as Korea's December Chip Exports Surge 237%
  - [korea] SK hynix Stock Rises 1.8% With DRAM and HBM Booked Through 2029
  - [china] AMD Stock Falls 2.4% on China Chip Curbs Despite 'Not Material' China GPU Sales
  - [china] Nvidia Stock Edges Lower as House Votes on China Chip Curbs
  - [china] Russia’s Putin praises giant Arctic gas field once intended for exports to China
  - [korea] South Korea freezes Q1 2027 electricity rates, mulls doubling fuel-cost cap
  - [china] Argentina taps China facility to ease debt repayment concerns
  - [taiwan] TSMC’s $22.6 Billion Texas Bet Could Reshape America’s Chipmaking Landscape
  - [china] Putin praise for giant Arctic gasfield once slated for exports to China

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
      "published_utc": "2026-12-22T01:42:55+00:00",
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

