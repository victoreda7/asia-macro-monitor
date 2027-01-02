atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2027-01-02T10:12:47.219282+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1037
  🇨🇳 China          992
  🇹🇼 Taiwan         299
  🇰🇷 Coreia do Sul  672

## O que já está no feed (não repita)

  - [japan] [Iran situation] What is the impact on the Japanese economy? Accelerated depreciation of the yen will further 
  - [taiwan] Taiwan President Lai Says ‘Taiwan Is Taiwan, and China Is China’ in Rebuke to Trump’s Chip Remarks
  - [china] China vows countermeasures over US car ban as Chinese exports surge
  - [taiwan] ‘The TSMC of Korean real estate’: How Taewon CI&D turns buyer doubt into sellouts
  - [china] EUA restringem o acesso da China a chips de IA após escândalo envolvendo a Nvidia
  - [taiwan] Manufacturing sector in fast-growth mode still, but challenges loom: TIER
  - [japan] Komei representative Okamoto regarding consumption tax reduction “immediately take measures to prepare for the
  - [japan] Sales begin for the first time at department stores, increasing number of food lucky bags as prices continue t
  - [korea] Bank of Korea freezes base interest rate for 8 consecutive times... "Uncertainty still remains despite slowing
  - [korea] SK hynix CEO warns against complacency as AI memory race heats up
  - [china] US chip curbs on China set to become law, risking renewed trade tensions
  - [japan] [January bond schedule] Even if the Bank of Japan raises interest rates, the interest rate on "government bond
  - [japan] Metaplanet Shareholders Approve Capital Reduction to 1 Yen, Moving 55.6 Billion Yen to Surplus
  - [korea] South Korea’s 2026 exports top $1 trillion, with global No. 4 in sight
  - [japan] Search results for "Bank of Japan 3 times for the first time in 37 years"
  - [japan] Sony, Hitachi, others join to nurture Japanese chip design engineers
  - [china] US restrictions on chip exports to China are expected to become law, which could spark new trade tensions
  - [china] US restrictions on chips for China expected to become law and could reignite trade tensions
  - [china] ICE detainee speaks, Jacky Liang funeral, Labubu under fire: 7 US-China relations reads
  - [taiwan] Taiwan dollar slumps almost 5% against U.S. dollar in 2026
  - [china] China calls on AI developers to ‘control extreme risks’
  - [china] Morningstar names its top China auto stock as 2027 EV subsidies extended
  - [korea] South Korea's Exports Hit $1.1931 Trillion, Likely Ranking Fourth Globally
  - [korea] SK Hynix targets memory cheaper than DRAM, faster than NAND
  - [korea] South Korea's Exports Set for Growth in 2027, but Semiconductor Reliance Is a Challenge
  - [china] Chinese court declares Evergrande onshore unit bankrupt
  - [japan] Japan, After Pouring Billions Into Chip Plants, Turns to the Missing Link: Design Talent
  - [china] Key facts: AMD revenue up 45%, adjusted EPS up 74%; China shipments expected immaterial in 2027
  - [korea] Key facts: ASML's $7 billion DUV order from SK Hynix; U.S. rules threaten China shipments
  - [taiwan] TSMC contributes 48% of Taiex's 9,871-point gain in 2026
  - [korea] (3rd LD) S. Korea's monthly exports hit US$141.3 bln in Dec. on record chip sales
  - [china] What’s the next step for Hong Kong as it grows into an offshore yuan hub?
  - [taiwan] TSMC's U.S. investment shows Taiwan is distinct from China: Lai
  - [korea] AI drives South Korea's exports to exceed US$1 trillion for the first time in 2026, estimated to rank fourth i
  - [japan] Japan’s Takaichi Vows to Boost Economy Through Fiscal Policy
  - [korea] Korea's monthly exports hit $141.3b in December on record chip sales
  - [korea] South Korea's Exports Hit Record in 2026 on Chip Boom — WSJ
  - [korea] South Korea's consumer price inflation rate rises 2.7%, the highest level in three years...Oil prices rise due
  - [korea] (2nd LD) S. Korea's monthly exports hit US$141.3 bln in Dec. on record chip sales
  - [korea] South Korea Exports Rise for 19th Month as Chip Boom Endures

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
      "published_utc": "2027-01-02T10:12:47+00:00",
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

