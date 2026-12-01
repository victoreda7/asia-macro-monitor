atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-01T00:22:43.676378+00:00
Total: 3000 manchetes

  🇯🇵 Japão          996
  🇨🇳 China          946
  🇹🇼 Taiwan         344
  🇰🇷 Coreia do Sul  714

## O que já está no feed (não repita)

  - [korea] S. Korea's monthly exports hit $121.6b in Nov. on record chip sales
  - [china] Guangdong HEC's Key Shareholder, Affiliate Raise Stake For 1.38 Bln Yuan
  - [korea] South Korea's Exports Top $1 Trillion for First Time as Chip Shipments Surge
  - [korea] South Korea trade balance grows more than expected in Nov on AI-fueled exports
  - [japan] Japan Q3 corporate capex up 5.4% yr/yr, points to solid domestic demand
  - [japan] Japan Q3 corporate capex up 5.4% y/y, finance ministry says
  - [korea] The government's tax reform plan, which applies the basic real estate tax deduction for single-famil..
  - [china] Nvidia's Blackwell discovery in China puts Taiwan's AI server supply chain under scrutiny
  - [japan] JAPAN OCT JOBLESS RATE FLAT AS JOB CUTS/RETIREMENTS ARE UNCHANGED FROM SEPT; QUITS FOR OTHER WORK UP, MORE PEO
  - [japan] JAPAN OCT EMPLOYMENT Y/Y RISE AS HIRING INCREASES IN HEALTHCARE/WELFARE, EDUCATION/LEARNING SUPPORT, TRANSPORT
  - [japan] Unemployment rate remained flat at 2.4% in October Ministry of Internal Affairs and Communications
  - [japan] JAPAN OCT EMPLOYMENT UP 350,000 Y/Y AT 69.00 MILLION FOR 3RD STRAIGHT RISE, AFTER RISING 330,000 IN SEPT
  - [japan] JAPAN OCT S/A UNEMPLOYMENT RATE 2.4% (SEPT 2.4%); MEDIAN FORECAST 2.4% (RANGE: 2.4% TO 2.5%)
  - [japan] Strengthening export controls for NVIDIA AI semiconductors
  - [china] China’s Wealth Products Face Redemption Pressure as Developer Debt Fears Mount
  - [china] US Warns on Rising Risks as China Rules Target Supply Chains
  - [japan] Iwaki Credit Union, which has been rocked by scandals, faces a headwind from rising interest rates, and is at 
  - [japan] “Are employment support businesses really evil?” Companies that use them, experts, and businesses engage in he
  - [japan] How will food tax cuts affect supermarkets? Why President Life asserts that "opportunistic price increases wil
  - [china] US warns companies of rising business risks in China ahead of Trump-Xi summit
  - [japan] Ruling party: “Reducing the number of seats and enacting consumption tax reduction” Opposition party: “Pursue 
  - [japan] Applied Materials Stocks Climb 3.49% as Chip-Equipment Makers Rally From Tokyo to Wall Street
  - [japan] Advantest Stocks Jump 6.00% as Chip-Test Leader Helps Push Nikkei Above 60,000
  - [taiwan] TSMC Stocks Climb 4.19% as Foundry Share Hits 75% Before Trump's Arizona Visit
  - [china] Nvidia tightens export controls to prevent diversion of chips to China
  - [korea] Samsung Electronics Stocks Jump 7.04% as Kospi Posts 6% Surge
  - [korea] SK hynix Stocks Soar 11.44% as Buyback Doubles and Seoul Rallies
  - [japan] Japan To Extend Autonomous Vehicle Recalls To AI Developers, Nikkei Reports
  - [china] Athens Trial Opens in $895 Million Chinese Import Tax Fraud Probe
  - [japan] Consumption tax reduction bill Legislature “Prime Minister Takaichi will attend and ask questions” Continue di
  - [korea] Samsung faces possible export ban of certain Galaxy S25 smartphones to U.S. over patent infringement
  - [japan] Japan to extend autonomous vehicle recalls to AI developers
  - [korea] Why did Micron, SK Hynix and SanDisk shares rise on Monday?
  - [korea] Why are Micron, SK Hynix and SanDisk stocks rallying on Monday?
  - [china] Nvidia Faces Fresh Scrutiny Over China Chip Sales
  - [korea] TLH, Advocates & Solicitors Advises Government of Andhra Pradesh on Kia India’s Second Manufacturing Facility
  - [china] Nvidia Faces Fresh China Chip Scrutiny as Gigabyte Traces Servers to Malaysia
  - [china] China to impose export controls on certain robots
  - [japan] Extension and expansion of tax-exemption measures for donations of funds for home purchase approved, Liberal D
  - [japan] Prime Minister Takaichi: “Coordination with opposition parties towards enactment of consumption tax reduction 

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
      "published_utc": "2026-12-01T00:22:43+00:00",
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

