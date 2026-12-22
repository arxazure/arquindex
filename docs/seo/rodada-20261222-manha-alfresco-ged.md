# Rodada SEO/GEO/AEO — Alfresco e GED — manhã de 22/12/2026

**Janela:** 22/12/2026, 08h36–08h39 (America/Sao_Paulo)  
**Escopo:** 6 URLs da fila de 238 fichas  
**Modo:** auditoria pública somente leitura; nenhuma escrita em produção, DNS, sitemap ou rede social  
**Workflow:** https://github.com/arxazure/arquindex/actions/runs/51047765649  
**Commit do workflow:** https://github.com/arxazure/arquindex/commit/46507c4ba74e7ec94987cf1c32b32cbfcb5f4459  
**Artefato:** 17542456461 — `sha256:8ab3a151acc4a925f1eb32c61c49810889ec60c5131d0ad68c0aea25522b7448`

## Resultado por URL

| Ficha | URL/intenção | Resultado comprovado | Próxima ação segura |
|---|---|---|---|
| ARQ-159 | https://alfresco.arquindex.com.br/ — implantação e sustentação | DNS e TLS válidos; HTTP 200; canonical própria; 5.786 palavras; logo, menu, WhatsApp, CTA de proposta, 27 links e JSON-LD; mobile 390/390; sitemap não lista a raiz. O `og:url` aponta para `https://www.arquindex.com.br/index-seo.html`. | Corrigir `og:url` somente após origem e backup restaurável; incluir no sitemap aplicável após validar integração. Preservar title/H1. |
| ARQ-102 | https://gestao-eletronica-de-documentos-ged.arquindex.com.br/ — permissões, versões e recuperação | DNS/TLS; HTTP 200; canonical e `og:url` próprios; 529 palavras; identidade, WhatsApp, 3 CTAs, 1 UTM, JSON-LD; sitemap lista a raiz; mobile 390/390. | Enriquecer a mesma página, sem criar concorrente, com matriz de permissões, fluxo de versão e teste de restauração. |
| ARQ-006 | https://ged.arquindex.com.br/empresas.html — GED para empresas | DNS/TLS; HTTP 200; canonical e `og:url` próprios; 3.403 palavras; menu, WhatsApp, 29 links e 2 JSON-LD. Falta logo detectável, CTA de proposta e formulário; overflow móvel 422/390; sitemap não lista a URL. | Priorizar correção do overflow e logo oficial em preview com backup; preservar conteúdo e metadados. |
| ARQ-133 | https://ecm.arquindex.com.br/custo.html — fatores de custo de ECM | DNS/TLS; HTTP 200; canonical e `og:url` próprios; 3.533 palavras; identidade, WhatsApp, 2 CTAs, 28 links e 2 JSON-LD; mobile 390/390; sitemap não lista. A meta description está truncada. | Reescrever somente a meta e explicitar fatores de custo sem valores até validação comercial datada. |
| ARQ-043 | https://www.arquindex.com.br/alfresco-belo-horizonte.html — implantação em BH | DNS/TLS; HTTP 200; canonical própria; title/H1/meta coerentes; 1.160 palavras; menu, WhatsApp e 2 JSON-LD; mobile 390/390. Sem `og:url`, logo detectável, CTA de proposta ou formulário; só 5 links internos; sitemap não lista. | Restaurar logo oficial, incluir `og:url` canônico e 2–3 links contextuais em preview reversível. Não alterar versão/arquitetura alegada. |
| PILAR-ALFRESCO-BH | https://www.arquindex.com.br/alfresco-incloud-gestao-arquivos.html — página pilar | DNS/TLS; HTTP 200; canonical=`og:url`; 1.814 palavras; logo/menu/WhatsApp, CTA, 27 links e JSON-LD; mobile 390/390; sitemap não lista. A descrição termina truncada em “Arqui” e o detector marcou possível mojibake no texto renderizado. | Revisar texto renderizado e meta em preview; não divulgar nem usar preço sem confirmação comercial atual. |

## Inventário e hospedagem

Nesta passagem foram revalidados quatro hosts do inventário operacional: `alfresco.arquindex.com.br`, `gestao-eletronica-de-documentos-ged.arquindex.com.br`, `ged.arquindex.com.br` e `ecm.arquindex.com.br`. Todos resolveram para `177.234.150.42`, apresentaram TLS válido e conteúdo HTTP 200. Isso confirma apenas estes quatro hosts nesta rodada, não publicação autônoma dos 56 nomes históricos.

O ChatGPT Site **Arquindex Capture • Digitalização e indexação** (`appgprj_6ac67fe07cf881918d15facc73386f57`) foi revalidado como ativo na Cloudflare, versão 22, com URL pública existente. A sessão não apresentou preview nem função de edição; nenhuma alteração ou novo deploy foi declarado.

## Melhorias substanciais preparadas

1. Especificação reversível para ampliar ARQ-102 com permissões, versionamento, recuperação, FAQ e fontes primárias.
2. Especificação de identidade/interlinks/`og:url` para ARQ-043, condicionada a origem, backup e preview.
3. Especificação de meta e fatores de custo para ARQ-133, sem preço histórico ou promessa comercial.

As três permanecem **preparadas, não publicadas**. Não houve sitemap enviado, IndexNow, Search Console, Bing, anúncio, gasto ou publicação social.

## Divulgação e deduplicação

Nenhuma pauta foi publicada. A página mais madura para pauta técnica é ARQ-102. O Canva devolveu `quota_exceeded` na primeira arte; não houve repetição, imagem substituta ou publicação incompleta. Textos exatos, destinos e três conceitos visuais distintos foram registrados em https://github.com/arxazure/arquindex/blob/master/docs/seo/revisao-social-20261222-manha.md, ainda sem solicitação de aprovação porque as artes não estão prontas. ARQ-159 e o pilar não devem gerar nova peça enquanto `og:url`, sitemap e revisão de texto estiverem pendentes. ARQ-007, ARQ-099 e o lote DPO ARQ-207 foram preservados sem republicação.

## Estado

- **Auditoria:** concluída e comprovada.
- **Produção:** 0 alterações.
- **Social:** 0 publicações; nenhuma aprovação presumida; rascunhos exatos registrados no commit `e1c301d720cc1d36c84fa8ffcdb782e24b4eb817`.
- **Indexação/ranking/leads:** não verificados e não alegados.
