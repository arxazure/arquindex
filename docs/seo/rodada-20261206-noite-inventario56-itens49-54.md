# Rodada SEO/GEO/AEO — inventário 56, itens 49–54

**Data:** 06/12/2026 (noite, America/Sao_Paulo)  
**Escopo:** 6/56 hosts; continuidade da revalidação, sem reapresentar como atuais os demais 50  
**Modo:** auditoria pública somente leitura; nenhuma escrita em produção

## Resultado

As três verificações independentes concordaram: os seis nomes não resolvem no DNS. A auditoria de rede registrou `Name or service not known` e `NameResolutionError`; os navegadores mobile e desktop e o validador de canonical registraram `ERR_NAME_NOT_RESOLVED`.

| Item | URL | DNS | HTTP/canonical/mobile | Publicação comprovada | Estado |
|---:|---|---|---|---|---|
| 49 | https://consultorialgpd-novalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 50 | https://adequacaolgpd-novalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 51 | https://dpoemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 52 | https://canaldedenunciaslgpd-novalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 53 | https://ecmemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |
| 54 | https://escanearprontuariomedicoemnovalima.arquindex.com.br/ | NXDOMAIN | Não verificável | Não | Não publicado |

Sem origem pública alcançável, SSL, status HTTP, canonical, title, H1, meta description, viewport, robots, sitemap, links internos, conteúdo original, identidade Arquindex, CTA e formulários não podem ser classificados como atributos de páginas publicadas.

## Evidências

- Rede/SEO: workflow `.github/workflows/auditoria-inventario56-20261206-noite.yml`; commit `142d677af13658d77354eed0e15b57c542aa82f4`; execução [47717961850](https://github.com/arxazure/arquindex/actions/runs/47717961850); job `146298626923`; artefato `16015944287`; digest `sha256:c7334557e554fdea4407a4f3145dd5a55e510b4445009133e9cc0895c520b92c`.
- Mobile/desktop: workflow `.github/workflows/validar-mobile-inventario56-20261206-noite.yml`; commit `42b5946dbf90a2438c54808beb34b711d7935078`; execução [47717965170](https://github.com/arxazure/arquindex/actions/runs/47717965170); job `146298637369`; artefato `16014989931`; digest `sha256:440d3f130a0911bfda4b8b3ede25b3804e782d6d636beceb9295b33d01b2680c`.
- Canonical renderizado: workflow `.github/workflows/validar-canonical-inventario56-20261206-noite.yml`; commit `8209180ef3bed3e5a16484d164422d1302da6075`; execução [47717963064](https://github.com/arxazure/arquindex/actions/runs/47717963064); job `146298630576`; artefato `16016083668`; digest `sha256:d6585ffd7da6dfe104a2908572435489a8470ab5afac4a7d12875bb6c835b72c`.

## Gate e decisão

- **0 melhorias publicadas e 0 uploads:** DNS inexistente; document root e backup recuperável não podem ser comprovados.
- **0 alterações de sitemap e 0 submissões:** URLs NXDOMAIN não foram enviadas ao Search Console, Bing ou IndexNow.
- **0 artigos/notícias:** não houve fonte e benefício que justificassem material novo associado a URLs indisponíveis.
- **0 peças sociais:** nenhuma URL ficou elegível; a rotina social não foi duplicada.
- ARQ-007 e ARQ-099 permaneceram preservadas, sem nova publicação.

## Registro de divulgação por URL

| Página | Canal | Data (BRT) | Hash da peça | ID de publicação | Motivo |
|---|---|---|---|---|---|
| consultorialgpd-novalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| adequacaolgpd-novalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| dpoemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| canaldedenunciaslgpd-novalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| ecmemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |
| escanearprontuariomedicoemnovalima.arquindex.com.br | Não elegível | 06/12/2026 | — | — | NXDOMAIN |

## Estado após a rodada

A revalidação atual cobre continuamente os itens 1–54:

- **53/54:** NXDOMAIN.
- **1/54 — `adequacaolgpd.arquindex.com.br`:** HTTP 200, mas sem publicação própria comprovada por causa do canonical para o domínio principal, ausência no sitemap auditado e divergência em relação ao HTML dedicado.
- **0/54:** publicação própria completa comprovada nesta revalidação.

Próximo lote seguro: itens 55–56, limitado aos dois nomes restantes do manifesto.
