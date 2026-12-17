atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-17T00:22:43.335402+00:00
Total: 3000 manchetes

  🇯🇵 Japão          982
  🇨🇳 China          921
  🇹🇼 Taiwan         305
  🇰🇷 Coreia do Sul  792

## O que já está no feed (não repita)

  - [china] Chinese companies hunt for access to AI chips in cat-and-mouse game with US
  - [china] Lutnick, Commerce Department Deputies Presided Over Lax Enforcement of Flow of Chips to China, Sources Say — W
  - [japan] International Transactions in Securities (Weekly; based on reports from designated major investors)
  - [taiwan] TSMC confirms new $22.6 billion factory in Texas
  - [taiwan] TSMC confirma nova fábrica de US$ 22,6 bilhões no Texas
  - [taiwan] Apple, AMD, Broadcom and Qualcomm cheer TSMC's 2nm Texas fab. Nvidia is missing
  - [taiwan] TSMC Announces Plan To Build And Operate An Advanced Semiconductor Fab In Texas
  - [china] Trump tells Reuters he is open to AI safeguards if China agrees; trade truce uncertain
  - [china] China Says Trump Vowed to ‘Cooperate’ on Chips at Xi Dinner
  - [japan] Neither fiscal collapse nor national debt collapse...The "real risks" that await Prime Minister Takaichi's "re
  - [japan] Well, the Financial Services Agency will also see it as a problem... If the interest rate is 4%, the interest 
  - [japan] Kyocera President Sakushima talks about the path to doubling profit margins and improving ROE, and rebuilding 
  - [japan] The "28-year cliff" approaching, with daily sales on a "shrinking balance" and Tohan on an "expansion path", t
  - [korea] Samsung Stocks Rise 1.34% in Seoul as Chip Export Hopes Offset Heavy Foreign Selling
  - [japan] Bank of Japan holds monetary policy meeting, final decision on interest rate hike expected
  - [japan] SoftBank Group Stocks Jump 7.23% in Tokyo as AI Holdings Rebound With Chip Shares
  - [japan] JPMorgan, Bank of America to help finance US chip plants, Nikkei reports
  - [japan] JPMorgan, BofA to lend to NY semiconductor plants covered under U.S.-Japan deal - Nikkei
  - [japan] JPMorgan, BofA to lend to NY semiconductor plants covered under US-Japan deal - Nikkei
  - [taiwan] TSMC Stocks Climb 3.79% After Texas Confirms $22.6 Billion Brazos County Chip Campus
  - [japan] Japan's JX Advanced Metals wants to escape copper price trap with chip investment
  - [korea] Budget retailer Daiso gains ground as inflation-weary Koreans trade down
  - [japan] MPR preview: Bank of Japan’s December meeting
  - [japan] JPMorgan, BofA To Finance $21Bn Japan-Backed Chip Fabs In New York, Nikkei Reports
  - [japan] JPMorgan e Bank of America ajudarão a financiar fábricas de chips em Nova York, informa Nikkei
  - [korea] Samsung Raises U.S. Semiconductor Investment Plans to $133 Billion
  - [korea] Samsung Raises U.S. Semiconductor Investment Plans to $133B
  - [japan] JPMorgan e BofA financiarão fábricas de chips em Nova York, apoiadas pelo Japão, no valor de US$ 21 bilhões, i
  - [japan] JPMorgan, BofA to finance $21 billion Japan-backed chip fabs in New York, Nikkei reports
  - [taiwan] TSMC raises 2nm SRAM cell current by 7% as A14 advances
  - [japan] JPMorgan, BofA to finance $21bn Japan-backed chip fabs in New York
  - [china] Nvidia Stocks Rise 1.68% After Beijing Says Trump Is Willing to Export More Chips
  - [china] AMD Stocks Climb 4.99% as China Readout Lifts Hopes for Wider Chip Exports
  - [korea] Samsung aumentará investimento em chips no Texas para US$ 133 bilhões
  - [korea] Samsung to increase chips investment in Texas to $133 billion
  - [japan] Preview: Forecasters See Japan CPI Continuing to Heat Up in November Report
  - [korea] Samsung lifts Texas chip investment to $133 billion, plans three new fabs
  - [korea] Samsung aumentará investimento em chips no Texas para até US$ 133 bilhões
  - [taiwan] TSMC Commits to $22.6B Texas Chip Project. What It Means for Musk's Terafab. — Barrons.com
  - [taiwan] Commentary: The Taiwan Signal in Trump-Xi Diplomacy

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
      "published_utc": "2026-12-17T00:22:43+00:00",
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

