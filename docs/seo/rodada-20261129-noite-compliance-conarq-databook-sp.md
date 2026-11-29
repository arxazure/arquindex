# Rodada SEO/GEO/AEO — 29/11/2026 — noite

## Escopo e limites

- Fichas auditadas: ARQ-163 a ARQ-168 (6 URLs).
- Verificações: DNS, TLS/SSL, HTTP, canonical renderizado, title, H1, meta description, mobile/desktop, robots, sitemap, links internos, conteúdo, identidade, WhatsApp/CTA e formulários.
- Alterações de produção: **zero**. Não houve comprovação nesta rodada do document root e do backup restaurável dos arquivos que exigiriam alteração via FTP.
- Publicação e divulgação: **zero**. ARQ-164 e ARQ-167 já tinham material publicado; seus hashes foram preservados. Não foi identificado material novo e comprovado que justificasse republicação.
- Search Console, Bing e IndexNow: nenhum envio; nenhuma indexação, posição ou lead é afirmado.
- Inventário de 56 subdomínios: preservada a referência `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`; não foi alegada nova varredura integral.
- ARQ-007 e ARQ-099: não alteradas nem republicadas.

## Evidências

| Verificação | Run | Commit | Artefato | Digest |
|---|---|---|---|---|
| Auditoria HTTP/SEO | [46324522678](https://github.com/arxazure/arquindex/actions/runs/46324522678) | [8510b397](https://github.com/arxazure/arquindex/commit/8510b3971810652e143aed69f3511de368dafe69) | `auditoria-prioridades-20261129-noite` (15334434539) | `sha256:a2547ea915def286dca5e8916123c8c8c6e72877ed68a127f7f473a079eb7fb7` |
| Mobile/desktop | [46324524487](https://github.com/arxazure/arquindex/actions/runs/46324524487) | [241947ef](https://github.com/arxazure/arquindex/commit/241947ef365dce0cc489ee12de63cfa6717b235a) | `validacao-mobile-prioridades-20261129-noite` (15335610258) | `sha256:d11365354eb1683f7eaa4beaae0f04b03f5d6370833cd6101814d01578c71556` |
| Canonical renderizado | [46324525545](https://github.com/arxazure/arquindex/actions/runs/46324525545) | [2a8933da](https://github.com/arxazure/arquindex/commit/2a8933da3fdb3dc75177be1d846c01d8ee33c2d8) | `canonical-dinamico-20261129-noite` (15335785090) | `sha256:b7aa2045dc060b2e351ffe0e20c100fe5c15a45b9fbab537007fbc4eca25daa4` |

Os três jobs terminaram com sucesso.

## Resultado por ficha

| Ficha | Resultado comprovado | Pendências |
|---|---|---|
| ARQ-163 | HTTP 200; DNS `177.234.150.42`; TLS 1.3; canonical própria; title/H1/meta; `index,follow`; 5.988 palavras; 103 links internos; identidade e WhatsApp | Overflow 512/390; sem formulário; sitemap não lista a raiz; diferenciar compliance de dados/auditoria |
| ARQ-164 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 5.788 palavras; identidade, WhatsApp e 390/390 | Sem formulário; sitemap não lista a raiz; conteúdo CONARQ deve usar fontes primárias e evitar promessa de validade automática |
| ARQ-165 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 6.124 palavras; identidade e WhatsApp | Overflow 512/390; sem formulário; sitemap não lista a raiz; diagnóstico LGPD ainda genérico |
| ARQ-166 | HTTP 200; canonical própria; `index,follow`; 6.048 palavras; identidade e WhatsApp | Title/H1/meta genéricos; overflow 512/390; sem formulário; sitemap não lista a raiz; sobreposição com compliance |
| ARQ-167 | HTTP 200; canonical própria; title/H1/meta específicos; `index,follow`; 733 palavras; 12 blocos `article`; 2 JSON-LD; identidade, WhatsApp e 390/390; sitemap lista a raiz | Sem formulário; eventos de lead não puderam ser confirmados sem analytics |
| ARQ-168 | HTTP 200; canonical própria; `index,follow`; 6.037 palavras; identidade e WhatsApp | URL São Paulo, mas title/H1/meta citam Belo Horizonte; overflow 512/390; sem formulário; sitemap não lista a raiz; atendimento/logística em SP não comprovados |

A auditoria por `requests` marcou possível mojibake em cinco páginas, mas o navegador confirmou `UTF-8` e texto correto nas seis; o sinal não foi classificado como defeito real.

## Até três melhorias substanciais registradas

1. Fila de 238 fichas atualizada com antes/depois, runs, pendências, hashes preservados e estado das ARQ-163 a ARQ-168: commit [e67ada62](https://github.com/arxazure/arquindex/commit/e67ada62e9d50c9f8751c6fde3f9b3dcf4dea83e).
2. Desalinhamento regional da ARQ-168 isolado na [issue #176](https://github.com/arxazure/arquindex/issues/176), com bloqueio explícito de promoção até comprovação de atendimento em São Paulo, conteúdo original e testes.
3. Ausências de sitemap consolidadas na [issue #177](https://github.com/arxazure/arquindex/issues/177), excluindo expressamente a ARQ-167 por já estar listada.

Como evidência deduplicada, os quatro overflows foram adicionados à issue compartilhada [#159](https://github.com/arxazure/arquindex/issues/159#issuecomment-7264654222), sem abrir nova issue de layout.

## Integridade e deduplicação

- IDs únicos na fila: **238**.
- ARQ-163 a ARQ-168 aparecem exatamente uma vez no início de registro.
- Hashes e commits anteriores de ARQ-164 e ARQ-167 preservados.
- Nenhuma divulgação social, artigo ou página artificial foi criada.
- Nenhum preço, caso, oferta ou cobertura regional não confirmado foi publicado.

## Próximos passos seguros

1. Confirmar document root e backup restaurável antes de corrigir os quatro elementos de 512 px.
2. Confirmar atendimento/logística em São Paulo antes de reescrever ARQ-168; usar fontes primárias sobre o Decreto 10.278/2020, autoria e conteúdo específico de contratos.
3. Inserir as cinco canonicals nos sitemaps somente após backup; validar XML, HTTP 200, robots, canonical e presença exata.
4. Após eventual deploy confirmado, retestar 390/1440, conteúdo, CTA e sitemap; submeter apenas por integração autorizada, guardando a resposta.

## Estado

Rodada concluída com cobertura **parcial**: 6/238 fichas. O inventário consolidado dos 56 subdomínios foi apenas referenciado, não reexecutado integralmente. Não houve deploy, alteração FTP, divulgação, envio a buscadores nem comprovação de indexação, posição ou leads.
