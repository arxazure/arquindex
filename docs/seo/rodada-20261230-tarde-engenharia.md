# Engenharia, saúde e fila editorial — 30/12/2026, tarde

[Auditoria GitHub Actions](https://github.com/arxazure/arquindex/actions/runs/52804308982) · [commit](https://github.com/arxazure/arquindex/commit/ea38956cc506c72f93e83f1f8ecc55d5ca3d06fd). Estado ao registrar: **em fila**, sem log ou artefato de resultados. Não marcar data de revisão técnica com base no agendamento do teste. Reconciliar o resultado desse run antes de executar amostra equivalente.

| Ficha | Destino submetido ao teste | Estado |
|---|---|---|
| ARQ-224 | https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/pedro-leopoldo/ | QA de 30/12 pendente; divulgação de 24/12 já concluída, não reenviar |
| ARQ-236 | https://www.arquindex.com.br/digitalize/pedro-leopoldo/ | QA pendente; acesso pela ferramenta web não comprovado, sem diagnóstico HTTP |
| ARQ-235 | https://www.arquindex.com.br/digitalize/lagoa-santa/ | QA pendente; acesso pela ferramenta web não comprovado, sem diagnóstico HTTP |
| ARQ-039 | https://ocr-prontuarios-contagem.arquindex.com.br/ | QA pendente; acesso pela ferramenta web não comprovado, sem diagnóstico HTTP |
| ARQ-167 | https://databook.arquindex.com.br/ | QA de 30/12 pendente; [última evidência 28/12](./rodada-20261228-tarde-engenharia.md) |
| Manifesto de 56 | https://escanearprontuariomedicoemcontagem.arquindex.com.br/ | Não classificar existência ou publicação sem resultado novo |

Escopo do teste pendente: DNS, TLS, HTTP, canonical e Open Graph, title/H1/description, mobile/desktop, robots, sitemap, links, comparação de texto, CTA e detecção de formulário sem envio. ARQ-235/236 têm histórico de implantação seletiva no [commit anterior](https://github.com/arxazure/arquindex/commit/3d7f56d8d09eb506ab91b581031b96875dc8dae8), não confirma deploy novo nem acesso de escrita. [Issue #28](https://github.com/arxazure/arquindex/issues/28) permanece aberta; origem gravável, restauração e preview não comprovados. Sem FTP de escrita, deploy, DNS, atualização de sitemap ou submissão. Capture público permanece na referência da [manhã](./rodada-20261230-manha-alfresco.md); sem edição, formulários acionados ou mudança de produto.

**Melhoria reversível:** [pauta e bloco técnico sobre junções em plantas digitalizadas](./rascunho-arq236-conferencia-planta-partes-20261230.md), [commit](https://github.com/arxazure/arquindex/commit/60640333776686c105aec09588ae1269126591a2), fonte FADGI, autoria proposta, exemplo fictício e link candidato de Databooks. Vinculado ao planejamento de sete dias, sem nova URL, garantia de escala ou anúncio de produto. Só promover quando página, CTA e prévia forem validados.

**Social:** conciliação do [lote ARQ-224](./publicacao-social-arq224-20261224.md) e do [lote 26/12](./publicacao-social-lote-20261226-noite.md) preservada. ARQ-224: Instagram 17966237889297346, LinkedIn 7541914426472357888, Google Business 8035046559732509094 (visível conforme ledger de 25/12). Nenhum reenvio, aprovação específica nova no histórico consultado ou arte final. Novos envios documentados: Instagram 0, LinkedIn 0, Google Business 0. Sem inferir post manual, anúncio, gasto ou atribuição. Limites Canva/Windsor não retestados e conexões não integralmente revalidadas. ARQ-007/099 preservadas.

## Reconciliação e fechamento — 30/12/2026, noite (Brasília)

A execução da tarde **concluiu com sucesso**; esta atualização substitui o estado pendente registrado acima. Não houve segundo teste das mesmas URLs à noite. [Job](https://github.com/arxazure/arquindex/actions/runs/52804308982/job/163449511322) · artefato 18273740062, `sha256:d6f1e38991fce92f90c457c21194cda6b495ead8c9c04032fb6b884198142c90`.

| Ficha | HTTPS e canonical | Mobile; desktop | robots.txt; sitemap consultado | Links locais/proposta/UTM/forms |
|---|---|---|---|---|
| [ARQ-224](https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/pedro-leopoldo/) | 200; TLS válido; canonical própria | 390/390; 1440/1440 | 200; 200 (não localizada) | 18/2/2/0 |
| [ARQ-236](https://www.arquindex.com.br/digitalize/pedro-leopoldo/) | 200; TLS válido; canonical própria | 390/390; 1440/1440 | 200; 200 (não localizada) | 13/0/1/0 |
| [ARQ-235](https://www.arquindex.com.br/digitalize/lagoa-santa/) | 200; TLS válido; canonical própria | 390/390; 1440/1440 | 200; 200 (não localizada) | 13/0/1/0 |
| [ARQ-039](https://ocr-prontuarios-contagem.arquindex.com.br/) | 200; TLS válido; canonical própria | 390/390; 1440/1440 | 200; 200 (não localizada) | 24/3/1/0 |
| [ARQ-167](https://databook.arquindex.com.br/) | 200; TLS válido; canonical própria | 390/390; 1440/1440 | 200; 200 (localizada) | 0/1/4/0 |
| [MANIFEST-SAUDE-CONTAGEM](https://escanearprontuariomedicoemcontagem.arquindex.com.br/) | Falha DNS; HTTPS não comprovado | — | — | — |

| Ficha | Title | H1 | Description | og:url |
|---|---|---|---|---|
| ARQ-224 | Databooks de Engenharia em Pedro Leopoldo · Arquindex | Databooks de engenharia e gestão documental em Pedro Leopoldo | Databooks de engenharia em Pedro Leopoldo: laudos, certificados, documentos de equipamentos, revisões, OCR, GED e ECM Alfresco conforme escopo. | https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/pedro-leopoldo/ |
| ARQ-236 | Digitalize em Pedro Leopoldo: digitalização de documentos · Arquindex | Digitalize seus documentos em Pedro Leopoldo | Digitalize seus documentos em Pedro Leopoldo. Orientações para laudos, certificados e documentação de equipamentos, OCR, indexação e orçamento direto com a Arquindex. | https://www.arquindex.com.br/digitalize/pedro-leopoldo/ |
| ARQ-235 | Digitalize em Lagoa Santa: digitalização de documentos · Arquindex | Digitalize seus documentos em Lagoa Santa | Digitalize seus documentos em Lagoa Santa. Orientações para registros de atendimento e documentação de clínicas, OCR, indexação e orçamento direto com a Arquindex. | https://www.arquindex.com.br/digitalize/lagoa-santa/ |
| ARQ-039 | Ocr Prontuarios Contagem · OCR e indexação de documentos em Contagem · Arquindex | OCR e indexação de documentos em Contagem para saúde e prontuários. | Entenda como a Arquindex aplica OCR e indexação de documentos em Contagem para saúde e prontuários, com foco em rastreabilidade, produtividade, LGPD, organização documental e acesso rápido à informação. | https://www.arquindex.com.br/index-seo.html |
| ARQ-167 | Montagem de databooks: documentos, revisões e aceite · Arquindex | Montagem de databooks: documentos, revisões e aceite | Guia para estruturar databooks técnicos: índice mestre, documentos por equipamento, controle de revisões, pendências, conferência e critérios de aceite. | ausente |

- **ARQ-224:** conserva canonical e Open Graph próprios, indicadores de logo/menu/WhatsApp e CTAs. Não reenviar lote.
- **ARQ-235/236:** mesmo padrão de estrutura, com descrição setorial própria. Similaridade Jaccard das sequências de cinco palavras após normalização dos municípios = 0,715; não é porcentagem de cópia. Imagem de logo não detectada nas duas. Preservar distinção saúde/engenharia e não replicar o mesmo artigo nas duas cidades.
- **ARQ-039:** canonical própria e og:url para /index-seo.html. Tratar a prévia antes de considerar divulgação. Não inferir atendimento clínico ou unidade local.
- **ARQ-167:** 200 e sitemap confirmados para link contextual de montagem de databooks; og:url ausente. Não presumir conversões.
- **Manifesto:** `escanearprontuariomedicoemcontagem.arquindex.com.br` apresentou falha pública de resolução no executor; não é confirmação autoritativa de NXDOMAIN. Isso não se confunde com ARQ-039, outro host com 200. Revalidação parcial; [linha de base dos 56](https://github.com/arxazure/arquindex/blob/e98d83f4f3885a62b6bf38446d01efecb66a48c8/docs/seo/rodada-20261207-manha-inventario56-fechamento.md) preservada.

IP compartilhado não prova hospedagem contratual ou acesso de escrita. Os cinco 200 foram diretos e apresentaram um H1 de origem. Largura sem mídia/fontes, sem QA visual integral de marca/rodapé; contagens não atestam originalidade integral nem funcionamento de links, eventos ou CTAs. Nenhum formulário ou WhatsApp acionado. Sem deploy, DNS, sitemap ou submissão. Capture preservado no estado público auditado pela manhã; não houve novo checkout ou preview.

**Pauta de governança:** [rascunho de recuperação ARQ-212](./rascunho-arq212-evidencia-restauro-20261228.md) atualizado ([commit](https://github.com/arxazure/arquindex/commit/d20453cbb352d7509d882f777610c1a779971cf2)), com distinção entre resultado técnico e aceite operacional, sem novo artigo duplicado nem claim de conformidade. Inclui variações de trabalho para três canais; sem mídia final, destino aprovado ou envio. Radar independente não alterado.

**Fechamento diário social:** [manhã](./rodada-20261230-manha-alfresco.md), tarde e noite: Instagram 0, LinkedIn 0, Google Business 0 novos envios documentados, sem inferir publicações manuais. Nenhum lote novo com aprovação exata foi localizado no histórico consultado; nenhum envio parcial desta rotina ou falha transitória de publicação nova a recuperar. Lotes confirmados preservados. Sem anúncio, gasto, DM ou métricas de atribuição; limites anteriores de Canva/Windsor não retestados e conexões não integralmente revalidadas. Planejamento de sete dias não é estoque aprovado. ARQ-007/099 preservadas.
