atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-15T03:22:42.695292+00:00
Total: 3000 manchetes

  🇯🇵 Japão          946
  🇨🇳 China          935
  🇹🇼 Taiwan         300
  🇰🇷 Coreia do Sul  819

## O que já está no feed (não repita)

  - [japan] Yen price temporarily approaches 162 yen to $1 due to expectations of further US interest rate hike
  - [korea] BNB: Upbit opens spot trading with KRW, BTC and USDT pairs - 15 Dec 2026
  - [taiwan] G20: Trump cites TSMC Arizona fab as tariff win; Xi pushes back on trade curbs
  - [japan] Japan to delay Aegis destroyer upgrades amid budget pressure- Reuters
  - [china] China's new home prices fall again in November despite big-city gains
  - [china] China’s Industrial Output Unexpectedly Slows as Growth Woes Bite
  - [taiwan] TSMC's $265bn bet on America
  - [korea] ENCLU Wins $5 Million Export Tower at South Korea's 63rd Trade Day
  - [china] China's Residential Property Market Remains Under Pressure — Update
  - [china] China Economic Momentum Stays Soft, But Not Enough to Spur Stimulus — Market Talk
  - [china] CHINA YTD INDUSTRIAL OUTPUT +5.2% Y/Y VS JAN-OCT +5.3% Y/Y
  - [china] CHINA YTD RETAIL SALES +1.0% Y/Y VS JAN-OCT +1.0% Y/Y
  - [china] Chinese industrial production grows less than expected in Nov, retail sales lag
  - [china] China’s factory output slows in November, retail sales pick up slightly
  - [japan] Bank of Japan Likely to Set Policy Rate Flexibly — Market Talk
  - [korea] South Korean won slips, while Thai baht edges higher
  - [china] China's Residential Property Market Remains Under Pressure
  - [china] China Nov Industrial Output +4.6% On Year; Market Expected +5.0%
  - [china] China Nov Industrial Output +0.31% On Month
  - [china] The added value of industries above designated size increased by 4.6% in November 2026
  - [china] Total retail sales of consumer goods increased by 1.0% from January to November 2026
  - [china] Basic situation of the national real estate market from January to November 2026
  - [japan] Bank of Japan Kanazawa Branch Manager ``Demonstrates strength'' The Hokuriku economy remains on a gradual reco
  - [japan] FOCUS: Japan faces major fiscal challenge as tax cuts add to budget pressures
  - [china] China’s Home Price Slump Persists Despite Support Pledge
  - [china] The central bank launched a 181.5 billion yuan overnight reverse repurchase operation today - 36 Krypton
  - [china] China's new home prices fall again in November
  - [japan] Exclusive-Japan to delay replacing Aegis destroyers as budget pressures bite, sources say
  - [china] On December 15, the central bank launched a 181.5 billion yuan overnight reverse repurchase operation.
  - [china] CHINA PBOC CONDUCTS CNY181.5 BLN VIA O/N REVERSE REPO TUES
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7066 TUES VS 6.7057
  - [china] Changes in sales prices of commercial housing in 70 large and medium-sized cities in November 2026
  - [korea] Bank of Korea returns to physical gold purchases after 13-year hiatus
  - [china] Central Bank: On December 15, it launched an overnight reverse repurchase operation of 181.5 billion yuan_Stoc
  - [china] The central bank launched a 181.5 billion yuan overnight reverse repurchase operation in the open market on De
  - [china] The central bank launches 181.5 billion yuan overnight reverse repurchase operation
  - [korea] “Will Homes Worth Over 2.5 Billion Won Feel Even More Pain?” Experts Say “Not So Sure” as Regulators Tighten T
  - [japan] Bank of Japan Tankan, large company manufacturing DI improves for 7 consecutive quarters (Hiroyuki Kubota) - E
  - [china] A-share pre-market report | U.S. stocks fell more than 1%, the central bank's 900 billion reverse repurchase c
  - [korea] South Korea's SK Hynix To Build First-Ever Japan Chip Fab, Nikkei Reports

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
      "published_utc": "2026-12-15T03:22:42+00:00",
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

