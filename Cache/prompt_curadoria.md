atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-20T03:52:43.951081+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1102
  🇨🇳 China          866
  🇹🇼 Taiwan         312
  🇰🇷 Coreia do Sul  720

## O que já está no feed (não repita)

  - [japan] Three Japanese companies are included in the new US entity export control list | International
  - [japan] Bank of Japan raises policy interest rate to around 1.5% in response to rising prices; homebuyers "caught off 
  - [japan] Bank of Japan raises interest rates, dismay over increased scholarship burden
  - [japan] Bank of Japan's policy interest rate hike affects scholarships by ``7 times more interest rate'' Students in N
  - [korea] The Bank of Korea reveals its base interest rate projections for next year… Should we start with ‘austerity’?
  - [japan] Hiroyuki says of the Bank of Japan's decision to raise interest rates, ``It's not stagflation: recession + sus
  - [japan] The “defense bond” trap hidden in the Takaichi administration’s “disarmament budget” (weekly pre-NEWS)
  - [china] China’s mine-to-port supply chain in Peru opens direct channel for major minerals
  - [japan] [Additional interest rate hike by the Bank of Japan] What are the “unexpected assets” that people who will win
  - [korea] North Korean leader Kim makes 'important speech' at plenary meeting, KCNA reports
  - [japan] [Retail Price Statistics] Golf playing fees in the Tokyo wards will be 15,732 yen per person in October 2026, 
  - [china] Creditors oppose another postponement of bond redemption for major Chinese real estate company Vanke, which is
  - [taiwan] Foxconn interview, part 3: can Taiwan become quantum's TSMC?
  - [japan] Japanese companies issue record $160bn in foreign-currency bonds
  - [taiwan] Taiwan to Investigate Firms Sanctioned by US Over Chip Diversion
  - [taiwan] Taiwan to Probe Firms Sanctioned by US Over Chip Diversion
  - [japan] The Bank of Japan raised interest rates on December 18th. The interest rate for depositing 1 million yen in a 
  - [china] Howard Lutnick Grilled Over Nvidia’s China Chip Sales, Jassy Warns Of NYC Exit, Musk Maps Out Grok’s Next Mode
  - [japan] Japan to Give Ukraine $3.5 Billion in Budget Aid, Zelenskyy Says
  - [taiwan] Taiwan to investigate U.S.-blacklisted firms over alleged AI chip smuggling
  - [japan] U.S. Department of Commerce adds three AI-related Japanese companies to export restrictions
  - [japan] Interest rate hike decision: home buyers ``unexpected''
  - [taiwan] Taiwan suppliers face shipment delays, rising costs amid tighter U.S. scrutiny
  - [china] Reliance Industries dissolves China-based subsidiary Radisys Shanghai
  - [korea] Sejong Chamber of Commerce, “We actively welcome discussions on relocating the Bank of Korea’s headquarters to
  - [taiwan] Take 'Made in Taiwan' literally, Taiwan says after Trump chip remarks
  - [korea] Stable flow around 1,300 won/dollar in 2027... Bank of Korea base interest rate 3.5%
  - [japan] FY2017 budget has a deficit of 2.6 billion yen Japan Football Association (Jiji Press)
  - [taiwan] Experts on the U.S.'s addition of export control lists: It may increase shipment delays of components and serv
  - [china] Key facts: NVIDIA revenue rose 103%; some China chips halted; Trump says dispute resolved
  - [china] Kevin O’Leary Warns Excessive AI Regulation Could Hand China an Edge Over US, Defends Sale of Older AI Chips t
  - [japan] "Please do it responsibly"...Prime Minister Abe scolds Bank of Japan Governor Shirakawa at advisory meeting Ro
  - [korea] BIS, Bank of Korea responds to Sejong relocation controversy by saying, “Central bank independence, monetary p
  - [korea] In fact, the controversy over the transfer of the Bank of Korea became official… BIS “Central bank independenc
  - [korea] BIS, the ‘central bank of central banks’, responds to the controversy over the relocation of the Bank of Korea
  - [japan] Japan Football Association's FY27 budget is expected to be in deficit for the second year in a row Financial s
  - [japan] Japan Football Association's FY27 budget is expected to be in the red for the second year in a row Financial s
  - [korea] ‘The world’s central bank’ BIS responds to the controversy over the relocation of the Bank of Korea by saying,
  - [korea] BIS “Central bank independence is the institutional basis for protecting monetary policy”
  - [korea] Central bank independence is to protect monetary policy amid controversy over BIS and BOK relocation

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
      "published_utc": "2026-12-20T03:52:44+00:00",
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

