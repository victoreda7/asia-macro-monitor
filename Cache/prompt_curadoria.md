atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-07T03:12:43.944987+00:00
Total: 3000 manchetes

  🇯🇵 Japão          947
  🇨🇳 China          921
  🇹🇼 Taiwan         316
  🇰🇷 Coreia do Sul  816

## O que já está no feed (não repita)

  - [japan] Finance Minister Katayama: Consumption tax reduction bill "Supports the maximum 280,000 検 when introducing gol
  - [taiwan] Taiwan stocks crash 5% as Nvidia reviews chip shipments
  - [china] Ex-Merkel adviser on how to avoid an EU-China trade war
  - [japan] <Data Pitfalls> We cannot accept the Bank of Japan's assertion that the reason for sluggish consumption is "po
  - [korea] Nomura Cuts Samsung, SK Hynix Targets to 590,000 Won and 3.8 Million Won
  - [taiwan] Taiwan shares slide as Nvidia shipment review deepens AI concerns
  - [korea] South Korean won outperforms Asian currencies
  - [korea] Cosmax chairman earns top industry medal, hits $300m in exports
  - [japan] Battle of the defense budget: ``If it's 60 trillion yen over five years, will the Ministry of Finance win? If 
  - [korea] Sti Co Wins 96.5 Billion Won Order To Supply Semiconductor Manufacturing Equipment To Samsung Electronics
  - [china] John Kennedy Isn't Letting Howard Lutnick Off the Hook Over Nvidia's China Chip Controversy: 'Some Explaining 
  - [korea] KT&G wins $900m export award on record overseas cigarette sales
  - [korea] Kornic Automation Co Wins 11 Billion Won Order On Semiconductor Clean Shipping Automation System
  - [china] The central bank launched a 340.5 billion yuan overnight reverse repurchase operation on December 7_Company Ne
  - [korea] In the aftermath of the base interest rate hike, bank deposit interest rates 'float'... Re-entering the 4% dep
  - [china] CHINA PBOC CONDUCTS CNY340.5 BLN VIA O/N REVERSE REPO MON
  - [china] Central Bank: On December 7, it launched a 340.5 billion yuan overnight reverse repurchase operation
  - [korea] Battery manufacturer LG Energy Solution suspends operations at its factories worldwide due to cyber attack
  - [japan] Japan's Don Quijote owner pushes low-priced food as inflation hits shoppers
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7073 MON VS 6.7050
  - [taiwan] Taiwan Stocks Tumble 5% as Nvidia Reviews Chip Shipments
  - [china] The central bank launched a 340.5 billion yuan overnight reverse repurchase operation today
  - [japan] Euro Seen as Better Way to Bet on Yen's Recovery — Market Talk
  - [china] China Banking Corp Announces Demise Of Gilbert U. Dee, Chairman Emeritus
  - [taiwan] Nitto Denko invests JPY42 billion in semiconductor substrates for AI smartphones
  - [taiwan] Compal and ASUS deny report that Nvidia halted their AI server shipments
  - [japan] International Reserves/Foreign Currency Liquidity (as of the end of November 2026)
  - [japan] Monetary Base and the Bank of Japan's Transactions (Nov.)
  - [japan] Bank of Japan's Transactions with the Government (Nov.)
  - [japan] Market Operations by the Bank of Japan (Nov.)
  - [china] Offshore Yuan Traders Boost Hedges as Rally Faces Reversal Risk
  - [japan] The ``biggest risk'' of the ``high market growth strategy'' that supports the ``AI market second act''; 2027 w
  - [china] China AI Gap With US Likely to Widen on New Chip Curbs, BI Says
  - [japan] If the AI ​​bubble bursts, it will be the biggest collapse in history... The scale will exceed the railway and
  - [china] China's economy in 2027 as envisioned in Shanghai: Are robots and AI supporting export-based growth and produc
  - [japan] Draft beer costs 300 yen, yakitori costs 110 yen...Why the Bangladeshi-born owner of the "Cheap Izakaya" in Ju
  - [japan] Fukuoka FG President Goto reveals the odds of success in the rapid expansion of "Vary" and a reversal of the d
  - [china] EU imposes emergency import restrictions on hybrid cars...Up to 190,000 units made in China, Japan also subjec
  - [korea] South Korean Worker’s 10 Million Won Raise Lost to Mortgage and Taxes
  - [china] China's trend inflation turns negative, IMF research shows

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
      "published_utc": "2026-12-07T03:12:44+00:00",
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

