# Rodada SEO/GEO/AEO — inventário 56, itens 37–42

**Data:** 06/12/2026 (manhã, America/Sao_Paulo)  
**Escopo:** 6/56 hosts; continuidade da revalidação, sem reapresentar como atuais os demais 50  
**Modo:** auditoria pública somente leitura; nenhuma escrita em produção

## Resultado

As três verificações independentes concordaram: os seis nomes não resolvem no DNS. A auditoria de rede registrou `Name or service not known` e `NameResolutionError`; os navegadores mobile e desktop e o validador de canonical registraram `ERR_NAME_NOT_RESOLVED`.

| Item | URL | DNS | HTTP/canonical/mobile | Publicação comprovada | Estado |
|---:|---|---|---|---|---|
| 37 | https://dpoemcontagem.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 38 | https://canaldedenunciaslgpd-contagem.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 39 | https://ecmemcontagem.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 40 | https://escanearprontuariomedicoemcontagem.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 41 | https://escaneardossiefuncionario-contagem.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 42 | https://digitalizacaodepartamentopessoal-contagem.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |

Sem origem pública alcançável, SSL, status HTTP, canonical, title, H1, meta description, viewport, robots, sitemap, links internos, conteúdo original, identidade Arquindex, CTA e formulários não podem ser classificados como atributos de páginas publicadas.

## Evidências

- Rede/SEO: workflow `.github/workflows/auditoria-inventario56-20261206-manha.yml`; commit `590683c6e1475b5161038e9601b0d155bb5edd31`; execução [47645381549](https://github.com/arxazure/arquindex/actions/runs/47645381549); job `146069003675`; artefato `15985823104`; digest `sha256:62a88b5e532a2c45ad97d23cdfd851fa7a35f9992674657ed28caec8dc9e5038`.
- Mobile/desktop: workflow `.github/workflows/validar-mobile-inventario56-20261206-manha.yml`; commit `0737d132d5395af4dad3c45418194da93cefdd23`; execução [47645379471](https://github.com/arxazure/arquindex/actions/runs/47645379471); job `146068996509`; artefato `15986140570`; digest `sha256:29629137cea6aab775cf7af036a74faf72ba150f2eda4b289689b67e8af6301e`.
- Canonical renderizado: workflow `.github/workflows/validar-canonical-inventario56-20261206-manha.yml`; commit `bd3381143e5ebdb4f5c7b02c49ce390537806bca`; execução [47645382870](https://github.com/arxazure/arquindex/actions/runs/47645382870); job `146069007241`; artefato `15985624015`; digest `sha256:6278d68eff0a61c1b33f6bdca0034803ddd886a114b71ba02bd82c105deb315d`.

## Gate e decisão

- **0 melhorias publicadas e 0 uploads:** DNS inexistente; document root e backup recuperável não podem ser comprovados.
- **0 alterações de sitemap e 0 submissões:** URLs NXDOMAIN não foram enviadas ao Search Console, Bing ou IndexNow.
- **0 artigos/notícias:** não houve fonte e benefício que justificassem material novo associado a URLs indisponíveis.
- **0 peças sociais:** nenhuma URL ficou elegível; a rotina social não foi duplicada.
- ARQ-007 e ARQ-099 permaneceram preservadas, sem nova publicação.

## Registro de divulgação por URL

| Página | Canal | Data (BRT) | Hash da peça | ID de publicação | Motivo |
|---|---|---|---|---|---|
| dpoemcontagem.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| canaldedenunciaslgpd-contagem.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| ecmemcontagem.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| escanearprontuariomedicoemcontagem.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| escaneardossiefuncionario-contagem.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| digitalizacaodepartamentopessoal-contagem.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |

## Estado após a rodada

A revalidação atual cobre continuamente os itens 1–42:

- **41/42:** NXDOMAIN.
- **1/42 — `adequacaolgpd.arquindex.com.br`:** HTTP 200, mas sem publicação própria comprovada por causa do canonical para o domínio principal, ausência no sitemap auditado e divergência em relação ao HTML dedicado.
- **0/42:** publicação própria completa comprovada nesta revalidação.

Próximo lote seguro: itens 43–48, limitado a seis URLs.
