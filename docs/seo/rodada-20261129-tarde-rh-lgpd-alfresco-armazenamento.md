# Rodada SEO/GEO/AEO — 29/11/2026 — tarde

## Escopo e limites

- Fichas auditadas: ARQ-157 a ARQ-162 (6 URLs).
- Verificações: DNS, TLS/SSL, HTTP, canonical renderizado, title, H1, meta description, viewport/mobile, robots, sitemap, links internos, conteúdo, identidade, WhatsApp/CTA e formulários.
- Alterações de produção: **zero**. Não houve comprovação, nesta rodada, do document root e do backup restaurável dos arquivos que precisariam ser alterados via FTP.
- Publicação/divulgação: **zero**. As seis fichas já tinham publicação registrada; hashes anteriores foram preservados e não houve novo material útil que justificasse republicação.
- Search Console, Bing e IndexNow: nenhum envio realizado; nenhuma indexação, posição ou lead é afirmado.
- Inventário de 56 subdomínios: referência preservada em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`; não foi alegada nova varredura integral nesta rodada.
- ARQ-007 e ARQ-099: não alteradas nem republicadas.

## Evidências executadas

| Verificação | Run | Commit do workflow | Artefato | Digest |
|---|---|---|---|---|
| Auditoria HTTP/SEO | [46290589368](https://github.com/arxazure/arquindex/actions/runs/46290589368) | [07fe5eba](https://github.com/arxazure/arquindex/commit/07fe5eba2eb9dfb2762244ce598cae445c49d72c) | `auditoria-prioridades-20261129-tarde` (15321747642) | `sha256:b191775be962ace5223c0bbb00633ab48d9706985d6fa5de450afc44253ae119` |
| Mobile/desktop | [46290590268](https://github.com/arxazure/arquindex/actions/runs/46290590268) | [77aae2e7](https://github.com/arxazure/arquindex/commit/77aae2e7ea658b87aba3adf32e4b0ec444f712c8) | `validacao-mobile-prioridades-20261129-tarde` (15321448538) | `sha256:895c21bf978e3f0c98d8ef7523df44f6bb3b9c44e4578ed6569b5fce2793c458` |
| Canonical renderizado | [46290587746](https://github.com/arxazure/arquindex/actions/runs/46290587746) | [6032b13a](https://github.com/arxazure/arquindex/commit/6032b13ae8351a01438e40b880198a54a7fe8c8f) | `canonical-dinamico-20261129-tarde` (15321623305) | `sha256:c9c13a40d94727d11ccaf2e6ec0cb29942258126f8ee9d1c3cadee85289abddc` |

Os três jobs terminaram com sucesso.

## Resultado por URL

| Ficha | Resultado comprovado | Pendência |
|---|---|---|
| ARQ-157 | HTTP 200; DNS `177.234.150.42`; TLS 1.3 válido; canonical própria; title/H1/meta; `index,follow`; 5.850 palavras; 86 links internos; logo, menu e WhatsApp; 390/390 e 1440/1440 | Sem formulário; sitemap 200 não lista a raiz; aprofundamento só com conteúdo original verificável |
| ARQ-158 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 5.870 palavras; identidade e WhatsApp; 390/390 | Sem formulário; sitemap não lista a raiz; diferenciar entregáveis LGPD sem prometer conformidade automática |
| ARQ-159 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 5.786 palavras; identidade e WhatsApp; 390/390 | Sem formulário; sitemap não lista a raiz; diferenciação Alfresco deve usar arquitetura, migração, piloto e recuperação comprováveis |
| ARQ-160 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 6.040 palavras; 103 links internos; identidade e WhatsApp; desktop 1440/1440 | Overflow móvel **512/390**; sem formulário; sitemap não lista a raiz |
| ARQ-161 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 341 palavras; identidade e WhatsApp; 390/390; sitemap lista a raiz | Sem formulário; conteúdo curto pode ser aprofundado somente com fluxo e cadeia de custódia verificáveis |
| ARQ-162 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 5.750 palavras; identidade e WhatsApp; 390/390 | Sem formulário; sitemap não lista a raiz; diferenciar IA por entradas, revisão humana, privacidade, integrações e piloto |

A leitura simples por `requests` sinalizou mojibake, mas a validação no navegador confirmou `UTF-8` e texto correto nas seis páginas; o alerta não foi tratado como defeito real.

## Melhorias e registros aplicados

1. Fila de 238 fichas atualizada para ARQ-157 a ARQ-162, preservando hashes/commits de publicações existentes e registrando runs, pendências e estado: commit [6387ad33](https://github.com/arxazure/arquindex/commit/6387ad33143c35af4d5fd4a3db0921ffe4eb15dc).
2. Evidência nova do overflow da ARQ-160 anexada à issue compartilhada [#159](https://github.com/arxazure/arquindex/issues/159#issuecomment-7259854947), sem criar duplicata.
3. Pendência de sitemap consolidada e deduplicada na issue [#175](https://github.com/arxazure/arquindex/issues/175), limitada às ARQ-157, 158, 159, 160 e 162; ARQ-161 foi explicitamente excluída por já estar listada.

## Validação de integridade da fila

- IDs únicos detectados: **238**.
- Cada ficha ARQ-157, 158, 159, 160, 161 e 162 aparece exatamente uma vez no início de registro.
- Nenhum hash de divulgação ou publicação anterior foi substituído.
- Nenhum post social foi criado ou repetido.

## Próximos passos seguros

1. Confirmar document root e backup restaurável da ARQ-160; localizar o elemento de 512 px antes de qualquer CSS.
2. Confirmar os cinco document roots e backups dos sitemaps; adicionar somente as URLs canônicas comprovadas e validar XML/HTTP depois.
3. Só depois do deploy confirmado: retestar HTTP 200, canonical, conteúdo, 390/1440, robots e sitemap; submeter por integração autorizada, se disponível, guardando a resposta.

## Estado da rodada

Rodada concluída com cobertura **parcial**: 6/238 fichas auditadas nesta rodada; inventário consolidado dos 56 subdomínios apenas referenciado, não reexecutado integralmente. Não houve publicação de produção, divulgação, envio de sitemap a buscadores nem comprovação de indexação, posição ou leads.
