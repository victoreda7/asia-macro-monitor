atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-10T05:04:42.517240+00:00
Total: 3000 manchetes

  🇯🇵 Japão          920
  🇨🇳 China          903
  🇹🇼 Taiwan         303
  🇰🇷 Coreia do Sul  874

## O que já está no feed (não repita)

  - [china] China's Inflation Likely to Remain Subdued in Near Term — Market Talk
  - [taiwan] Ignoring Trump's request to cut interest rates, the Fed will raise interest rates by 1 percentage point and ma
  - [korea] Estonia's economy minister hopes for deepened startup partnerships with S. Korea
  - [korea] [Planning] Korea-US interest rate gap widens again by 1% point... Bank of Korea’s dilemma of ‘raise early next
  - [japan] Japan bond yields steady after soft 5-year JGB auction results
  - [korea] Gov't aims to expand K-food exports to $21b by 2030: PM
  - [china] China Unlikely to Roll out Large-Scale Stimulus in Near Term — Market Talk
  - [korea] Banks to set more reserves against high-risk mortgage loans
  - [korea] Household loans rise to fresh record high despite tightened rules, higher rates
  - [korea] Why is SK Hynix stock rallying today?
  - [korea] Why is Samsung Electronics stock rising today?
  - [japan] Asia FX: Yen hovers near intervention zone as dollar firms after Fed hike
  - [taiwan] The central bank warns about the potential risks of tokenized finance and will work with the Financial Supervi
  - [china] Chinese yuan firms despite US rate hike; future appreciation path seen choppy
  - [taiwan] Rubio calls out Zelensky as "ungrateful" and urges implementation of AI chip export controls
  - [china] Huida chips flow into China Rubio: US export controls must be implemented | International
  - [japan] Auction Result of 5-Year JGBs on December 10, 2026
  - [china] U.S. Chip-Equipment Export Curbs on China Could Take Time to Implement — Market Talk
  - [korea] South Korea's SK Hynix considers setting up chip back-end processing unit in Malaysia
  - [korea] South Korea's SK Hynix considers chip back-end processing facility in Malaysia
  - [japan] Stock price rises slightly due to strong financial results of major US semiconductor companies
  - [korea] S.Korea’s auto rental sector pushes back as lawmakers seek tenfold tax hike for $1.6 bn revenue
  - [japan] Dollar firms after Fed’s hawkish hike; weak yen spurs trader caution
  - [japan] Will the Fed raise interest rates two or three times next year, which will also affect the Bank of Japan? Mr. 
  - [china] Chinese Tech Is Trying to Access Nvidia Chips in America to Skirt Export Controls — WSJ
  - [japan] BOJ Likely to Avoid Raising Rates to Counter Short-Term Yen Swings — Market Talk
  - [japan] BOJ Unlikely to Signal Back-to-Back Rate Hikes Next Week — Market Talk
  - [china] China Executive Charged by US Sold Underwear Before Nvidia Chips
  - [japan] BOJ Likely to Keep Hawkish Guidance to Curb Yen Slide — Market Talk
  - [japan] BOJ Faces Tougher Policy Path Amid Fed Tightening — Market Talk
  - [korea] [Knock Knock One Spoon] The interest rate gap between Korea and the United States has widened again... Where w
  - [korea] Due to the US interest rate hike trend... Will loan interest rates rise further in the new year?
  - [korea] Malaysian ringgit rises, South Korean won slips among Asian currencies
  - [korea] S. Korea to closely monitor financial markets after Fed's 'somewhat hawkish' signal: finance minister
  - [japan] [Illustration] Corporate prices rise 7.7% in November = Growth expands in electricity and gas - Bank of Japan 
  - [korea] [News Zoom In] Korea-US interest rate difference again 1.00%p... There is growing pressure on the Bank of Kore
  - [korea] Deputy Governor of the Bank of Korea Kwon Min-soo "US monetary policy will continue to tighten... Check market
  - [korea] Bank of Korea to extend interest payments on excess FX deposits for another six months
  - [japan] Japan futures rangebound as lower oil prices counter weaker yen
  - [japan] (Research Paper) IMES DPS: Nonlinearities in Passive Demand Shocks: An Explainable AI Approach to the Bank of 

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
      "published_utc": "2026-12-10T05:04:42+00:00",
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

