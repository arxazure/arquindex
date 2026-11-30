# Rodada SEO/GEO/AEO — noite de 30/11/2026

## Escopo e limites

Rodada executada sobre as fichas **ARQ-181 a ARQ-186** (6 URLs), respeitando o limite de até 6 auditorias e até 3 melhorias substanciais. A cobertura desta rodada é **parcial**: não representa nova varredura das 238 fichas nem novo inventário dos 56 subdomínios.

O inventário consolidado de 56 subdomínios permanece referenciado em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`. Não foi alegada nova confirmação integral nesta rodada.

Nenhuma alteração foi feita em produção: a integração FTPS/Homehost não estava disponível no contexto de execução e os itens críticos exigem localizar a origem individual e criar backup recuperável antes da escrita. Não houve publicação em Railway, Hostinger ou ChatGPT Site.

## Evidências independentes

| Verificação | Workflow/commit | Run | Artifact | SHA-256 |
|---|---|---|---|---|
| DNS, TLS, HTTP, HTML, robots e sitemap | `62da6cacccd008ad5e0b16ac1eec81dff93d4901` | [46539185676](https://github.com/arxazure/arquindex/actions/runs/46539185676) | 15435905733 | `7ca0f072e25bb0bcb7d4a3d381aad26dacf5cafd1b88ceb5efba05ccc7f0fac5` |
| Mobile/desktop e identidade renderizada | `b685e2afa67be4a84d03aef3c212649422fe7293` | [46539183050](https://github.com/arxazure/arquindex/actions/runs/46539183050) | 15435830840 | `6306269017abffb0744a8dfbd489989fae9014db5de9186f3e8736e51710cf6c` |
| Canonical, title, H1 e metadados renderizados | `3ed26213a0df516ef0b06ee6ec3b3959eeb95e12` | [46539181432](https://github.com/arxazure/arquindex/actions/runs/46539181432) | 15435357406 | `47afa330919a58d7fbc14a6eecbf06b3c7564c45fb071652d5cdc0e505c87c22` |

Os três workflows concluíram com `success`. O alerta de mojibake do cliente `requests` é falso positivo nestes templates: o navegador renderizou UTF-8 sem caracteres corrompidos.

## Resultado por ficha

### ARQ-181 — ECM

- HTTP 200, TLS válido, canonical própria, H1 único e `index,follow`.
- 5.767 palavras, logo, menu, WhatsApp, 83 links internos e mobile 390/390.
- Sem formulário.
- Sitemap HTTP 200, mas não contém a URL.
- Publicação anterior preservada; não houve republicação.

### ARQ-182 — empresa de digitalização

- DNS/TLS válidos e HTTP 200, porém a raiz continua expondo **`Index of /`**.
- Apenas 24 palavras; sem canonical, description, meta robots, logo, menu, WhatsApp, formulário, robots.txt ou sitemap.
- Mobile 390/390, mas isso não torna a listagem de diretório uma página válida.
- Bloqueio registrado na [issue #180](https://github.com/arxazure/arquindex/issues/180).

### ARQ-183 — confidencialidade na digitalização

- HTTP 200, canonical própria, H1 único e `index,follow`.
- 6.056 palavras, logo, menu, WhatsApp e 103 links internos.
- Conteúdo ainda genérico de digitalização em BH, sem diferenciação comprovada de confidencialidade.
- Overflow móvel 512/390; sitemap não contém a URL; sem formulário.
- Não divulgada.

### ARQ-184 — comparativo

- HTTP 200, H1 único, 3.305 palavras, logo/menu/WhatsApp.
- Canonical ainda aponta para caminho incorreto no domínio `www`.
- Title repete “Arquindex” três vezes.
- Alegação “Melhores empresas ... Comparativo” permanece sem base documental comprovada.
- Overflow móvel 554/390 e sitemap sem a URL.
- Bloqueio registrado na [issue #180](https://github.com/arxazure/arquindex/issues/180); não promovida.

### ARQ-185 — preparação e conferência

- HTTP 200, canonical própria, H1 único e `index,follow`.
- 5.807 palavras, logo/menu/WhatsApp, 83 links internos e mobile 390/390.
- Sitemap contém a URL.
- Sem formulário; publicação anterior preservada.

### ARQ-186 — entregáveis de consultoria LGPD

- HTTP 200, canonical própria, H1 único e `index,follow`.
- 5.883 palavras, logo/menu/WhatsApp, 83 links internos e mobile 390/390.
- Sitemap não contém a URL; sem formulário.
- Sobreposição com ARQ-187/203 e pilar LGPD continua pendente; não houve nova divulgação.

## Até três melhorias substanciais registradas

1. **Fila persistente atualizada** para ARQ-181 a ARQ-186, com antes/depois, ações seguintes, estado e três runs de evidência. Commit: `7e150d4f56ed4fa666bbf3df2aec8518a6ed392b`.
2. **Issue específica #180 criada** para o diretório exposto em ARQ-182 e a canonical/alegação comparativa de ARQ-184, com critérios de encerramento.
3. **Pendências deduplicadas nos controles compartilhados**:
   - issue #159, comentário `7295508898`: overflow móvel de ARQ-183/184;
   - issue #177, comentário `7295509206`: sitemap/robots de ARQ-181/182/183/184/186.

## Conversão, conteúdo e divulgação

- WhatsApp e identidade estão presentes em ARQ-181, 183, 184, 185 e 186; ausentes em ARQ-182.
- Nenhuma das seis páginas contém formulário.
- Não foram inventados eventos de lead, UTMs, preços, ofertas, casos ou diferenciais.
- Não foi criado artigo: não surgiu fonte nova nem benefício editorial que justificasse material distinto.
- Não houve peça social: ARQ-181/185/186 já possuem publicação anterior e ARQ-182/183/184 estão bloqueadas; assim, evitou-se duplicação.
- ARQ-007 e ARQ-099 não foram alteradas nem republicadas.

## Sitemap e submissão

Não houve alteração de sitemap nem envio por Search Console, Bing ou IndexNow, pois não ocorreu publicação elegível. Portanto, não há alegação de indexação, posição ou cobertura total.

## Próximas pendências seguras

1. ARQ-182: localizar document root, bloquear listagem e produzir backup antes de reconstruir.
2. ARQ-184: localizar origem, fazer backup, corrigir canonical/title/mobile e remover ranking sem evidência.
3. ARQ-183: corrigir overflow e diferenciar o conteúdo com critérios verificáveis.
4. ARQ-181/183/184/186: incluir URLs apenas nos sitemaps corretos após confirmar a origem.
