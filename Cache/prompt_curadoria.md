atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-11-30T14:52:50.913484+00:00
Total: 3000 manchetes

  🇯🇵 Japão          996
  🇨🇳 China          943
  🇹🇼 Taiwan         347
  🇰🇷 Coreia do Sul  714

## O que já está no feed (não repita)

  - [korea] TLH, Advocates & Solicitors Advises Government of Andhra Pradesh on Kia India’s Second Manufacturing Facility
  - [china] Nvidia Faces Fresh China Chip Scrutiny as Gigabyte Traces Servers to Malaysia
  - [china] China to impose export controls on certain robots
  - [japan] Extension and expansion of tax-exemption measures for donations of funds for home purchase approved, Liberal D
  - [japan] Prime Minister Takaichi: “Coordination with opposition parties towards enactment of consumption tax reduction 
  - [korea] SK hynix shares skyrocket, what you need to know
  - [japan] Bank of Japan Governor Ueda includes additional interest rate hikes at next policy meeting... wary of upward t
  - [japan] Floating mortgage interest rates raised by two banks
  - [korea] SK Hynix Plans Ohio Chip Fab, Potentially Putting Intel's Delayed Campus To Use: Report
  - [china] NZ Dollar Falls After Chinese PMI Data
  - [china] The Logistics Report: New Tariffs Test U.S.-China Trade Truce — WSJ Newsletter
  - [korea] There will be a wider way to reduce the burden of comprehensive real estate taxes on couples who own..
  - [japan] BOJ's Ueda suggests further rate hikes likely | NHK WORLD-JAPAN News
  - [japan] BOJ's Ueda suggests further rate hikes likely
  - [japan] Bank of Japan Governor says he will raise interest rates “appropriately, including at the December meeting”, n
  - [japan] Japan's October oil imports rise 4.4%, helped by higher US supplies
  - [china] Hubei Heyuan Gas Plans To Invest About 530 Million Yuan In Project
  - [china] The 10-Point: Xi Jinping's Tightening Grip Immobilizes China's Government — WSJ Newsletter
  - [taiwan] The New Taiwan dollar depreciated by 4.68 cents in November. Central Bank: The depreciation is not due to the 
  - [japan] "The economy is recovering moderately." Bank of Japan Governor shares his views on the Tokai region's economy.
  - [japan] KKR Announces Tender Offer To Acquire CoCo Ichibanya For Offer Price Set At JPY 1,250/Share
  - [japan] KKR bids JPY 1,250 per share for Japan curry chain Ichibanya
  - [japan] KKR launches tender offer for CoCo Ichibanya at JPY 1,250 per share
  - [japan] USD JPY | US Dollar to Yen Live Rate
  - [japan] Bank of Japan Governor Ueda shows recognition of continuing interest rate hikes, plans to make decisions inclu
  - [japan] Foreign Exchange Intervention Operations (October 29, 2026 – November 26, 2026)
  - [china] Shanghai Fosun Pharmaceutical's Subsidiary Signs Cooperation And Lease Agreements For New Hospital Site
  - [china] Goldman Sees Greater Uncertainty for China’s 2027 Economic Outlook
  - [japan] [When will there be an additional interest rate hike? ] Bank of Japan Governor Ueda gives speech in Nagoya, ``
  - [japan] Bank of Japan Governor says to raise interest rates “appropriate decisions will be made at every meeting inclu
  - [china] Yuanjie Semiconductor Technology's Unit Plans To Invest Up To 1.2 Billion Yuan In Project
  - [taiwan] Hekujin talks about merger, if there is a suitable partner, it does not rule out the possibility of Taiwan cen
  - [taiwan] Taiwan Central Bank: Has No Preset Exchange Rate Target Or Specific Defended Level
  - [japan] BOJ Rate-Rise Expectations Could Support Yen — Market Talk
  - [korea] After $1tr export milestone, Korea Customs Service turns to small exporters
  - [china] Gigabyte Traces Banned Nvidia Chips Reportedly Found in China to Customer in Malaysia
  - [korea] REG - Samsung Electronics Samsung Elec - SMSD - 2026 3Q Interim Business Report
  - [china] The central bank invested a net 289.5 billion yuan at the end of the month, and the seven-day funding rate ros
  - [taiwan] A MediaTek, empresa de desenvolvimento de chips de IA apoiada pela Nvidia, busca empréstimo de US$ 1,4 bilhão 
  - [taiwan] Nvidia-backed AI chip designer MediaTek seeks $1.4 billion loan - Bloomberg News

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
      "published_utc": "2026-11-30T14:52:51+00:00",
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

