# Rodada SEO/GEO/AEO — 30/11/2026 — tarde

## Escopo e limites

- Fichas auditadas: ARQ-175 a ARQ-180 (6 URLs).
- Verificações: DNS, TLS/SSL, HTTP, canonical renderizado, title, H1, meta description, mobile/desktop, robots, sitemap, links internos, conteúdo, identidade, WhatsApp/CTA e formulários.
- Alterações de produção: **zero**. As páginas estão publicadas, mas não houve comprovação nesta rodada dos document roots e backups restauráveis para novas alterações via FTP.
- Republicação/divulgação: **zero**. As seis fichas já tinham histórico; hashes e commits foram preservados. Não houve novo material útil com hash distinto.
- Search Console, Bing e IndexNow: nenhum envio; nenhuma indexação, posição ou lead é afirmado.
- Inventário de 56 subdomínios: referência preservada em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`; não foi alegada nova varredura integral.
- ARQ-007 e ARQ-099: não alteradas nem republicadas.

## Evidências

| Verificação | Run | Commit | Artefato | Digest |
|---|---|---|---|---|
| Auditoria HTTP/SEO | [46475756300](https://github.com/arxazure/arquindex/actions/runs/46475756300) | [89683a03](https://github.com/arxazure/arquindex/commit/89683a03f4ea8dec766fd2a701e1ff2fdd54e7c9) | `auditoria-prioridades-20261130-tarde` (15403464229) | `sha256:79f9fd34ea76aaa6b3c571b916b7bd50c1c1832e7006ae16a57aa842972255fd` |
| Mobile/desktop | [46475753083](https://github.com/arxazure/arquindex/actions/runs/46475753083) | [806d1c86](https://github.com/arxazure/arquindex/commit/806d1c86cce05190225e1a2094dc232a39b714c8) | `validacao-mobile-prioridades-20261130-tarde` (15404832836) | `sha256:6f7bb4a9374b78f4fca065b39d16821d40745445da251124ecce61ec00a63c54` |
| Canonical renderizado | [46475749250](https://github.com/arxazure/arquindex/actions/runs/46475749250) | [7fbfe455](https://github.com/arxazure/arquindex/commit/7fbfe455841544202741dd178ce7dc557ef42e1e) | `canonical-dinamico-20261130-tarde` (15403744525) | `sha256:b05de12d3c55ec2f2d663bdcdc7708b3aee793468b87f8e083d79f165a3c4c34` |

Os três jobs terminaram com sucesso.

## Resultado por ficha

| Ficha | Resultado comprovado | Pendências |
|---|---|---|
| ARQ-175 | HTTP 200; canonical própria; title de preços; `index,follow`; 5.792 palavras; identidade, WhatsApp e 390/390 | H1/meta ainda genéricos; sem formulário; sitemap não lista a raiz; não publicar preço sem validação |
| ARQ-176 | HTTP 200; canonical própria; title/H1/meta específicos; `index,follow`; 3.384 palavras; 3 artigos; 2 JSON-LD; identidade, WhatsApp e 390/390 | Sem formulário; sitemap não lista a URL; diferenciar de inventário/mapa de dados |
| ARQ-177 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 5.805 palavras; identidade, WhatsApp e 390/390 | Sem formulário; sitemap não lista a raiz; sobreposição com dados/compliance |
| ARQ-178 | HTTP 200; canonical própria; title/H1/meta específicos; `index,follow`; 390 palavras; identidade, WhatsApp e 390/390; sitemap contém a raiz | Sem formulário; manter transparência de guia independente/ausência de afiliação |
| ARQ-179 | HTTP 200; canonical própria; title “Como funciona”; `index,follow`; 5.872 palavras; identidade, WhatsApp e 390/390 | H1/meta iguais à ARQ-180; sem formulário; sitemap não lista a raiz |
| ARQ-180 | HTTP 200; canonical própria; `index,follow`; 5.856 palavras; identidade, WhatsApp e 390/390 | Title/H1/meta e conteúdo sobrepostos à ARQ-179; sem formulário; sitemap não lista a raiz |

A auditoria simples sinalizou mojibake, mas o navegador confirmou `UTF-8` correto nas seis páginas; o alerta não foi tratado como defeito real.

## Até três melhorias substanciais registradas

1. Fila de 238 fichas atualizada, removendo ações obsoletas de provisionamento DNS das páginas já públicas e preservando hashes/backups: commit [d0742d26](https://github.com/arxazure/arquindex/commit/d0742d266b89d5e87e478e9fdea06814a14bdb86).
2. Sobreposição ARQ-179/180 isolada na [issue #179](https://github.com/arxazure/arquindex/issues/179), com separação recomendada entre página pilar comercial e resposta informacional “quando contratar”.
3. Cinco ausências de sitemap adicionadas sem duplicação à [issue #177](https://github.com/arxazure/arquindex/issues/177#issuecomment-7286694908); ARQ-178 foi excluída por já estar listada.

## Integridade

- IDs únicos: **238**.
- ARQ-175 a ARQ-180 aparecem exatamente uma vez no início de registro.
- Hashes, commits e backups anteriores preservados.
- Nenhuma nova página, preço, oferta, caso, post social ou afiliação foi inventada.
- Nenhum deploy ou submissão foi declarado.

## Próximos passos seguros

1. Mapear os document roots e backups de ARQ-179/180; reescrever com intenções distintas, autoria, fontes, 1–3 links contextuais e CTA verificável.
2. Confirmar ofertas e preços atuais de DPO e digitalização antes de publicar valores.
3. Incluir cinco URLs nos sitemaps após backup; validar XML, HTTP 200, robots e canonical.
4. Após deploy confirmado, retestar 390/1440, conteúdo, CTA e sitemap; submeter somente por integração autorizada, guardando a resposta.

## Estado

Rodada concluída com cobertura **parcial**: 6/238 fichas. O inventário consolidado dos 56 subdomínios foi apenas referenciado, não reexecutado integralmente. Não houve alteração FTP, deploy, divulgação, submissão ou comprovação de indexação, posição ou leads.
