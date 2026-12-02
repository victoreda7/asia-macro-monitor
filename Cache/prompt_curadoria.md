atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-02T05:22:41.944286+00:00
Total: 3000 manchetes

  🇯🇵 Japão          980
  🇨🇳 China          946
  🇹🇼 Taiwan         325
  🇰🇷 Coreia do Sul  749

## O que já está no feed (não repita)

  - [korea] Dividend outflows pose fresh test for Korean won
  - [china] Lutnick to testify after refusal amid Nvidia China chip probe: report
  - [china] Tencent, Alibaba, ByteDance shift Nvidia budgets to Chinese chips, Reuters report
  - [japan] Japan may review pledge with BOJ to fight deflation as risk fades, adviser says
  - [japan] Asia FX weakens with yen above 160; dollar steady as rate hike bets persist
  - [korea] Top Stock Investors Now: Top 1% Buy Hynix, Sell Samsung Electronics as Both Rise
  - [japan] Japan weighs 3% of GDP for defense and security
  - [china] U.S.-China Chip Supply Dynamics Unlikely to Change Fundamentally — Market Talk
  - [taiwan] Fubon Financial estimates that the central bank will raise interest rates by half this year and next, and the 
  - [korea] BOK estimates S. Korea's potential growth rate at 2.4% for 2026-2028
  - [china] Huang testifies on China chip diversion; Meeks says Huang cites ballroom donation ask before H200 approval
  - [china] Nvidia CEO Jensen Huang testifies on China chip diversion
  - [japan] Yen's Weakness Past 160 Fuels Intervention, Rate-Hike Bets
  - [china] Jensen Huang Says Nvidia AI Chips Were Diverted to China
  - [china] Busy bridge traffic shows importance of Chinese trade to North Korea
  - [china] Yuan slips against dollar, climbs to strongest trade-weighted level since 2022
  - [japan] Japan's NGK to invest US$1.3B to expand semiconductor component production capacity by 70%
  - [taiwan] Nvidia to expand U.S. manufacturing with TSMC, Hon Hai, Wistron
  - [china] Robot export controls show signs of divergence between the U.S. and China. Taiwanese manufacturers are targeti
  - [china] Rep. Meeks says Huang Agrees Some Nvidia Chips Diverted To China - Bloomberg
  - [china] The central bank launches 706 billion yuan overnight reverse repurchase operation
  - [japan] Nikkei average stock price rises, buy orders centered on semiconductor-related stocks
  - [korea] BOK estimates S. Korea's potential growth rate at 2.4 pct for 2026-2028
  - [korea] Woori Bank raises deposit and savings interest rates by up to 0.25%p... Reflection of base interest rate incre
  - [korea] South Korea central bank sees 2026-2028 potential economic growth rate at 2.4% on AI boom
  - [korea] South Korea to Boost Record Budget, Cut Bond Sales on Chip Boom
  - [japan] Specific methods of monetary policy should be left to the Bank of Japan: Chief Cabinet Secretary at next decis
  - [japan] JGB Yields Rise Across Curve as Chip Stocks Jump — Market Talk
  - [japan] Yen’s Slide Past 160 Tests Tokyo as Traders Eye Fed Decision: JPY/INR
  - [japan] Dollar holds near 21-month high, yen faces rising intervention risk
  - [china] Explainer-Nvidia faces new congressional push to curb China’s access to AI chips
  - [korea] South Korea to Expand Record 2027 Budget, Trim Net Bond Issuance on Chip Tax Windfall
  - [korea] Govt. to buy existing homes to expand rental housing supply
  - [japan] Citi Sees Yen Intervention Near 164, Aiming to Push Dollar-Yen Toward 155
  - [korea] S. Korea close to becoming world's 4th-largest exporter: finance minister
  - [japan] Japan futures rebound as oil jumps, weaker yen provides support
  - [korea] BOK expects core inflation to continue rising around 3%
  - [korea] South Korea's 2027 budget proposal of 100 trillion yen more than government proposal = ruling and opposition p
  - [china] Rep. Mast: Jensen Huang Says Allowing NVIDIA Blackwell Chips Into China Is a Good Thing
  - [korea] Stock Price Suppression Prevention Act Could End Up Suppressing Share Prices... ‘Concern That Holding Company 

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
      "published_utc": "2026-12-02T05:22:42+00:00",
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

