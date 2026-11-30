# Rodada SEO/GEO/AEO — 30/11/2026 — manhã

## Escopo e limites

- Fichas auditadas: ARQ-169 a ARQ-174 (6 URLs).
- Verificações: DNS, TLS/SSL, HTTP, canonical renderizado, title, H1, meta description, mobile/desktop, robots, sitemap, links internos, conteúdo, identidade, WhatsApp/CTA e formulários.
- Alterações de produção: **zero**. A autorização comercial de publicação está registrada, mas os document roots e backups restauráveis dos arquivos afetados não foram comprovados nesta rodada.
- Publicação/divulgação: **zero**. ARQ-169, ARQ-171 e ARQ-174 já possuem histórico de publicação; hashes anteriores foram preservados. Não houve material novo comprovado para republicação.
- Search Console, Bing e IndexNow: nenhum envio; nenhuma indexação, posição ou lead é afirmado.
- Inventário de 56 subdomínios: preservada a referência `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`; não foi alegada nova varredura integral.
- ARQ-007 e ARQ-099: não alteradas nem republicadas.

## Evidências

| Verificação | Run | Commit | Artefato | Digest |
|---|---|---|---|---|
| Auditoria HTTP/SEO | [46411322496](https://github.com/arxazure/arquindex/actions/runs/46411322496) | [8a3473fe](https://github.com/arxazure/arquindex/commit/8a3473fe3eb065f14bcdb9e3d4000b12e0fc4d00) | `auditoria-prioridades-20261130-manha` (15373359854) | `sha256:d0fab81cf19557c914acf2b3be43a455b8b91b5def19cae1dccc683143d8c63b` |
| Mobile/desktop | [46411325337](https://github.com/arxazure/arquindex/actions/runs/46411325337) | [f645999e](https://github.com/arxazure/arquindex/commit/f645999e485a6e6c5f3f9f44c5d5e9db474c8bae) | `validacao-mobile-prioridades-20261130-manha` (15374004889) | `sha256:b6cbb260433dff01bee5610134781aaaf7807de7e1e6d6d9cfae3cd984a0b096` |
| Canonical renderizado | [46411328516](https://github.com/arxazure/arquindex/actions/runs/46411328516) | [42eb4b76](https://github.com/arxazure/arquindex/commit/42eb4b768636fb4488e2309548745f60ad7c7345) | `canonical-dinamico-20261130-manha` (15375870006) | `sha256:64a1835231194dfe369ed70df0895d63a73f7585ec058bb21fef8ce958c8ca67` |

Os três jobs terminaram com sucesso.

## Resultado por ficha

| Ficha | Resultado comprovado | Pendências |
|---|---|---|
| ARQ-169 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 3.412 palavras; 3 artigos; 2 JSON-LD; logo/menu; 390/390 | Sem WhatsApp e formulário; sitemap não lista a URL; fatores de orçamento exigem comprovação |
| ARQ-170 | HTTP 200; canonical própria; intenção coerente com saúde/São Vicente; `index,follow`; 6.051 palavras; identidade e WhatsApp | Overflow 512/390; sem formulário; sitemap não lista a raiz; atendimento/logística não comprovados |
| ARQ-171 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 5.784 palavras; identidade, WhatsApp e 390/390 | Sem formulário; sitemap não lista a raiz; diferenciar conteúdo com requisitos/metadados/fontes primárias |
| ARQ-172 | HTTP 200; identidade, WhatsApp, um formulário; 390/390; sitemap lista a raiz | Duas canonicals idênticas; H1 vazio; meta robots ausente; robots.txt 404; origem não mapeada |
| ARQ-173 | HTTP 200; canonical própria; `index,follow`; 6.032 palavras; identidade e WhatsApp | URL São Paulo com title/H1/meta de Belo Horizonte; overflow 512/390; sem formulário; sitemap não lista a raiz |
| ARQ-174 | HTTP 200; canonical própria; title/H1/meta; `index,follow`; 3.406 palavras; 3 artigos; 2 JSON-LD; identidade, WhatsApp e 390/390 | Sem formulário; sitemap não lista a URL; conteúdo repetitivo exige revisão editorial |

A leitura por `requests` sinalizou mojibake em parte do lote; o navegador confirmou `UTF-8` correto nas seis páginas. O alerta não foi tratado como defeito real.

## Até três melhorias substanciais registradas

1. Fila de 238 fichas atualizada com evidências, pendências e hashes anteriores preservados: commit [13f9e754](https://github.com/arxazure/arquindex/commit/13f9e75442e494a2885a0e608717d45293658053).
2. Correção técnica da ARQ-172 isolada na [issue #178](https://github.com/arxazure/arquindex/issues/178), com critérios para canonical, H1, robots e preservação do formulário/sitemap.
3. Escopos existentes ampliados sem duplicação:
   - overflows ARQ-170/173 na [issue #159](https://github.com/arxazure/arquindex/issues/159#issuecomment-7277380064);
   - intenção regional da ARQ-173 na [issue #176](https://github.com/arxazure/arquindex/issues/176#issuecomment-7277379097);
   - sitemaps ARQ-169/170/171/173/174 na [issue #177](https://github.com/arxazure/arquindex/issues/177#issuecomment-7277379419).

## Integridade

- IDs únicos na fila: **238**.
- ARQ-169 a ARQ-174 aparecem exatamente uma vez no início de registro.
- Hashes e commits anteriores preservados.
- Nenhuma página artificial, post social, preço ou cobertura regional não comprovada foi publicada.
- Nenhum deploy foi declarado.

## Próximos passos seguros

1. Mapear origem/document root e criar backup restaurável da ARQ-172; corrigir canonical duplicada, H1, meta robots e robots.txt; retestar formulário e sitemap.
2. Confirmar atendimento/logística antes de promover ARQ-170 e ARQ-173; reconstruir ARQ-173 somente com conteúdo original específico de São Paulo.
3. Inserir cinco URLs nos sitemaps somente após backup; preservar entradas e validar XML, HTTP 200, canonical e robots.
4. Após deploy confirmado, retestar 390/1440, conteúdo, CTA e formulários; submeter apenas por integração autorizada e guardar a resposta.

## Estado

Rodada concluída com cobertura **parcial**: 6/238 fichas. O inventário consolidado dos 56 subdomínios foi apenas referenciado, não reexecutado integralmente. Não houve alteração FTP, deploy, divulgação, submissão ou comprovação de indexação, posição ou leads.
