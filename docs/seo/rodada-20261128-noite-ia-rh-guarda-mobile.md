# Rodada noturna — ARQ-145 a ARQ-150

**Data:** 28/11/2026 (horário de Brasília)  
**Escopo:** seis URLs da fila de 238 fichas  
**Tipo:** auditoria somente leitura, revalidação móvel/canonical e governança  
**Publicações em produção:** nenhuma  
**Melhorias de página publicadas:** 0 (backup/origem, coerência editorial e validação comercial pendentes)

## Resultado executivo

As seis URLs existem e respondem HTTP 200, com DNS/TLS válidos, `index,follow`, H1, meta description, identidade oficial e UTF-8 correto. Todo o lote apresenta overflow móvel: ARQ-145, 146, 148, 149 e 150 medem `512/390`; ARQ-147 mede `414/390`. O desktop mede `1440/1440`.

A ARQ-147 também mantém canonical incorreta para o host `www`, title com “Arquindex” triplicado e ausência no sitemap. ARQ-148 mantém a intenção MG com conteúdo de Belo Horizonte. Nenhuma página possui formulário ou é listada pelo sitemap local.

## URLs auditadas

| ID | URL | Achado principal | Mobile | Sitemap | Estado |
|---|---|---|---|---|---|
| ARQ-145 | https://exin-rh-maua.arquindex.com.br/ | H1 RH/Mauá; atendimento/logística não comprovados | **512/390** | URL ausente | Validar atendimento e aprofundar RH/DP |
| ARQ-146 | https://gestao-arquivos-custo.arquindex.com.br/ | Title de preço; H1 genérico; fatores comerciais não revalidados | **512/390** | URL ausente | Diferenciar da ARQ-118 |
| ARQ-147 | https://ia.arquindex.com.br/custo.html | Canonical incorreta, marca triplicada, 3.417 palavras e 3 JSON-LD | **414/390** | URL ausente | Issue #173; bloquear submissão |
| ARQ-148 | https://implantacao-arquivos-mg.arquindex.com.br/ | URL MG; title/H1/description em Belo Horizonte | **512/390** | URL ausente | Confirmar cobertura e reconstruir intenção |
| ARQ-149 | https://incineracaodocumentos.arquindex.com.br/ | 6.023 palavras; conteúdo de descarte; sobreposição a revisar | **512/390** | URL ausente | Diferenciar das demais URLs de descarte |
| ARQ-150 | https://instalacao-acervos-preco.arquindex.com.br/ | Title de preço; fatores comerciais não revalidados | **512/390** | URL ausente | Validar preços e papel editorial |

O navegador confirmou `charset=UTF-8`; o indicador de mojibake do cliente HTTP simples é falso positivo.

## Evidências

- Auditoria SEO: https://github.com/arxazure/arquindex/actions/runs/46202593156  
  Commit: `b2935ccfb8454ee9507773d448185f94bf4e7b76`  
  Artefato: `auditoria-prioridades-20261128-noite`  
  SHA-256: `87e9cab963ef5004c2f7621748c447a7dc9c14a0938399e81c30860f93c2ee62`
- Mobile/desktop: https://github.com/arxazure/arquindex/actions/runs/46202594044  
  Commit: `062d47edc14064723c35370282249aab718ed3aa`  
  Artefato: `validacao-mobile-prioridades-20261128-noite`  
  SHA-256: `f17eb1300591a89b3bf405e36567447018796149490bbb28f8ea3acfe01f6c1c`
- Canonical renderizada: https://github.com/arxazure/arquindex/actions/runs/46202595752  
  Commit: `44693d5c0875ef27d50b1a5d44ccf0eacc2cf423`  
  Artefato: `canonical-dinamico-20261128-noite`  
  SHA-256: `ff3572e4f11ec693fb5d70a650742d2b7ef9a3a4290bf12f75e02a11f6c3fefc`

Todos os workflows terminaram com `success`.

## Governança e deduplicação

- Issue específica ARQ-147: https://github.com/arxazure/arquindex/issues/173
- Overflows consolidados na issue existente #159: https://github.com/arxazure/arquindex/issues/159#issuecomment-7247587104
- Fila atualizada: commit `2b214fc89eef461cb0dcaacead1d0e28bafcfbb3`
- Validação: 238 IDs únicos; ARQ-145 a ARQ-150 com um registro cada.
- ARQ-007 e ARQ-099 foram preservadas; nenhuma divulgação foi repetida.
- O inventário consolidado dos 56 subdomínios permanece em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`; não foi alegada nova cobertura integral.

## Publicação e indexação

- FTP Homehost: não utilizado.
- Railway, Hostinger e ChatGPT Site: nenhum deploy executado ou declarado.
- Sitemap: nenhuma alteração.
- Search Console, Bing e IndexNow: nenhum envio.
- Artigo/notícia e redes sociais: nenhum material novo, pois não houve publicação substantiva.
- Indexação, posição e leads: não verificados nem alegados.

## Próximas ações seguras

1. Mapear origem/template e concluir backup recuperável antes de qualquer escrita.
2. Corrigir canonical, title e mobile da ARQ-147.
3. Corrigir o overflow individual das demais páginas e validar atendimento regional, preços e diferenciação editorial antes de sitemap ou divulgação.
