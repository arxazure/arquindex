# SEO/GEO/AEO — Alfresco e manuais — 26/12/2026, manhã

[Workflow](https://github.com/arxazure/arquindex/actions/runs/51942284752) · [commit](https://github.com/arxazure/arquindex/commit/632a14838e16fbcaded35c8b3a703b806c5db6a9) · artefato 17909873160 (`sha256:c2107137b41d57bb69ac3b65f7270e54fbd1dd7c383a78c3e189142e1bc9ddc8`).

Todos os seis destinos resolveram em DNS, validaram TLS e responderam HTTP 200, com title, descrição, um H1, canônica própria e indicação meta index/follow. robots.txt retornou 200 nos hosts consultados; não houve avaliação por user-agent. Menu e WhatsApp detectados no HTML, sem formulários detectados; ação dos CTAs não executada, links contados, não auditados exaustivamente. Larguras não comprovam equivalência visual integral. O título do workflow herdou “noite” por rótulo; o arquivo e a execução correspondem à rodada da manhã.

| Ficha | URL | HTTP; canonical; H1 | Mobile; desktop | Sitemap consultado | Links do mesmo host / proposta / UTM | Pendência |
|---|---|---|---|---|---|---|
| ARQ-043 | [URL](https://www.arquindex.com.br/alfresco-belo-horizonte.html) | 200; própria; 1 | 390/390; 1440/1440 | não encontrada | 5/0/0 | Logo oficial não detectado, sem og:url e fora do sitemap consultado. Preservar foco local; preview de identidade antes de editar. |
| ARQ-076 | [URL](https://instalaralfresco.arquindex.com.br/) | 200; própria; 1 | 390/390; 1440/1440 | sim | 0/3/1 | Sitemap lista a raiz. Nenhum link para a central; preparar um link à central no ponto de aceite, após deduplicar o trecho já existente. |
| ARQ-159 | [URL](https://alfresco.arquindex.com.br/) | 200; própria; 1 | 390/390; 1440/1440 | não encontrada | 45/1/0 | og:url aponta para /index-seo.html e sitemap não lista a raiz. Tratar com a issue #175 após backup; revisar alerta heurístico de caracteres. |
| PILAR-ALFRESCO-BH | [URL](https://www.arquindex.com.br/alfresco-incloud-gestao-arquivos.html) | 200; própria; 1 | 390/390; 1440/1440 | não encontrada | 38/1/0 | Descrição termina em “na Arqui”; revisar texto e caracteres no preview, sem preço não confirmado. |
| ARQ-102 | [URL](https://gestao-eletronica-de-documentos-ged.arquindex.com.br/) | 200; própria; 1 | 390/390; 1440/1440 | sim | 11/3/1 | Sitemap lista a raiz e og:url coincide. Preservar foco em seleção de GED/ECM, não copiar checklist de migração. |
| PR-80 | [URL](https://arquindex-capture-doc-ocr-scan.arquindex-capture.stream/manuais/alfresco/) | 200; própria; 1 | 390/390; 1440/1440 | sim | 12/0/0 | Central atual acessível, canônica e no sitemap; listou quatro links editoriais. Alvos individuais não foram retestados nesta amostra. |

O [PR #80](https://github.com/arxazure/arquindex/pull/80) documenta os manuais de planejamento, Debian/Docker, diagnóstico e migração; a central viva apresentou links correspondentes aos quatro. Nenhuma das cinco páginas de serviço/guia continha href com /manuais/ no HTML coletado. Próxima alteração mínima: um link contextual na ARQ-076 para a central já validada; não duplicar os manuais. O [rascunho de aceite](./rascunho-arq076-aceite-alfresco-20261226.md) está no GitHub, não no site.

## Inventário e publicação

Três raízes técnicas sob arquindex.com.br verificadas nesta amostra; não contadas automaticamente como parte dos 56 nomes históricos. IP compartilhado não confirma provedor ou diretório gravável. ARQ-159 tem histórico GitHub/FTPS HomeHost na fila; esta rodada não revalidou escrita/rollback. Central dos manuais tem DNS de borda Cloudflare; não presumir vínculo com o projeto editorial atual. O Capture solicitado foi confirmado ativo na Cloudflare, v22, sem preview ou papel de edição retornado. Backup/restauração e origem gravável não comprovados (issues #28 e #175); sem mudança em produção, DNS, sitemap ou submissão.

## Social

Registros ARQ-207/224/225 preservados; sem novo envio. A busca no Canva respondeu e mostrou peças existentes de Alfresco, mas nenhuma nova mídia foi liberada para a pauta de aceite. Não repetir geração após a quota histórica sem mudança comprovada. Não houve aprovação exata encontrada para novo lote nos registros consultados. Instagram, LinkedIn e Google Business: **zero novos envios nesta rodada**; não equivale a inspeção exaustiva do que foi publicado manualmente. Rascunhos e briefs não contam como peças prontas. Nenhuma inferência de indexação, posição ou leads.
