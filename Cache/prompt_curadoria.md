atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-15T13:22:42.850798+00:00
Total: 3000 manchetes

  🇯🇵 Japão          958
  🇨🇳 China          945
  🇹🇼 Taiwan         297
  🇰🇷 Coreia do Sul  800

## O que já está no feed (não repita)

  - [china] China Meheco Group And Subsidiary To Sell Stakes In 3 Units To C.Q. Pharmaceutical
  - [japan] Special tax measures for small and medium-sized enterprises continue with stricter requirements, LDP Tax Commi
  - [china] Nvidia Reportedly Reverses China Playbook, Suspends Shipments Of Multiple AI Chips Amid Bipartisan Scrutiny
  - [china] Huaqin's Singapore Unit To Invest 543.7 Million Yuan For 35% Stake In DBG Technology Unit
  - [japan] Hokuriku Shinkansen extension, the government will adjust by including construction start adjustment costs in 
  - [korea] GI Innovation Unveils GI-730, a PD-L1/VEGF/EGFR Trispecific Fusion Antibody Targeting a USD 35.7 Billion (KRW 
  - [china] Exclusive-Nvidia halts China shipments of several AI chips that meet US export rules, sources say
  - [taiwan] Cathay Financial raises Taiwan's 2026 GDP growth forecast to 13.1%
  - [japan] The yen: if not now, when?
  - [korea] LG Innotek to invest record $2.2 bn to ramp up chip substrate output
  - [taiwan] Taiwan reports imported chikungunya case from Philippines
  - [china] Republican lawmaker urges Trump administration to extend crackdown on Chinese access to US chips
  - [china] EHang raises RMB1.17 billion for its China operating subsidiary
  - [korea] Bank of Korea returns to physical gold purchases after 13-year hiatus
  - [china] Lutnick blames Biden as US senators scrutinize his China chip record
  - [korea] DRAM Prices Could Fall From 2028, Omdia Forecasts — Samsung, SK Hynix See Longer Supply Tightness
  - [japan] U.S. Treasury Department Extension of Japan's import license for Sakhalin 2
  - [japan] Global market outlook for semiconductors, etc. Will be 1.6 times that of this year in 2030 due to the spread o
  - [japan] Background of national sports and AI-related demand Bank of Japan Tankan Business conditions at highest level 
  - [china] Chinese executive Shao resigns from Lettall days after US Nvidia-chip indictment
  - [china] China’s Industrial Output Unexpectedly Slows as Growth Woes Bite
  - [china] China Properties Investment Enters Framework Agreement With Suzhou Sanji Foundry Equipment
  - [japan] Citi sees further yen strength against the Australian dollar By Investing.com
  - [japan] Citi sees further yen strength against the Australian dollar
  - [japan] National Governors Association: Many say the financial burden on local governments of support funds is ``unavo
  - [japan] Liberal Democratic Party League requests “drastic expansion of growth investment” in next year’s budget bill
  - [china] Metallurgical Corporation Of China Says January-November New Contracts Totalled 582.8 Billion Yuan
  - [japan] [What will happen to the budget in 2027? ] Are interest rate hikes and active fiscal policy a contradiction? /
  - [taiwan] REG - Hon Hai Prec.Ind.Co - Subsidiary obtaining Shares
  - [china] Chinese executive accused in Nvidia chip smuggling case resigns
  - [korea] The base interest rate was raised due to the semiconductor boom... ‘Speed ​​control theory’ at the Monetary Po
  - [japan] Yomiuri: Nidec Founder Nagamori, 2 Other Ex-Board Members Sued by Activist Fund for 441.6 Billion Yen
  - [japan] Singapore's Bridge Data Centres enters Japan amid US chip curbs
  - [korea] LG Innotek to invest W3tr in chip substrates in AI push
  - [china] Nvidia Halts China Chip Shipments: The Revenue Risk Beyond Export Controls
  - [china] When the "AI central bank" starts to "cut reserve requirements and interest rates"
  - [korea] Kye-Ryong Construction Industrial Co Ltd To Acquire 24.7 Billion Won Worth Of Shares In Subsidiary Kr D&D Co
  - [taiwan] Cathay Gold revised up Taiwan's economic growth forecast to 13.1% and estimated that the central bank may rais
  - [china] Chip Curbs Could Make 2027 Tough Year for China's AI Industry — Market Talk
  - [china] DeepSeek's New Model May Encourage Chinese AI Labs to Use Domestic Chips — Market Talk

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
      "published_utc": "2026-12-15T13:22:43+00:00",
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

