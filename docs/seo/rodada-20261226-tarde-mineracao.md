# Databooks de mineração e inventário — 26/12/2026, tarde (Brasília)

[Workflow](https://github.com/arxazure/arquindex/actions/runs/51984209338) · [commit](https://github.com/arxazure/arquindex/commit/5ad9125960a7553b11b4fac8b4a74c3a35046d04) · artefato 17925513416, `sha256:251650ce518429ecdf9c03aa14fdc0eff53e13a2a2ec69cf525161b5bdc9c0fa`.

| Ficha | Destino | DNS/TLS/HTTP e metadados básicos | Mobile/desktop | Sitemap consultado | Estado |
|---|---|---|---|---|---|
| ARQ-086 | [URL](https://databook-petrobras-elaboracao.arquindex.com.br/) | 200; TLS; canônica própria; 1 H1 | 390 / 1440 | listada | Exemplo reservado não detectado. Manter guia #162; preparar atualização e confirmar origem, restauração e preview antes de divulgá-lo. |
| ARQ-167 | [URL](https://databook.arquindex.com.br/) | 200; TLS; canônica própria; 1 H1 | 390 / 1440 | listada | og:url ausente; alerta heurístico de caracteres a revisar no preview. Preservar pilar e divulgação anterior. |
| ARQ-046 | [URL](https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/nova-lima/) | 200; TLS; canônica própria; 1 H1 | 390 / 1440 | não encontrada | Title, H1 e meta seguem o mesmo padrão de ARQ-049 ao neutralizar a cidade. Verificar diferenciação real antes de expansão. |
| ARQ-049 | [URL](https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/contagem/) | 200; TLS; canônica própria; 1 H1 | 390 / 1440 | não encontrada | Mesmo padrão de metadados de ARQ-046; não promover diferencial logístico apenas com base na ficha. |
| INV-CONTAGEM | [URL](https://gestaodocumentalemcontagem.arquindex.com.br/) | falha DNS; HTTPS não verificado | — | — | Nome no manifesto histórico; resolução pública falhou no executor, publicação não comprovada. |
| INV-NOVA-LIMA | [URL](https://gestaodocumentalemnovalima.arquindex.com.br/) | falha DNS; HTTPS não verificado | — | — | Nome no manifesto histórico; resolução pública falhou no executor, publicação não comprovada. |

Os quatro destinos acessíveis apresentaram DNS, TLS, title, meta description, robots.txt HTTP 200, meta index/follow, logo/menu/WhatsApp detectados, sem formulário detectado. Proposta/UTM: ARQ-086 3/1; ARQ-167 1/4; ARQ-046 3/1; ARQ-049 3/1. Contagem coleta hrefs; não prova funcionamento do CTA, envio de formulário ou evento de lead. Contagem de links emprega a mesma heurística do workflow anterior; não substitui auditoria de destino. Não foi feita comparação integral dos corpos nem alegada duplicação completa. Mobile/desktop sem overflow medido; não é inspeção visual integral.

O [manifesto](../../seo-regional/56-sites/manifest.json) contém 56 nomes únicos. Dois foram revalidados hoje; resolvedor do executor retornou “Name or service not known”, não um código NXDOMAIN diretamente. Não confundir as URLs regionais publicamente acessíveis em www com publicação dos subdomínios correspondentes. Não alterar DNS nem abrir páginas novas.

Ajuste editorial [preparado](./rascunho-social-arq086-mineracao-20261226.md) para complementar a especificação existente com um teste de segunda revisão, sem novo artigo nem alegação de aceite de engenharia. A área Capture está ativa na Cloudflare, v22, sem preview nem papel de edição retornado. Nos quatro destinos com HTTP 200 o IP observado não comprova hospedagem gravável. Sem origem individual, backup/restauração e preview comprovados; nenhuma publicação de site, mudança no sitemap ou submissão.

Social: ARQ-207/224/225 preservadas como já publicadas nos registros. Nenhuma aprovação nova encontrada nos registros consultados. Instagram, LinkedIn e Google Business: zero novos envios pela rodada. A pauta de mineração tem textos e briefs, sem artes produzidas/aprovadas; não foi encaminhada para aprovação nem publicada. Não foi revalidada a leitura de todos os conectores nesta rodada, e não se infere ausência de posts manuais. Sem anúncios, gastos, atribuição UTM ou métricas de indexação.
