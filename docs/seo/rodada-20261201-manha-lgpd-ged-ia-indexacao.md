# Rodada SEO/GEO/AEO — manhã de 01/12/2026

## Escopo e limites

Rodada executada sobre **ARQ-187 a ARQ-192** (6 URLs), respeitando o limite de até 6 auditorias e até 3 melhorias substanciais. A cobertura é parcial: não representa nova varredura integral das 238 fichas ou dos 56 subdomínios.

O inventário consolidado de 56 subdomínios permanece em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`; não foi alegada nova confirmação integral.

Nenhuma escrita foi feita em produção. A origem individual e o backup recuperável não puderam ser comprovados nesta execução, e a integração FTPS/Homehost não estava disponível. Não houve deploy em Railway, Hostinger ou ChatGPT Site.

## Evidências

| Verificação | Commit do workflow | Run | Artifact | SHA-256 |
|---|---|---|---|---|
| DNS, TLS, HTTP, HTML, robots e sitemap | `b4ecd5c21e1a6ac3c24bd9ede781265fde03be59` | [46638364382](https://github.com/arxazure/arquindex/actions/runs/46638364382) | 15483276649 | `4a992cb2b50e9203dd3068ff3031abae49cd66b673f4e8a06fd8eae429e97de3` |
| Canonical, title, H1 e metadados renderizados | `afae941f74619fbb55d45c3463fcbf69fd8070db` | [46638360027](https://github.com/arxazure/arquindex/actions/runs/46638360027) | 15483980937 | `51f76a58f2f724dc94f1106ddee08e75f9403f102be980246db99645efb8c8bd` |
| Mobile/desktop e identidade | `c65dcd512e26a2540a04cd0a6e1f48808e2f805c` | [46638357935](https://github.com/arxazure/arquindex/actions/runs/46638357935) | 15482921879 | `701f511cd42aa6b3d56a0d7b1936817f4bb4bdd9ed6ba501f669ce4c50d838d2` |

Os três workflows concluíram com `success`. O alerta de mojibake do cliente HTTP é falso positivo nestes templates: o navegador confirmou UTF-8 sem caracteres corrompidos.

## Resultados por ficha

### ARQ-187 — consultoria LGPD

- HTTP 200, canonical própria, H1 único e `index,follow`.
- 6.110 palavras, logo/menu/WhatsApp, 103 links internos e sitemap com a URL.
- Overflow móvel 512/390; sem formulário.
- Sobreposição com ARQ-186/203 e pilar LGPD permanece; não divulgada.

### ARQ-188 — gestão da informação

- HTTP 200, H1 único, `index,follow`, sitemap com a URL e mobile 390/390.
- Apenas 314 palavras.
- Canonical aponta para `https://www.arquindex.com.br/output/gestao-da-informacao.arquindex.com.br/index.html`.
- Title duplica “Arquindex”; logo e WhatsApp não foram detectados; sem formulário.
- Correção registrada na [issue #181](https://github.com/arxazure/arquindex/issues/181).

### ARQ-189 — gestão LGPD especializada

- HTTP 200, canonical própria, H1 único e `index,follow`.
- 5.996 palavras, logo/menu/WhatsApp e 101 links internos.
- URL LGPD ainda apresenta title, H1 e description genéricos de gestão documental.
- Overflow móvel 512/390; sitemap sem a URL; sem formulário.
- Não promovida.

### ARQ-190 — IA documental

- HTTP 200, canonical própria, H1 único e `index,follow`.
- 5.803 palavras, logo/menu/WhatsApp, 83 links internos e mobile 390/390.
- Title/H1 continuam genéricos de gestão da informação; oferta específica de IA ainda não foi validada.
- Sitemap sem a URL; sem formulário.
- Publicação anterior preservada.

### ARQ-191 — descarte documental

- HTTP 200, canonical própria, H1 único e `index,follow`.
- 5.786 palavras, logo/menu/WhatsApp, 83 links internos e mobile 390/390.
- Sitemap sem a URL; sem formulário.
- Cadeia de custódia, método e limites devem ser comprovados antes de nova divulgação.

### ARQ-192 — indexação documental

- DNS/TLS válidos e HTTP 200, mas publica apenas **`Index of /`**.
- 28 palavras; sem canonical, description, meta robots, logo, menu, WhatsApp, formulário, robots.txt ou sitemap.
- O bloqueio foi deduplicado na [issue #180](https://github.com/arxazure/arquindex/issues/180).

## Até três melhorias substanciais registradas

1. **Fila persistente atualizada** em ARQ-187 a ARQ-192 com situação, ações seguras e runs. Commit: `ad6868b5a0d98a05733d4b281a33f809a4505585`.
2. **Issue #181 criada** para canonical incorreta, title duplicado e identidade incompleta em ARQ-188.
3. **Pendências deduplicadas**:
   - issue #159, comentário `7309956461`: overflow de ARQ-187/189;
   - issue #177, comentário `7309957603`: sitemaps/robots do lote;
   - issue #180, comentário `7309957182`: diretório exposto em ARQ-192.

## Conteúdo, conversão e divulgação

- WhatsApp está presente em ARQ-187, 189, 190 e 191; ausente em ARQ-188 e 192.
- Nenhuma das seis páginas possui formulário.
- Não foram inventados preços, ofertas, casos, diferenciais, eventos de lead ou métricas.
- Não houve artigo: nenhuma fonte nova justificou conteúdo editorial distinto nesta rodada.
- Não houve postagem social: ARQ-187/189/190/191 exigem diferenciação ou comprovação; ARQ-188/192 estão bloqueadas. Assim, evitou-se duplicação.
- ARQ-007 e ARQ-099 permaneceram intocadas.

## Sitemap e submissão

Nenhum sitemap foi alterado e não houve submissão por Search Console, Bing ou IndexNow, pois não ocorreu publicação elegível. Não há alegação de indexação, posição ou leads.

## Próximas ações seguras

1. ARQ-192: bloquear listagem e localizar origem/backup antes de reconstruir.
2. ARQ-188: corrigir canonical/title e aplicar identidade após backup individual.
3. ARQ-187/189: corrigir overflow e resolver sobreposição/intenção.
4. ARQ-190: validar oferta real de IA antes de trocar title/H1/conteúdo.
5. ARQ-189/190/191: incluir URLs apenas nos sitemaps corretos após localizar a origem.
