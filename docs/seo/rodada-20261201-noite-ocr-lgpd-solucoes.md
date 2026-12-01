# Rodada SEO/GEO/AEO — noite de 01/12/2026

## Escopo e limites

Rodada executada sobre **ARQ-199 a ARQ-204** (6 URLs). A cobertura é parcial: não representa nova varredura integral das 238 fichas nem novo inventário dos 56 subdomínios. O inventário consolidado permanece referenciado em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`.

Nenhuma escrita foi feita em produção. A integração FTPS/Homehost não estava disponível e não foi possível comprovar origem individual e backup recuperável para as correções. Não houve deploy em Railway, Hostinger ou ChatGPT Site.

## Evidências

| Verificação | Commit | Run | Artifact | SHA-256 |
|---|---|---|---|---|
| DNS, TLS, HTTP, HTML, robots e sitemap | `802e237e4cf903e9d96de1808fd433a77d15e47c` | [46771372104](https://github.com/arxazure/arquindex/actions/runs/46771372104) | 15553495237 | `6cc2f9f493b1e767207cb05a706eef31466db9c31bf82e357a4b126a67b04597` |
| Canonical, title, H1 e metadados renderizados | `4064a03d54944eb0176dae9344fd6e5c402cd4dd` | [46771374586](https://github.com/arxazure/arquindex/actions/runs/46771374586) | 15553545371 | `99a9adfe1c3603c370bc2dfb83ec3353c223d9cd410791641087e37a9a878f18` |
| Mobile/desktop e identidade | `28e97fa1b83b557163a862a8508eb90c66c78cf3` | [46771378597](https://github.com/arxazure/arquindex/actions/runs/46771378597) | 15553525177 | `91ac4d53eb4144554edd70046a85374129c9869b0ae7fcc65ac700197b1af521` |

Os três workflows concluíram com `success`. O navegador confirmou UTF-8 sem mojibake; a detecção do cliente HTTP é falso positivo.

## Resultado por ficha

### ARQ-199 — custo de OCR/RH em Niterói

- DNS/TLS válidos e HTTP 200.
- 3.389 palavras, H1 coerente, `index,follow`, logo/navegação e mobile 390/390.
- Canonical aponta para caminho incorreto no domínio `www`.
- Title repete “Arquindex” três vezes.
- WhatsApp e formulário ausentes.
- Sitemap HTTP 200, mas sem a URL.
- Atendimento, preço e precisão de OCR não comprovados; bloqueio na [issue #183](https://github.com/arxazure/arquindex/issues/183).

### ARQ-200 — OCR e indexação

- HTTP 200, canonical própria, `index,follow`, 5.805 palavras.
- Logo/menu/WhatsApp, 83 links internos e mobile 390/390.
- Sitemap sem a URL; sem formulário.
- Publicação anterior preservada.

### ARQ-201 — digitalização de grandes volumes

- HTTP 200, canonical própria, `index,follow`, 5.799 palavras.
- Logo/menu/WhatsApp, 75 links internos e mobile 390/390.
- Title/H1 continuam genéricos de digitalização em BH.
- Sitemap sem a URL; sem formulário.
- Publicação anterior preservada.

### ARQ-202 — LGPD para pequenas empresas

- HTTP 200, canonical própria, `index,follow`, 6.110 palavras.
- Logo/menu/WhatsApp, 95 links internos e sitemap contém a URL.
- Title/H1 não diferenciam pequenas empresas; sobreposição com ARQ-007.
- Overflow móvel 512/390; sem formulário.
- Não divulgada.

### ARQ-203 — entregáveis de consultoria LGPD

- HTTP 200, canonical própria, `index,follow`, 6.110 palavras.
- Logo/menu/WhatsApp e 95 links internos.
- Sobreposição direta com ARQ-186/187 e cluster LGPD.
- Overflow móvel 512/390; sitemap sem a URL; sem formulário.
- Não divulgada.

### ARQ-204 — soluções documentais

- HTTP 200, canonical própria, `index,follow`, 6.027 palavras.
- Logo/menu/WhatsApp e 95 links internos.
- Title/H1 genéricos de gestão da informação.
- Overflow móvel 512/390; sitemap sem a URL; sem formulário.
- Não divulgada.

## Até três melhorias substanciais registradas

1. **Fila persistente atualizada** para ARQ-199 a ARQ-204, com resultados, ações e três runs. Commit: `60785c862f87dfcc9b3723df88aa77bbb36aef88`.
2. **Issue #183 criada** para canonical incorreta, title triplicado, CTA ausente e sitemap incompleto de ARQ-199.
3. **Pendências deduplicadas**:
   - issue #159, comentário `7329588559`: overflow ARQ-202/203/204;
   - issue #177, comentário `7329588327`: sitemap/canonical do lote.

## Conteúdo, conversão e divulgação

- WhatsApp presente em ARQ-200 a ARQ-204; ausente em ARQ-199.
- Nenhuma das páginas contém formulário.
- Não foram inventados preços, ofertas, precisão, atendimento local, casos, eventos ou leads.
- Não houve artigo: nenhuma fonte nova justificou conteúdo editorial distinto.
- Não houve divulgação: ARQ-199 depende de comprovação local/comercial; ARQ-202/203/204 apresentam sobreposição ou intenção genérica; ARQ-200/201 já possuem publicação anterior.
- ARQ-007 e ARQ-099 permaneceram intocadas.

## Sitemap e submissão

Nenhum sitemap foi alterado. Não houve Search Console, Bing ou IndexNow, pois nenhuma publicação elegível ocorreu. Não há alegação de indexação, posição, envio ou leads.

## Próximas ações seguras

1. ARQ-199: corrigir canonical/title/CTA e validar preço, precisão e atendimento em Niterói após origem e backup.
2. ARQ-202/203/204: corrigir overflow individualmente.
3. Consolidar ARQ-202 com ARQ-007 ou criar diferenciação real sem doorway.
4. Definir função de ARQ-203 no cluster LGPD.
5. Diferenciar ARQ-201 e ARQ-204 antes de nova divulgação.
6. Incluir ARQ-199/200/201/203/204 apenas nos sitemaps corretos após confirmar a origem.
