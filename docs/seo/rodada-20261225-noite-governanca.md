# Rodada de governança — 25/12/2026, noite (Brasília)

Seis URLs da fila verificadas em leitura. Todos os destinos resolveram para 177.234.150.42, TLS válido, HTTP 200 e robots.txt HTTP 200. IP comum não comprova origem de escrita ou provedor. Não foi aplicado teste funcional dos CTAs/formulários nem auditoria exaustiva dos links; as contagens são do HTML coletado. O renderizador verificou larguras, não identidade visual integral. O arquivo robots.txt foi consultado por status, não interpretado por agente.

Workflow: https://github.com/arxazure/arquindex/actions/runs/51866088763  
Commit: https://github.com/arxazure/arquindex/commit/d8d25aad397cdfc326840dd2a4638fdb0530d4ab  
Artefato: 17879259382 — `sha256:5cdce6b6d86927bfa19afd50678d3b02bd742250b265e0663a8babcd4e29c2e6`

| Ficha | Destino | SEO base | og:url | Mobile; desktop | Sitemap consultado | Links internos; proposta; UTM | Identidade e formulário | Próxima ação |
|---|---|---|---|---|---|---|---|---|
| ARQ-045 | [URL](https://www.arquindex.com.br/consultoria-lgpd-belo-horizonte.html) | 200; canonical própria; 1 H1; title/meta presentes | não detectada | 390/390; 1440/1440 | não encontrada no sitemap consultado | 5; 0; 0 | logo não detectado; menu e WhatsApp; nenhum formulário | Verificar componente de marca e confirmar logo oficial; manter foco local distinto do pilar ARQ-212. |
| ARQ-138 | [URL](https://auditoria-governanca-dados.arquindex.com.br/) | 200; canonical própria; 1 H1; title/meta presentes | aponta para /index-seo.html | 512/390; 1440/1440 | não encontrada no sitemap consultado | 26; 0; 0 | logo detectado; menu e WhatsApp; nenhum formulário | Corrigir overflow 512/390 e og:url após localizar componente e origem; testar em preview. |
| ARQ-158 | [URL](https://adequacao-lgpd-especializada.arquindex.com.br/) | 200; canonical própria; 1 H1; title/meta presentes | aponta para /index-seo.html | 390/390; 1440/1440 | não encontrada no sitemap consultado | 29; 1; 0 | logo detectado; menu e WhatsApp; nenhum formulário | H1 e descrição idênticos aos de ARQ-165; decidir diferenciação antes de ampliar ou promover. |
| ARQ-165 | [URL](https://consultorias-adequacao-lgpd-diagnostico-completo-privacidade.arquindex.com.br/) | 200; canonical própria; 1 H1; title/meta presentes | aponta para /index-seo.html | 512/390; 1440/1440 | não encontrada no sitemap consultado | 26; 0; 0 | logo detectado; menu e WhatsApp; nenhum formulário | Sobreposição de metadados com ARQ-158 e overflow 512/390. Não consolidar por redirect sem mapeamento. |
| ARQ-212 | [URL](https://www.arquindex.com.br/lgpd-consultoria.html) | 200; canonical própria; 1 H1; title/meta presentes | não detectada | 390/390; 1440/1440 | não encontrada no sitemap consultado | 62; 5; 0 | logo detectado; menu e WhatsApp; nenhum formulário | Revisar trecho sinalizado pelo detector de codificação; validar CTA real e og:url antes de promover. Bloco editorial separado preparado, não implantado. |
| ARQ-094 | [URL](https://vantagens-contratar-dpo-terceirizado-empresa.arquindex.com.br/) | 200; canonical própria; 1 H1; title/meta presentes | aponta para /index-seo.html | 390/390; 1440/1440 | listada | 18; 3; 1 | logo detectado; menu e WhatsApp; nenhum formulário | Guia de contrato/rotina preservado como referência; corrigir og:url após comprovar origem. Não replicar publicação ARQ-207. |

Quatro raízes de subdomínio com conteúdo público nesta amostra; não é varredura dos 56 nomes históricos. Correspondência exata de H1/meta entre ARQ-158 e ARQ-165 não comprova duplicação integral. O alerta de caracteres de ARQ-212 é heurístico. Priorizar diagnóstico de 512 px e revisão de texto, sem expansão regional em lote.

## Produção e conteúdo

[Bloco editorial reutilizável e versões sociais](./rascunho-arq212-evidencias-governanca-20261225.md) complementam o Radar de 25/12, sem nova página. Nenhum texto/metadado em produção foi alterado, e não houve envio de sitemap, Search Console, Bing ou IndexNow. A [issue #28](https://github.com/arxazure/arquindex/issues/28) permanece aberta; não foi comprovado backup/restauração e preview na origem de cada página. Capture, projeto appgprj_6ac67fe07cf881918d15facc73386f57: ativo na Cloudflare, v22, sem função de edição ou preview retornado; nenhum deploy.

## Reconciliação social

- ARQ-207: [registro atualizado](./revisao-social-20261219-manha.md) confirma os três canais; não reenviado.
- ARQ-224 e ARQ-225: as versões Google Business aceitas em 24/12 foram vistas no [perfil público oficial no Maps](https://www.google.com/maps/place/Arquindex+em+BH+Digitaliza%C3%A7%C3%A3o+de+Documentos/@-19.9618995,-43.946346,17z/data=!3m1!4b1!4m6!3m5!1s0xa697ec0aa05999:0xbf559f003f86ef88!8m2!3d-19.9618995!4d-43.946346!16s%2Fg%2F11bbt3czf2), com texto e rota/UTMs dos botões compatíveis. Evidências preservadas nos [registros ARQ-224](./publicacao-social-arq224-20261224.md) e [ARQ-225](./publicacao-social-arq225-20261224.md). Não são novas publicações de 25/12.
- Esta rodada: zero novos envios no Instagram, LinkedIn ou Google Business. Não há comprovação de cobertura diária total. Não foi identificado lote novo com mídia e aprovação exatas nesta rodada. Nenhuma recuperação com reenvio foi necessária. Não há confirmação de atribuição UTM, indexação, posições ou leads.
