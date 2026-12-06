# Rodada SEO/GEO/AEO — inventário 56, itens 43–48

**Data:** 06/12/2026 (tarde, America/Sao_Paulo)  
**Escopo:** 6/56 hosts; continuidade da revalidação, sem reapresentar como atuais os demais 50  
**Modo:** auditoria pública somente leitura; nenhuma escrita em produção

## Resultado

As três verificações independentes concordaram: os seis nomes não resolvem no DNS. A auditoria de rede registrou `Name or service not known` e `NameResolutionError`; os navegadores mobile e desktop e o validador de canonical registraram `ERR_NAME_NOT_RESOLVED`.

| Item | URL | DNS | HTTP/canonical/mobile | Publicação comprovada | Estado |
|---:|---|---|---|---|---|
| 43 | https://digitalizacaodedocumentosemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 44 | https://guardadocumentalemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 45 | https://gestaodocumentalemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 46 | https://incineracaodedocumentosemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 47 | https://escaneardocumentosemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 48 | https://alfrescoemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |

Sem origem pública alcançável, SSL, status HTTP, canonical, title, H1, meta description, viewport, robots, sitemap, links internos, conteúdo original, identidade Arquindex, CTA e formulários não podem ser classificados como atributos de páginas publicadas.

## Evidências

- Rede/SEO: workflow `.github/workflows/auditoria-inventario56-20261206-tarde.yml`; commit `73d7f65352f2b7f383714038a725d42c06f8f1f4`; execução [47680127327](https://github.com/arxazure/arquindex/actions/runs/47680127327); job `146178995482`; artefato `16000900284`; digest `sha256:0fea04b36248136430c45e42d68d3f158fefc72c7b8ea877b85d0b9cc8a1cf85`.
- Mobile/desktop: workflow `.github/workflows/validar-mobile-inventario56-20261206-tarde.yml`; commit `c2e3613507cbb4cb59e50edf41eedaeb51a6f010`; execução [47680132146](https://github.com/arxazure/arquindex/actions/runs/47680132146); job `146179012556`; artefato `16000483103`; digest `sha256:085866c5a8914946c7dc5bfa1861a213e710f658e949465e7207fe82d6a25ac2`.
- Canonical renderizado: workflow `.github/workflows/validar-canonical-inventario56-20261206-tarde.yml`; commit `2feb34aaa75ea597eb0196e9a3314f606b544d3f`; execução [47680129458](https://github.com/arxazure/arquindex/actions/runs/47680129458); job `146179001758`; artefato `16000761667`; digest `sha256:66a1bb22f44afd440bdc0843f6419e9198a369101c801047220250bbeab1f2ad`.

## Gate e decisão

- **0 melhorias publicadas e 0 uploads:** DNS inexistente; document root e backup recuperável não podem ser comprovados.
- **0 alterações de sitemap e 0 submissões:** URLs NXDOMAIN não foram enviadas ao Search Console, Bing ou IndexNow.
- **0 artigos/notícias:** não houve fonte e benefício que justificassem material novo associado a URLs indisponíveis.
- **0 peças sociais:** nenhuma URL ficou elegível; a rotina social não foi duplicada.
- ARQ-007 e ARQ-099 permaneceram preservadas, sem nova publicação.

## Registro de divulgação por URL

| Página | Canal | Data (BRT) | Hash da peça | ID de publicação | Motivo |
|---|---|---|---|---|---|
| digitalizacaodedocumentosemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| guardadocumentalemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| gestaodocumentalemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| incineracaodedocumentosemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| escaneardocumentosemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| alfrescoemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |

## Estado após a rodada

A revalidação atual cobre continuamente os itens 1–48:

- **47/48:** NXDOMAIN.
- **1/48 — `adequacaolgpd.arquindex.com.br`:** HTTP 200, mas sem publicação própria comprovada por causa do canonical para o domínio principal, ausência no sitemap auditado e divergência em relação ao HTML dedicado.
- **0/48:** publicação própria completa comprovada nesta revalidação.

Próximo lote seguro: itens 49–54, limitado a seis URLs.
