atualizar noticias asia

Você vai completar o feed do Asia Macro News Monitor com as manchetes macro
que a coleta automática não pegou. O automático é bom em wires e fraco em
portal oficial sem RSS — fiscal japonês, comunicado do PBoC, CBC e BOK são os
buracos recorrentes.

## Estado atual do feed

Última coleta: 2026-12-04T00:42:53.093027+00:00
Total: 3000 manchetes

  🇯🇵 Japão          976
  🇨🇳 China          929
  🇹🇼 Taiwan         303
  🇰🇷 Coreia do Sul  792

## O que já está no feed (não repita)

  - [korea] Seoul shares start sharply higher on chip gains
  - [china] The central bank launched an 800 billion yuan buyout reverse repurchase operation today; Pan Gongsheng: Furthe
  - [china] Jiemian Morning Post | The central bank will launch an 800 billion yuan buyout reverse repurchase operation; D
  - [japan] "Prices in Japan are high." Belgian tourists were surprised by the cost. Google highly praised the spectacular
  - [japan] Economic 'fundamentals' don't warrant yen intervention: McGeever
  - [china] The central bank will launch an 800 billion yuan buyout reverse repurchase operation
  - [china] 800 billion yuan! The central bank increases medium-term liquidity provision
  - [japan] Dollar on five-day win streak, yen on watch after Bessent and Katayama call
  - [japan] Japan’s Waning Power to Defend Yen Raises Intervention Bar
  - [china] Nvidia CEO tells the Senate he believes the company's chips are being smuggled into China
  - [china] Nvidia CEO tells Senate he believes company’s chips are being smuggled to China
  - [japan] Finance Minister Katayama meets with Secretary Bessent, agreeing to be highly cautious on foreign exchange iss
  - [china] The central bank launches 800 billion yuan buyout reverse repurchase operation
  - [japan] Dollar sweeps to 21-month peak, as Tokyo sparks yen intervention alert By Investing.com
  - [japan] Bitcoin tumbles on security fears; US, Japan pledge yen cooperation
  - [china] The central bank launches 800 billion yuan buyout reverse repurchase today
  - [china] China’s Margin Borrowing Tops 2.2 Trillion Yuan After Rule Change
  - [china] Sen. Britt Spars With Huang Over Chip Sales to China — WSJ
  - [japan] Treasury's Bessent, Japan Finance Minister Katayama Discuss Yen Outlook
  - [japan] Japan, US finance chiefs affirm currency vigilance as yen weakens
  - [japan] Bessent, Katayama Discuss Markets in Call After Latest Yen Drop
  - [china] MP Materials Says Seeing Strong Interest From Humanoid & Robotics Customers Amid China Export Controls - Deuts
  - [china] Huang: 'I Do Believe' Nvidia Chips Were Smuggled to China — WSJ
  - [china] Jensen Huang returns to hot seat over Nvidia's chip sales to China
  - [japan] Japan, US finance chiefs reaffirm FX cooperation as yen slumps
  - [china] Jensen Huang in US Congress grilling over Nvidia China chip sales, Alice Huang affair
  - [japan] “Prime Minister Takaichi asked me to help him take down the Ministry of Finance.” Liberal Democratic Party mem
  - [china] UBS Sees Full US-China Tech Decoupling As Unlikely Amid Nvidia AI Chip Scrutiny, Favors Select Tech Leaders
  - [china] China Chip-Smuggling Concerns Date Back to Biden Administration — WSJ
  - [china] Explainer-Nvidia faces new congressional push to curb China’s access to AI chips
  - [japan] Dollar rallies on Fed rate hike bets; holds above 160 yen
  - [china] China Central Bank Chief Touts Sound Financing for Nation’s AI
  - [korea] [At Gwanghwamun/Jimin-gu] Unfinished base interest rate increase… We need to prepare for the era of 8% per yea
  - [china] The central bank announced that it will carry out an 800 billion yuan buyout reverse repurchase operation
  - [japan] Yen Climbs Amid Rising Intervention Risks
  - [korea] S.Korean investors target niche Japanese stocks as weak yen sweetens buying power
  - [china] The People's Bank of China will launch an 800 billion yuan buyout reverse repurchase operation
  - [china] People's Bank of China: Will operate 800 billion yuan buyout reverse repurchase
  - [japan] Bitcoin selloff drives haven demand into gold, silver, bonds and yen
  - [china] Central Bank: Launching 800 billion yuan buyout reverse repurchase operation on December 4 with a period of 3 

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
      "published_utc": "2026-12-04T00:42:53+00:00",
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

