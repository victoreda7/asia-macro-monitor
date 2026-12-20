atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-20T11:52:46.205853+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1092
  🇨🇳 China          869
  🇹🇼 Taiwan         316
  🇰🇷 Coreia do Sul  723

## O que já está no feed (não repita)

  - [korea] Bank of Korea researchers say it will take about 10 quarters for prices to return to 2%... Expected second hal
  - [japan] [Breaking news] Saga prefecture gubernatorial election exit poll results
  - [china] China taps more copper concentrate from Russia even as total imports fall
  - [japan] Saga prefecture gubernatorial election vote counting and exit poll election information is here [Breaking news
  - [china] China resumes gallium shipments to U.S. after more than three years
  - [china] China records first shipment of gallium to the US since 2023
  - [china] China's oil imports from Saudi Arabia jump 60% y/y in November
  - [korea] Lee: “The BOK ... Can’t It Perform Its Duties Independently in Daegu or Sejong?”
  - [china] China's November soybean imports from Brazil fall amid weak demand
  - [korea] South Korea Honors Three Innovators, Including Developer of Disability Care Vest
  - [korea] Bank of Korea relocation to regional areas raises issue of ‘central bank independence’
  - [japan] Japan's parliament wraps up, BOJ governor speech, Thai rate decision
  - [china] China's coal imports from Australia and Russia fall in November from recent highs
  - [china] China's GDP scale estimated to reach new height in 2026: official
  - [korea] BOK relocation plan draws international concern
  - [china] Trump Says Top Officials Settle Dispute Over Nvidia China Chip Exports After Public Blame Game
  - [china] China fuel oil imports soften in November while exports for bunkering fall
  - [china] China's GDP scale estimated to reach new height in 2026: official-Xinhua
  - [korea] Bank for International Settlements responds to controversy over relocation of Bank of Korea: “Central bank ind
  - [korea] South Korea to Provide Record KRW 94.9 Billion in Export Vouchers to SMEs
  - [china] China to Adopt More Proactive Fiscal Policy in 2027, CCTV Reports
  - [japan] Western confectionery shop has decided to close due to high prices
  - [korea] The Bank of Korea's Daegu-Gyeongbuk headquarters also opposed the head office relocation... Hang a banner and 
  - [china] China Plans More Proactive Fiscal Policy for 2027, CCTV Says
  - [korea] ‘Risk premium’ warning letter… Concerns about poor monetary policy at the Bank of Korea's relocation notice 't
  - [korea] Sejong business community: “Economic policy cooperation must be strengthened by relocating the Bank of Korea”
  - [japan] Three Japanese companies are included in the new US entity export control list | International
  - [korea] Bank of Korea relocation controversy: Is it the address that needs to be moved, or is it the national trust th
  - [taiwan] Half a point of interest rate hike Xinyi Housing: Optimistic about three major loosening restrictions that wil
  - [japan] Bank of Japan raises interest rates, dismay over increased scholarship burden
  - [japan] Bank of Japan's policy interest rate hike affects scholarships by ``7 times more interest rate'' Students in N
  - [korea] The Bank of Korea reveals its base interest rate projections for next year… Should we start with ‘austerity’?
  - [korea] BIS responds to controversy over the Bank of Korea relocation to Sejong, saying, “Central bank independence pr
  - [japan] Hiroyuki says of the Bank of Japan's decision to raise interest rates, ``It's not stagflation: recession + sus
  - [japan] The “defense bond” trap hidden in the Takaichi administration’s “disarmament budget” (weekly pre-NEWS)
  - [china] China’s mine-to-port supply chain in Peru opens direct channel for major minerals
  - [japan] [Additional interest rate hike by the Bank of Japan] What are the “unexpected assets” that people who will win
  - [korea] North Korean leader Kim makes 'important speech' at plenary meeting, KCNA reports
  - [japan] [Retail Price Statistics] Golf playing fees in the Tokyo wards will be 15,732 yen per person in October 2026, 
  - [china] Creditors oppose another postponement of bond redemption for major Chinese real estate company Vanke, which is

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
      "published_utc": "2026-12-20T11:52:46+00:00",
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

