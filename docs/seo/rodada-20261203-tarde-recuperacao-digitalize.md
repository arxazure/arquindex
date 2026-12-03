# Rodada SEO/GEO/AEO — 03/12/2026 — tarde

## Resultado executivo

A hospedagem voltou a servir conteúdo Arquindex na amostra ARQ-229 a ARQ-234. As seis URLs responderam HTTP 200 diretamente, com canonical própria, title, H1, meta description, menu e WhatsApp. `robots.txt` e `sitemap.xml` também responderam em seus endereços normais.

A recuperação foi registrada na [issue #186](https://github.com/arxazure/arquindex/issues/186), encerrada como concluída para a amostra. Isso não comprova recuperação integral dos 56 subdomínios.

- URLs auditadas: 6.
- Publicações ou alterações em produção: 0.
- Submissões Search Console, Bing ou IndexNow: 0.
- Peças sociais: 0.
- Fila atualizada: commit `a74c19969e40f2264926146cf771a9e8eac09e62`.
- Fila validada com 238 IDs únicos.

## Evidências

| Teste | Workflow | Commit | Artefato | Digest |
|---|---|---|---|---|
| DNS, TLS, HTTP, SEO, robots e sitemap | [run 47166085331](https://github.com/arxazure/arquindex/actions/runs/47166085331) | `aa16cb53c9155615ee1b06031fc7e6d27f712016` | `15755762384` | `sha256:d30b2d3c6e43c5cfbdb4356de832deecb1a892b44e60a1bf207de4284282a2c6` |
| Mobile/desktop | [run 47166094156](https://github.com/arxazure/arquindex/actions/runs/47166094156) | `1a051a49bf5c7a4b401aff19106b88201549fbb7` | `15756640489` | `sha256:ac006b1956ddb736312f3500e1a1a920a28810649ae19a8160405d25278a1791` |
| Canonical renderizado | [run 47166081530](https://github.com/arxazure/arquindex/actions/runs/47166081530) | `0e7f29ec7d445d0bf324944c18f154c33119c3f1` | `15757265155` | `sha256:fd638f2dbee4981bec3616fa44126b50994c32b4a1bad5b0b8e8b21f8b65c80a` |

Os três workflows concluíram com sucesso.

## Resultado por URL

| Ficha | URL | Conteúdo e conversão | Sitemap raiz |
|---|---|---|---|
| ARQ-229 | `/digitalize/` | 484 palavras, 29 links internos, menu, WhatsApp, 1 JSON-LD, sem formulário, logo não detectado | Presente |
| ARQ-230 | Santa Luzia | 990 palavras, 8 links internos, menu, WhatsApp, 1 JSON-LD, sem formulário, logo não detectado | Ausente |
| ARQ-231 | Ribeirão das Neves | 992 palavras, 8 links internos, menu, WhatsApp, 1 JSON-LD, sem formulário, logo não detectado | Ausente |
| ARQ-232 | Ibirité | 973 palavras, 8 links internos, menu, WhatsApp, 1 JSON-LD, sem formulário, logo não detectado | Ausente |
| ARQ-233 | Sabará | 1.004 palavras, 13 links internos, menu, WhatsApp, 1 JSON-LD, sem formulário, logo não detectado | Ausente |
| ARQ-234 | Vespasiano | 1.005 palavras, 13 links internos, menu, WhatsApp, 1 JSON-LD, sem formulário, logo não detectado | Ausente |

Todas as seis páginas:

- DNS `177.234.150.42`;
- TLS 1.3 válido;
- HTTP 200 sem redirecionamento;
- canonical própria;
- meta robots `index,follow`;
- mobile 390/390 e desktop 1440/1440, sem overflow;
- UTF-8, sem mojibake;
- title, H1 e meta description coerentes com a URL.

## Três melhorias da rodada

1. Recuperação documentada com evidência e encerramento da issue #186, limitado à amostra.
2. Pendências de identidade e sitemap deduplicadas nas issues existentes:
   - [#181](https://github.com/arxazure/arquindex/issues/181), comentário `7387055315`;
   - [#177](https://github.com/arxazure/arquindex/issues/177), comentário `7387054888`.
3. ARQ-229 a ARQ-234 atualizadas com antes/depois, workflows, artefatos, sitemap e estado atual, preservando hashes e publicações anteriores.

## Publicação, identidade e conversão

Nenhuma página foi alterada. O detector automático não localizou imagem de logo nas seis URLs; isso deve ser confirmado visualmente antes de qualquer correção. O menu e o WhatsApp estão presentes, mas não há formulário.

A inclusão das cinco páginas regionais no sitemap deve ocorrer somente após localizar a origem publicável, confirmar backup restaurável e testar o sitemap modificado. Nenhum envio de indexação foi feito.

Não foi criado artigo ou notícia: a prioridade foi confirmar recuperação e não havia material novo que justificasse duplicação regional. ARQ-007 e ARQ-099 foram preservadas, sem nova divulgação.

## Inventário

O inventário consolidado dos 56 subdomínios permanece em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`. Esta rodada confirma somente seis URLs, `robots.txt` e `sitemap.xml`; não afirma cobertura total.

## Próxima rodada

Auditar ARQ-235 a ARQ-238 e usar as duas vagas restantes para revalidar URLs afetadas pela suspensão, priorizando as páginas comerciais/regionais com publicação anterior. Se a suspensão reaparecer, reabrir a issue #186 com nova evidência.
