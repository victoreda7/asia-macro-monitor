atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-21T10:42:59.555704+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1092
  🇨🇳 China          870
  🇹🇼 Taiwan         314
  🇰🇷 Coreia do Sul  724

## O que já está no feed (não repita)

  - [korea] Kakao Pay and Coinbase Want to Move Korean Won Across Borders in Seconds
  - [korea] What lower chip prices could mean for South Korea's economy
  - [japan] Prime Minister Takaichi's next fiscal year budget plan revealed this week's cabinet decision policy
  - [japan] Analysis-Bank of Japan’s rate-hike push faces political test in 2027
  - [japan] Kitahiroshima City, Hokkaido, home of Nippon Ham, undergoes financial reform and freezes some related expendit
  - [japan] Bank of Japan will raise interest rates, carefully monitoring the impact of interest rates on the real economy
  - [japan] Modest Short Yen Positions Could Limit Recovery — Market Talk
  - [korea] Samsung plans massive expansion of monthly HBM4E chip capacity to 160,000 wafers
  - [japan] Japan PM urges firms to maintain strong wage growth, outpace inflation
  - [japan] Yen market price falls due to interest rate difference between Japan and the US
  - [korea] S.Korean battery supply chain faces wave of bankruptcies as boom-era debt comes due
  - [korea] Falling Chip Prices Could Weigh on South Korean Exports — Market Talk
  - [japan] JAPAN’S GOVERNMENT UPGRADES ITS VIEW ON BUSINESS SENTIMENT AFTER BOJ DEC QUARTER TANKAN SURVEY SHOWED IMPROVIN
  - [china] China GDP set to grow 4.5 to 4.6% in 2027, top state think tank says
  - [japan] SMFG to increase JGB buying in 2027, sees one more rate hike before summer, CEO says
  - [japan] Fed Rate-Rise Bets Keep Yen Weak — Market Talk
  - [korea] Kakao Pay and Coinbase to explore Korean won stablecoin
  - [korea] [Table] Posted Foreign Exchange Rates
  - [korea] KEXIM Bank's Supply Chain Fund Surpasses 10 Trillion Won ... Support for SMR and Offshore Wind Projects
  - [japan] Prime Minister Takaichi says next year's spring labor union will “increase the base to keep up with price incr
  - [japan] Japan Week Ahead: After BOJ’s 7th Rate Hike in Current Cycle, Markets Are Already Eying March Move amid Rising
  - [china] China Warns of ‘Silicon Curtain’ as US Moves on Export Controls
  - [china] Shipments of Chinese hybrid vehicles to EU surge ahead of new import quotas
  - [taiwan] Central bank warns of growing risks facing Taiwan's AI sector
  - [japan] Today's Oha Biz December 21st (Monday) Understanding Bank of Japan Governor Ueda's remarks
  - [japan] Stock prices rise; buy orders spread for semiconductor and export-related stocks
  - [japan] Ministry of Health, Labor and Welfare adjusts new investment framework in next fiscal year's budget proposal t
  - [korea] South Korea freezes Q1 2027 electricity rates, mulls doubling fuel-cost cap
  - [japan] BOJ to raise rates to 2.0% next year then pause, ex-central bank policymaker says
  - [japan] Dollar's Bias Against Yen Remains Upward, Technical Analysis Suggests — Market Talk
  - [korea] South Korean shares surge over 2% as chipmakers rally on strong export data
  - [korea] [Contribution] Balanced regional development and the role of the Bank of Korea
  - [china] Bank Indonesia, Hong Kong Monetary Authority launch framework to promote use of rupiah and offshore yuan
  - [korea] '200 Trillion Won' National Growth Fund Takes Root ... Expands South Korea's Growth Potential Through AI, Semi
  - [japan] Next fiscal year budget proposal adjusted to total over 150 trillion yen Budget request exceeds 143 trillion y
  - [china] Asia markets rise on Wall Street momentum; China keeps LPRs unchanged
  - [japan] Interview: Will the Bank of Japan raise interest rates to 2% in the first half of next year, then wait and see
  - [china] Global Steel Demand Likely Supported Despite Weaker Chinese Consumption — Market Talk
  - [japan] Snow subsides in Tokyo area, but cold persists | NHK WORLD-JAPAN News
  - [korea] Hyundai Motor Company Jumps 14% on CES Hopes, Prompting Profit-Taking; SK hynix Back in the Shopping Cart [Wha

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
      "published_utc": "2026-12-21T10:42:59+00:00",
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

