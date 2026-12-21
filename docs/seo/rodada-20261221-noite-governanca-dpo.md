# Rodada SEO/GEO/AEO — governança, LGPD e DPO

**Data/hora:** 21/12/2026, 20h44–20h47 (Brasília)  
**Escopo:** auditoria somente leitura de 6 URLs; comparação editorial ARQ-094 × ARQ-207; nenhuma escrita em produção.

## Evidência

- Workflow: https://github.com/arxazure/arquindex/actions/runs/50928136389
- Commit do workflow: `c89c8074f01029571e6b715f6fc127440e365054`
- Artefato: `17492039856`
- Digest: `sha256:8b6b879aad1113412dc7b8809ee353b75bce93a7b4af91c14ee98623e3e9bd4b`

## Resultado por URL

| Ficha | Estado técnico | Intenção / conversão | Pendência |
|---|---|---|---|
| ARQ-094 | HTTP 200, TLS 1.3, canonical próprio, 6.056 palavras, sitemap lista a URL, 390/390 e 1440/1440 | title/H1 específicos para contrato, rotina e indicadores; identidade, WhatsApp, 3 links de proposta e 1 UTM | `og:url` aponta indevidamente para `/index-seo.html`; sem formulário |
| ARQ-207 | HTTP 200, TLS 1.3, canonical próprio, 5.861 palavras, 390/390 e 1440/1440 | title/H1/meta genéricos do cluster; identidade, WhatsApp e 1 link de proposta | `og:url` incorreto, fora do sitemap, sem UTM/formulário; publicação social anterior preservada |
| ARQ-179 | HTTP 200, canonical próprio, 5.872 palavras, identidade e mobile válido | intenção “como funciona” ainda usa mesmo H1/meta do cluster | `og:url` incorreto, fora do sitemap, sem UTM/formulário |
| ARQ-180 | HTTP 200, canonical próprio, 5.856 palavras, identidade e mobile válido | candidata a pilar DPO as a Service, mas H1/meta continuam genéricos | `og:url` incorreto, fora do sitemap, sem UTM/formulário |
| ARQ-195 | HTTP 200, canonical próprio, 5.852 palavras, identidade e mobile válido | candidata a pilar LGPD, porém repete H1/meta das páginas DPO | `og:url` incorreto, fora do sitemap, sem UTM/formulário |
| ARQ-213 | HTTP 200, canonical=og:url, 931 palavras, identidade, WhatsApp e 30 links internos | página comercial DPO com preço público “a partir de R$ 399/mês” | preço/oferta não foram confirmados comercialmente; fora do sitemap; alerta automatizado de possível mojibake; sem UTM/formulário |

## Comparação ARQ-094 × ARQ-207

ARQ-094 já oferece o conteúdo específico que faltava ao cluster: contrato, rotina, canais, demandas de titulares, incidentes, responsáveis, limites, frequência e indicadores. ARQ-207 deve manter uma intenção diferente: **quando contratar**, sinais de necessidade, alternativas interno/terceirizado, escopo mínimo, responsabilidades e limites. Copiar a matriz inteira de ARQ-094 criaria sobreposição.

## Decisão arquitetural proposta

- ARQ-180: pilar “DPO as a Service”.
- ARQ-207: “quando contratar DPO terceirizado”.
- ARQ-179: “como funciona a operação do DPO terceirizado”.
- ARQ-094: checklist de contrato, rotina e indicadores.
- ARQ-195: pilar LGPD geral, sem repetir DPO.
- ARQ-213: página comercial legada; não promover preço até confirmação comercial e decisão de destino oficial.

## Melhorias preparadas no repositório

1. Especificação mínima e reversível para ARQ-207: title, H1, meta, resposta direta, FAQ e correção de `og:url`, preservando canonical/URL.
2. Matriz de diferenciação das cinco intenções para reduzir canibalização.
3. Registro persistente desta auditoria e reconciliação parcial do inventário.

## Produção, sitemap e social

- Nenhuma alteração em HTML, FTP, DNS, redirect ou sitemap.
- Nenhum envio ao Search Console, Bing ou IndexNow.
- Nenhuma nova publicação social; ARQ-207 de 19/12 não foi editada, duplicada ou republicada.
- Sem aprovação exata para novo lote em 21/12; recuperação noturna não executada porque não houve falha transitória nem publicação parcial.
- ARQ-099 e ARQ-224 preservadas.


## Capture Site

Revalidado na rodada noturna: projeto `appgprj_6ac67fe07cf881918d15facc73386f57` ativo em Cloudflare, versão 22, URL pública https://arquindex-captura-online.arquindex-ex-2480.chatgpt.site. A sessão continua sem preview, credencial de origem ou papel de edição; nenhuma mudança foi aplicada e não se declarou novo deploy.
