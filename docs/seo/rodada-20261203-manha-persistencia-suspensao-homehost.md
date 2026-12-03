# Rodada SEO/GEO/AEO — 03/12/2026 — manhã

## Resultado executivo

A suspensão da hospedagem observada na noite anterior permanece ativa. As seis URLs ARQ-223 a ARQ-228 responderam HTTP 302 para `/cgi-sys/suspendedpage.cgi` e terminaram em HTTP 200 com título **Account Suspended**. Esse 200 não representa publicação válida. Nesta amostra, `robots.txt` e `sitemap.xml` também terminaram na página de suspensão.

- URLs auditadas: 6.
- Publicações/correções em produção: 0.
- Sitemap, Search Console, Bing ou IndexNow: nenhuma alteração ou submissão.
- Divulgação social: 0.
- Incidente deduplicado: comentário `7377063107` na [issue #186](https://github.com/arxazure/arquindex/issues/186).
- Fila atualizada: commit `fd9082adbe212be10cb462110c41a736e7c48dd6`.
- Fila validada com 238 IDs únicos.

## Evidências

| Teste | Workflow | Commit | Artefato | Digest |
|---|---|---|---|---|
| DNS, TLS, HTTP, SEO, robots e sitemap | [run 47098189006](https://github.com/arxazure/arquindex/actions/runs/47098189006) | `69550a870cceec68f117bae7022292795255fcd9` | `15713543007` | `sha256:5a456f726368b140536efc821b83f494ea4b8e0bed43da268e22c2bd8978ab95` |
| Mobile/desktop | [run 47098197851](https://github.com/arxazure/arquindex/actions/runs/47098197851) | `23fb76e4ad388e5ffd9f1ab85969ad7bae2984d6` | `15715155763` | `sha256:50090203afb1de4147688975284be71e569bb52c416209d1143baf1c51207998` |
| Canonical renderizado | [run 47098194560](https://github.com/arxazure/arquindex/actions/runs/47098194560) | `66ba16fd1715266e2794d02a21493fa778aefc41` | `15714921055` | `sha256:58c822daf0146a5e77cffa8a5b68089daa38035b1259110c266922caa12c20bb` |

Os três workflows concluíram com sucesso.

## URLs auditadas

| Ficha | Localidade/tema | Estado em 03/12/2026, 08h40–08h41 BRT |
|---|---|---|
| ARQ-223 | Cuiabá — GED, ECM e databooks | 302 para suspensão; conteúdo comercial indisponível |
| ARQ-224 | Pedro Leopoldo — databooks | 302 para suspensão; publicação/hash anteriores preservados na fila, mas conteúdo indisponível |
| ARQ-225 | Santa Luzia — databooks e RH | 302 para suspensão; publicação/hash anteriores preservados na fila, mas conteúdo indisponível |
| ARQ-226 | Macapá — GED, ECM e databooks | 302 para suspensão; conteúdo comercial indisponível |
| ARQ-227 | Belém — construtoras e mineração | 302 para suspensão; conteúdo comercial indisponível |
| ARQ-228 | Sabará — documentos frágeis | 302 para suspensão; conteúdo comercial indisponível |

Em todas: DNS `177.234.150.42`, TLS 1.3 válido, página final com 16 palavras e sem H1, canonical, meta description, JSON-LD, links internos, identidade, WhatsApp ou formulário. Mobile 390/390 e desktop 1440/1440 não apresentaram overflow, mas isso descreve apenas a página de suspensão.

## Melhorias da rodada

1. Nova evidência temporal anexada à issue #186, sem criar incidente duplicado.
2. ARQ-223 a ARQ-228 atualizadas com data, canal, workflows, estado e bloqueio.
3. Histórico de publicação e hashes de ARQ-224/225 preservado sem afirmar disponibilidade atual.

## Segurança e recuperação

Nenhuma tentativa de escrita FTP foi feita: não havia origem Homehost gravável com backup restaurável comprovado. A sequência segura é identificar a causa no painel, preservar logs, confirmar backup, remover a suspensão sem alteração precipitada de DNS e revalidar homepage, robots, sitemap e as amostras antes de retomar deploys.

## Inventário e deduplicação

O inventário consolidado dos 56 subdomínios permanece em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`. Esta rodada cobriu somente seis URLs; não confirma publicação dos 56.

ARQ-007 e ARQ-099 foram preservadas, sem republicação ou divulgação. Nenhum artigo ou post foi criado para URLs suspensas.

## Próxima rodada

Antes de ARQ-229 a ARQ-234, testar se a suspensão persiste. Se continuar, anexar evidência à issue #186. Se houver recuperação, repetir os validadores e comparar status, canonical, identidade, sitemap e conteúdo com os registros anteriores.
