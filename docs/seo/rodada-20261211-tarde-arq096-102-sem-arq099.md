# Rodada SEO/GEO/AEO — 11/12/2026 à tarde — ARQ-096 a ARQ-102, sem ARQ-099

## Escopo e preservação

Foram auditadas seis fichas: ARQ-096, ARQ-097, ARQ-098, ARQ-100, ARQ-101 e ARQ-102. A ARQ-099 foi deliberadamente excluída por já possuir conteúdo e divulgação verificados; nenhuma republicação foi realizada.

A execução foi somente leitura nos sites públicos. Não houve FTP, deploy, alteração de sitemap, submissão a Search Console/Bing/IndexNow ou postagem social.

| Ficha | Estado confirmado em 11/12/2026 | Pendência / decisão |
|---|---|---|
| ARQ-096 | HTTP 200, TLS válido, canonical próprio, 3.517 palavras, sitemap, logo/menu/WhatsApp, 1 UTM, 2 CTAs de proposta, mobile 390/390 | sem formulário; publicação e hash preservados |
| ARQ-097 | HTTP 200, TLS válido, canonical próprio, sitemap e mobile 390/390 | apenas 280 palavras, 7 links internos, sem logo oficial detectável, formulário, UTM ou CTA; diferenciar da ARQ-095 antes de enriquecer |
| ARQ-098 | HTTP 200, TLS válido, canonical próprio, 3.672 palavras, sitemap, logo/menu/WhatsApp, 1 UTM, 2 CTAs de proposta, mobile 390/390 | sem formulário; publicação e hash preservados |
| ARQ-100 | HTTP 200, TLS válido, 3.350 palavras e mobile 390/390 | canonical incorreto no domínio www, title com Arquindex triplicado, meta truncada, sem logo/WhatsApp/formulário/UTM/proposta e fora do sitemap; issue #166 atualizada |
| ARQ-101 | HTTP 200, TLS válido, canonical próprio, 6.007 palavras, logo/menu/WhatsApp | conteúdo genérico BH, fora do sitemap, sem formulário/UTM/proposta e overflow 512/390; correção CSS simulada 512→390 |
| ARQ-102 | HTTP 200, TLS válido, canonical próprio, sitemap, logo/menu/WhatsApp, 1 UTM, 2 CTAs de proposta, mobile 390/390 | apenas 529 palavras e sem formulário; publicação/divulgação preservadas |

As tabelas de ARQ-096, ARQ-098 e ARQ-102 permanecem em contêiner rolável; o documento mantém `scrollWidth=clientWidth=390`, sem overflow global.

## Evidências

- workflow: `.github/workflows/auditoria-prioridades-20261211-tarde.yml`
- commit: `acccdb9493d4b937708cd7761d310c7403187313`
- execução aprovada: https://github.com/arxazure/arquindex/actions/runs/48838287125
- artefato HTTP `16552470551`, digest `sha256:35a23bb79b87e4661b40b75daa5c082555471dd48868bf693c93131817b7fa7b`
- artefato mobile/desktop `16552545573`, digest `sha256:304d9fc9751a4727b0f74e00c5a213856bdfbba0398de85a836f19c18fea10a6`
- validação CSS de ARQ-101: https://github.com/arxazure/arquindex/actions/runs/48838806232
- commit da validação: `0af65611c44133ed00d006561d4be035a3391c89`
- artefato `16552500984`, digest `sha256:47eef5ac0609accc8d388b3832a7d5a92697df3785782b77714ef3642b2e0026`
- fila atualizada no commit `1bd120a81db7a3ec4fc0ce07cc42a501e757c91d`
- issue #159: comentário `7629263337`
- issue #163: comentário `7629263665`
- issue #166: comentário `7629263990`

## Melhorias verificadas

1. auditoria dedicada das seis URLs, incluindo DNS, SSL, HTTP, canonical, metadados, identidade, robots, sitemap, links, CTA, formulário e mobile/desktop;
2. correção CSS mínima de ARQ-101 validada em simulação: 512/390 passou para 390/390, com os três `.trust-card` empilhados;
3. fila e issues atualizadas com antes/depois, commits, workflows, artefatos, digests e estado.

A correção simulada não foi publicada porque a origem/template e o backup restaurável da ARQ-101 não estão comprovados.

## Deduplicação e divulgação

ARQ-102 preserva o registro anterior:

- hash: `sha256:1b66385ed04e210c1ca22a4ff28740d2f32e10a4104c841e50e60f3e5c89603d`
- Instagram: `17912603334506729`
- LinkedIn: `urn:li:share:7519726214916313088`
- Google Business: `8683592038654414914`, ainda registrado como `PROCESSING`, sem inferir estado final.

ARQ-096 e ARQ-098 mantiveram hashes e publicações GitHub+FTP já registrados. ARQ-099 permaneceu preservada conforme `docs/seo/registro-arq099-20261018.md`. Nenhuma peça nova foi criada porque não houve novo material publicado.

O radar editorial de 11/12/2026 já tratou as fontes recentes; não foi criado artigo concorrente ou repetido.

## Sitemap, submissões e resultados

Nenhuma URL nova ou corrigida foi publicada. Portanto, nenhum sitemap foi alterado e nenhuma submissão foi enviada. Não se inferem indexação, posição, conversão ou leads.

## Inventário dos 56 subdomínios

O inventário não foi repetido nesta rodada. Mantém-se a cobertura parcial comprovada: 55 entradas NXDOMAIN e `adequacaolgpd.arquindex.com.br` com HTTP 200 e canonical para o site principal, sem comprovação como publicação autônoma. Não se declara cobertura nova ou total.
