atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-18T02:52:44.643637+00:00
Total: 3000 manchetes

  🇯🇵 Japão          1024
  🇨🇳 China          901
  🇹🇼 Taiwan         311
  🇰🇷 Coreia do Sul  764

## O que já está no feed (não repita)

  - [japan] Japan's Nikkei rises as tech shares join global AI rally; BOJ in focus
  - [japan] Bank of Japan to raise policy interest rate to 1.5% “Three rate hikes in one year” for the first time in 37 ye
  - [japan] How serious are you? Is it OK if the Takaichi administration's "de-reflation" budget meets the "touchstone" of
  - [japan] Japan eyes phased corporate tax hike by 2031 to help fund defence spending
  - [korea] South Korea to Supply 260.5 Trillion Won Next Year, 160 Trillion for AI and Chips
  - [japan] Liberal Democratic Party Restoration tax reform outline approved to correct tax revenue disparity between Toky
  - [japan] Japan Core Inflation Likely to Hit 3% in December — Market Talk
  - [korea] What happens during a strike at the Bank of Korea? Are account transfers and base interest rate decisions okay
  - [china] White House Blame Game Shows China's Strong Hand in Chip Export Fight — WSJ
  - [japan] Asian stocks rise after US tech rally, yen frail before BOJ
  - [japan] Ações asiáticas sobem após alta no setor de tecnologia dos EUA; iene fraco antes do BOJ
  - [china] On December 18, the central bank launched a 246.5 billion yuan overnight reverse repurchase operation.
  - [japan] Consumer price index in November increased by 2.6% compared to the same month last year
  - [korea] BOK workers protest government plan to relocate central bank out of Seoul
  - [china] CHINA PBOC CONDUCTS CNY246.5 BLN VIA O/N REVERSE REPO FRI
  - [japan] BOJ Could Hike Again by March Amid Yen Weakness — Market Talk
  - [china] CHINA SETS YUAN CENTRAL PARITY AT 6.7060 FRI VS 6.7087
  - [japan] Japan Inflation Set to Keep Rising, Pressuring Demand — Market Talk
  - [china] Central Bank: On December 18, it launched a 246.5 billion yuan overnight reverse repurchase operation_Stock Ma
  - [china] The central bank launches 246.5 billion yuan overnight reverse repurchase operation
  - [japan] Japan Underlying Inflation Likely to Near 3% Next Year — Market Talk
  - [korea] Bank of Korea team leaders: “Today will be local relocation, tomorrow will we be in charge of base interest ra
  - [japan] Consumer price index rose 2.6% in November
  - [japan] 2 men flee with gold worth 40 mil. yen in Tokyo
  - [korea] Group Loans Drive 1.4 Trillion Won Mortgage Rise at Five South Korean Banks
  - [korea] Bloomberg Economics: “BOK relocation will have no impact on monetary policy”… poses a reliability risk
  - [japan] Yen sags as markets brace for BOJ hike, dollar eyes best run since 2023
  - [japan] Japan Inflation Expected to Accelerate Through Mid-2027 — Market Talk
  - [taiwan] Key facts: TSMC commits to Texas fab; sets Q4 revenue guidance; expects 2026 capital spending
  - [japan] Yen Consolidates Ahead of BOJ's Rate Decision — Market Talk
  - [japan] Japan's core inflation accelerated to 2.6% in November and the market expects the Bank of Japan to raise inter
  - [japan] Japanese bond yields rise, extend weekly gains ahead of BOJ decision
  - [japan] Japan Inflation Points to Faster BOJ Rate Hikes — Market Talk
  - [japan] JGBs Fall Ahead of BOJ Meeting Outcome — Market Talk
  - [japan] [Tokyo Foreign Exchange] Dollar falls to mid-161 yen level = adjustment selling before Bank of Japan results (
  - [japan] Interest Rate (December 17 2026)
  - [japan] Japan’s core inflation accelerates in Nov, reinforcing BOJ rate hike
  - [japan] Japan’s core consumer inflation jumps in November
  - [japan] Bank of Japan to raise rates to 31-year high, signal more hikes
  - [korea] Key facts: SK hynix expects HBM4 to outship HBM3E in Q4; unveils HBM platform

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
      "published_utc": "2026-12-18T02:52:45+00:00",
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

