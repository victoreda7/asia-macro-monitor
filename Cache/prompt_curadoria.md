atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-10T03:52:52.243634+00:00
Total: 3000 manchetes

  🇯🇵 Japão          918
  🇨🇳 China          906
  🇹🇼 Taiwan         304
  🇰🇷 Coreia do Sul  872

## O que já está no feed (não repita)

  - [china] Chinese yuan firms despite US rate hike; future appreciation path seen choppy
  - [taiwan] Rubio calls out Zelensky as "ungrateful" and urges implementation of AI chip export controls
  - [china] Huida chips flow into China Rubio: US export controls must be implemented | International
  - [japan] Auction Result of 5-Year JGBs on December 10, 2026
  - [china] U.S. Chip-Equipment Export Curbs on China Could Take Time to Implement — Market Talk
  - [korea] South Korea's SK Hynix considers setting up chip back-end processing unit in Malaysia
  - [korea] South Korea's SK Hynix considers chip back-end processing facility in Malaysia
  - [japan] Stock price rises slightly due to strong financial results of major US semiconductor companies
  - [korea] Estonia's economy minister hopes for deepened startup partnerships with S. Korea
  - [japan] Dollar firms after Fed’s hawkish hike; weak yen spurs trader caution
  - [japan] Will the Fed raise interest rates two or three times next year, which will also affect the Bank of Japan? Mr. 
  - [china] Chinese Tech Is Trying to Access Nvidia Chips in America to Skirt Export Controls — WSJ
  - [japan] BOJ Likely to Avoid Raising Rates to Counter Short-Term Yen Swings — Market Talk
  - [japan] BOJ Unlikely to Signal Back-to-Back Rate Hikes Next Week — Market Talk
  - [japan] BOJ Likely to Keep Hawkish Guidance to Curb Yen Slide — Market Talk
  - [japan] BOJ Faces Tougher Policy Path Amid Fed Tightening — Market Talk
  - [korea] Due to the US interest rate hike trend... Will loan interest rates rise further in the new year?
  - [korea] S.Korea’s auto rental sector pushes back as lawmakers seek tenfold tax hike for $1.6 bn revenue
  - [korea] Malaysian ringgit rises, South Korean won slips among Asian currencies
  - [korea] S. Korea to closely monitor financial markets after Fed's 'somewhat hawkish' signal: finance minister
  - [korea] [News Zoom In] Korea-US interest rate difference again 1.00%p... There is growing pressure on the Bank of Kore
  - [korea] Deputy Governor of the Bank of Korea Kwon Min-soo "US monetary policy will continue to tighten... Check market
  - [korea] Bank of Korea to extend interest payments on excess FX deposits for another six months
  - [japan] Japan futures rangebound as lower oil prices counter weaker yen
  - [japan] (Research Paper) IMES DPS: Nonlinearities in Passive Demand Shocks: An Explainable AI Approach to the Bank of 
  - [china] On December 10, the central bank launched a 244.5 billion yuan overnight reverse repurchase operation.
  - [japan] Japan's Nikkei rises as investors look past Fed rate hike
  - [taiwan] Priced out of OLED masks, Taiwan's FineMat sells a plant and bets on chip materials
  - [korea] Bond yields fall in Nov. despite BOK's rate hike
  - [korea] Bank of Korea: “US monetary policy will continue its tightening stance for price stability for the time being”
  - [china] CHINA PBOC CONDUCTS CNY244.5 BLN VIA O/N REVERSE REPO THURS
  - [china] The central bank launched 244.5 billion yuan of overnight reverse repurchase, with an interest rate of 1.25%
  - [korea] D&D Pharmatech Seeks to Terminate 860 Billion Won Technology Transfer Deal With Metsera, a Pfizer Subsidiary
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7053 THURS VS 6.7081
  - [japan] Announcement of 20-year JGBs to Be Issued in December 2026
  - [korea] US Federal Reserve raises interest rates to 4%... The Bank of Korea's monetary policy calculations have become
  - [korea] Austerity wave in the US... Interest rate burden placed on the Bank of Korea
  - [china] Central Bank: On December 10, it launched a 244.5 billion yuan overnight reverse repurchase operation
  - [china] The central bank launches 244.5 billion yuan overnight reverse repurchase operation
  - [korea] US Federal Reserve base interest rate hike of 0.25%p, two more next year? Background of interest rate increase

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
      "published_utc": "2026-12-10T03:52:52+00:00",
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

