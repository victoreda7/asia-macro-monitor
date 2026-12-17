atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-17T14:52:41.200613+00:00
Total: 3000 manchetes

  🇯🇵 Japão          995
  🇨🇳 China          893
  🇹🇼 Taiwan         320
  🇰🇷 Coreia do Sul  792

## O que já está no feed (não repita)

  - [china] US COMMERCE'S LUTNICK Q&A/SENATE BANKING: THINK SOME MEGASPEED NVIDIA CHIPS GOT TO CHINA; SMUGGLING HAPPENS AL
  - [japan] European Central Bank decides to raise interest rate by 0.25% since September this year
  - [china] US COMMERCE'S LUTNICK Q&A/SENATE BANKING: H200 NVIDIA CHIP SALES LICENSES WERE SHARED WITH MAJOR US AGENCIES; 
  - [taiwan] US COMMERCE'S LUTNICK OPENNING STATEMENT/SEN BANKING: RAMPING UP DOMESTIC CHIP PRODUCTION, INCLUDING TSMC'S; H
  - [china] Chinese AI companies seek to cut memory chip orders from Samsung, SK Hynix: report
  - [korea] The Chip Stocks Set to Benefit From Samsung's $133 Billion Texas Bet — Barrons.com
  - [taiwan] Central Bank: AI disruption will not hinder Taiwan's export growth this year, non-K-shaped economy | Sankei
  - [taiwan] The central bank relaxes four major restrictions on the housing market without limiting the loan percentage fo
  - [taiwan] The central bank raised interest rates by half and significantly relaxed housing market controls. A quick look
  - [china] NVDA Rallies Ahead Of Lutnick Testimony — Yardeni Research Flags Unresolved Risks Around China, Chip Rentals
  - [china] China's State Council food safety office places Harbin tainted pork case under special supervision
  - [china] China's AI Giants Push To Shrink Memory Chip Deals With Samsung, Sk Hynix - The Information
  - [china] Why Bessent warned the Fed against over-tightening – and what it means for China
  - [taiwan] Foxconn says Nvidia AI chips stolen in Taiwan
  - [taiwan] The central bank relaxes housing market controls and construction companies call for the restoration of the gr
  - [japan] USD/JPY Extends Losses, Now Down 0.7% To 161.11
  - [taiwan] Central bank raises forecast of Taiwan's 2026 GDP growth to 13.5%
  - [japan] Ruling party tax reform outline decision confirmed on 18th, Liberal Democratic Party Ishin tax investigation e
  - [japan] Yomiuri: Japanese Auto Parts Supplier Set to Become Subsidiary of Indian Firm
  - [taiwan] India ETF ranks third globally in November as Taiwan, chip funds slide
  - [taiwan] The central bank raised interest rates by half and loosened real estate market controls. Real estate agents: t
  - [taiwan] The central bank raises interest rates by half the amount, and the pressure on mortgage loan borrowers increas
  - [china] Chinese companies hunt for access to AI chips in cat-and-mouse game with US
  - [taiwan] Foxconn cooperating with police after reported Nvidia chip theft in Taiwan
  - [taiwan] Hon Hai Dismisses Staff Who Allegedly Sold Nvidia Chips to China
  - [taiwan] Foxconn colabora com a polícia após relato de roubo de chips da Nvidia em Taiwan
  - [taiwan] Central bank eases selective credit controls on housing market
  - [taiwan] U.S. congressman investigates the flow of Huida chips to the Ministry of Economic Affairs: Actively discuss ex
  - [japan] President of Palau will visit Japan next week for summit meeting with Prime Minister Takaichi
  - [korea] Biocytogen Officially Establishes Its Korean Subsidiary, Further Strengthening Its Strategic Presence in the A
  - [china] Biocytogen Pharmaceuticals (Beijing) Co., Ltd. Establishes Korean Subsidiary
  - [china] US would not sell China AI chips more advanced than Nvidia's H200, says Bessent
  - [china] The 10-Point: Howard Lutnick Shelved China Chip Curbs Even as Warnings Piled Up — WSJ Newsletter
  - [taiwan] Taiwan Raises Interest Rates for First Time Since 2024 — Update
  - [china] Bessent: U.S. won’t sell China AI chips more advanced than Nvidia’s H200
  - [taiwan] Taiwan hikes benchmark interest rate to curb inflation for first time in three years
  - [taiwan] Taiwan Defies Stock Selloff With First Rate Hike Since 2024
  - [china] Analysis: China’s Weak Consumer Demand Looms Larger as Export Tailwinds Fade
  - [korea] Samsung to Pour 180 Trillion Won Into U.S. Ahead of South Korea–U.S. Summit, Add Three More Foundries
  - [taiwan] TSMC To Invest $22.6 Bln In New Texas Semiconductor Fabrication Plant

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
      "published_utc": "2026-12-17T14:52:41+00:00",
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

