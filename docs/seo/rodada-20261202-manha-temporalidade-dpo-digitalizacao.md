# Rodada SEO/GEO/AEO — manhã de 02/12/2026

## Escopo e limites

Rodada executada sobre **ARQ-205 a ARQ-210** (6 URLs). Cobertura parcial: não representa nova varredura integral das 238 fichas nem novo inventário dos 56 subdomínios. O inventário consolidado permanece em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`.

Nenhuma escrita foi feita em produção. A integração FTPS/Homehost não estava disponível e não houve comprovação de origem individual e backup recuperável para as correções. Não houve novo deploy em Railway, Hostinger ou ChatGPT Site.

## Evidências

| Verificação | Commit | Run | Artifact | SHA-256 |
|---|---|---|---|---|
| DNS, TLS, HTTP, robots e sitemap | `910b0051825c00b3d48be6ca98dfa6286a60d2d3` | [46874133635](https://github.com/arxazure/arquindex/actions/runs/46874133635) | 15600380574 | `9a2d5d24e117aaa7971442808a8f26669260a0a3851860647218e88a06618b72` |
| Canonical, title, H1 e metadados renderizados | `85ba6befa12e382d31ba6f85ed66e33b41fd78b3` | [46874131471](https://github.com/arxazure/arquindex/actions/runs/46874131471) | 15600375164 | `0854a8a07c237b3ecfb08ff038acabe41cc5f957ea75c9d0c078776db7cc0d41` |
| Mobile/desktop e identidade | `b3540ff74d11df88f4483b0d494dd892c57ada09` | [46874127357](https://github.com/arxazure/arquindex/actions/runs/46874127357) | 15600031224 | `ac43059d546d744a01a270709e56db92f8c76531105332d3e6a53d6c6f139608` |

Os três workflows concluíram com `success`. O navegador confirmou UTF-8 sem mojibake.

## Resultado por ficha

### ARQ-205 — conteúdo em espanhol

- DNS/TLS válidos e HTTP 200, porém publica **`Index of /`**.
- 20 palavras; sem canonical, description, meta robots, identidade, WhatsApp ou formulário.
- robots.txt e sitemap retornam 404.
- Mobile 390/390, mas não é página válida.
- Bloqueio deduplicado na issue #180.

### ARQ-206 — tabela de temporalidade

- HTTP 200, H1 único, `index,follow`, 317 palavras e mobile 390/390.
- Canonical aponta para `/output/.../index.html` no domínio principal.
- Title duplica “Arquindex”.
- Navegação presente; logo e WhatsApp ausentes.
- Sitemap contém a URL pública.
- Pendência deduplicada na issue #181.

### ARQ-207 — DPO terceirizado

- HTTP 200, canonical própria, `index,follow`, 5.861 palavras.
- Logo/menu/WhatsApp, 75 links internos e mobile 390/390.
- Title/H1 ainda genéricos do cluster LGPD.
- Sitemap sem a URL; sem formulário.
- Publicação anterior preservada.

### ARQ-208 — artigo “melhores consultorias”

- HTTP 200, 3.319 palavras, H1 único, `index,follow`, logo/menu e mobile 390/390.
- Canonical aponta para caminho incorreto no domínio principal.
- Title contém “Arquindex 2” e repete “Arquindex” quatro vezes.
- Alegação de “melhores” continua sem critérios documentados.
- Sem WhatsApp/formulário e fora do sitemap.
- Pendência deduplicada na issue #182.

### ARQ-209 — digitalização.html

- **Mudança material:** a URL anteriormente registrada como 301 agora responde HTTP 200 direto.
- Canonical própria, `index,follow`, 8.407 palavras, 8 artigos e 4 JSON-LD.
- Logo/menu/WhatsApp e mobile 390/390.
- Sitemap principal não contém a URL; sem formulário.
- Risco de competição com o destino definido anteriormente.
- Regressão registrada na [issue #184](https://github.com/arxazure/arquindex/issues/184).

### ARQ-210 — digitalização com OCR

- HTTP 200, canonical própria, title/H1/meta coerentes e `index,follow`.
- 1.457 palavras, logo/menu/WhatsApp, 44 links internos e mobile 390/390.
- Sitemap principal ainda sem a URL; sem formulário.
- Nenhuma escrita.

## Até três melhorias substanciais registradas

1. **Fila persistente atualizada** em ARQ-205 a ARQ-210, incluindo a regressão de ARQ-209. Commit: `fd63e98c9d08d1ac1cf194296b64505dbdace380`.
2. **Issue #184 criada** para a reversão do 301 de ARQ-209.
3. **Pendências deduplicadas**:
   - issue #180, comentário `7344377491`: diretório exposto ARQ-205;
   - issue #181, comentário `7344377913`: canonical /output e identidade ARQ-206;
   - issue #182, comentário `7344377162`: alegação e canonical ARQ-208.

## Conteúdo, conversão e divulgação

- WhatsApp está presente em ARQ-207, ARQ-209 e ARQ-210; ausente em ARQ-205, ARQ-206 e ARQ-208.
- Nenhuma página contém formulário.
- Não foram inventados prazos de retenção, ranking, público internacional, preços, ofertas ou leads.
- Não houve artigo ou divulgação social: ARQ-205/206/208 estão bloqueadas; ARQ-209 exige decisão canônica; ARQ-207/210 já existem e não receberam material novo.
- ARQ-007 e ARQ-099 permaneceram intocadas.

## Sitemap e submissão

Nenhum sitemap foi alterado e não houve Search Console, Bing ou IndexNow. ARQ-207, ARQ-208, ARQ-209 e ARQ-210 permanecem fora dos sitemaps verificados. Não há alegação de indexação, posição, envio ou leads.

## Próximas ações seguras

1. Confirmar se a reversão de ARQ-209 foi intencional e definir a URL canônica estratégica.
2. Bloquear a listagem em ARQ-205 antes de qualquer reconstrução.
3. Corrigir canonical/title/identidade de ARQ-206 após origem e backup.
4. Consolidar ARQ-208 com ARQ-198 e substituir ranking por critérios objetivos.
5. Diferenciar ARQ-207 do cluster DPO.
6. Incluir ARQ-210 no sitemap principal apenas após localizar sua origem versionada.
