# Rodada de 01/01/2027 — noite — LGPD e diagnóstico de privacidade

6 destinos verificados: 5 páginas HTTP 200 com canonical própria; 1 host histórico não resolveu no runner. Sem escrita em produção.

[Workflow](https://github.com/arxazure/arquindex/actions/runs/53218130375) · commit `434de164250d1ea5495bcf2e8467cd4efbce87e8` · [evidência JSON](https://github.com/arxazure/arquindex/actions/runs/53218130375/artifacts/18432134108) · `sha256:151ba148db24fa019524636489d0876b14d8a76617621dee1258df8e3f044b34`.

| Ficha | Rede/HTTP | Canonical/og:url | Robots/sitemap raiz | Mobile; desktop (viewport/conteúdo, px) | Links internos/proposta/UTM/forms |
|---|---|---|---|---|---|
| [ARQ-212](https://www.arquindex.com.br/lgpd-consultoria.html) | DNS/TLS OK · 200 | própria / ausente | 200/200; URL não localizada | 390/390; 1440/1440 | 62/5/0/0 |
| [ARQ-008](https://faz-consultoria-adequacao-lgpd.arquindex.com.br/como-escolher.html) | DNS/TLS OK · 200 | própria / igual | 200/200; URL encontrada | 390/390; 1440/1440 | 36/4/2/0 |
| [ARQ-110](https://empresas-adequacao-lgpd-paulo.arquindex.com.br/diagnostico.html) | DNS/TLS OK · 200 | própria / igual | 200/200; URL encontrada | 390/390; 1440/1440 | 36/3/1/0 |
| [ARQ-165](https://consultorias-adequacao-lgpd-diagnostico-completo-privacidade.arquindex.com.br/) | DNS/TLS OK · 200 | própria / divergente | 200/200; URL não localizada | 390/512; 1440/1440 | 26/0/0/0 |
| [ARQ-186](https://essenciais-oferecidos-por-consultoria-lgpd.arquindex.com.br/) | DNS/TLS OK · 200 | própria / divergente | 200/200; URL não localizada | 390/390; 1440/1440 | 26/1/0/0 |
| [MANIFEST-DPO-CONTAGEM](https://dpoemcontagem.arquindex.com.br/) | Não resolveu no runner | — | — | — | — |

- **ARQ-212** — Title: Consultoria de Adequação LGPD em Belo Horizonte | Arquindex · H1: Consultoria de adequação LGPD para empresas · Description: Consultoria LGPD com diagnóstico, mapa de dados, prioridades, políticas e plano de adequação. Projeto dimensionado ao porte e risco da empresa. · Meta robots: index,follow,max-image-preview:large.
- **ARQ-008** — Title: Como Escolher Consultoria LGPD | Critérios Práticos | Arquindex · H1: Como escolher uma consultoria LGPD: escopo, evidências e acompanhamento · Description: Compare consultorias LGPD por escopo, entregas, responsáveis, evidências, suporte e critérios de aceite antes de contratar. · Meta robots: index,follow,max-image-preview:large.
- **ARQ-110** — Title: Diagnóstico LGPD: Escopo, Entregáveis e Responsáveis | Arquindex · H1: Como definir o escopo de um diagnóstico e plano de adequação LGPD · Description: Veja como delimitar tratamentos, riscos, responsáveis, entregáveis e prioridades de um diagnóstico LGPD sem promessa automática de conformidade. · Meta robots: index,follow,max-image-preview:large.
- **ARQ-165** — Title: Consultorias Adequacao Lgpd Diagnostico Completo Privacidade | consultoria LGPD e DPO as a Service em Belo Horizonte | Arquindex · H1: consultoria LGPD e DPO as a Service em Belo Horizonte para empresas. · Description: Entenda como a Arquindex aplica consultoria LGPD e DPO as a Service em Belo Horizonte para empresas, com foco em rastreabilidade, produtividade, LGPD, organização documental e acesso rápido à informação. · Meta robots: index,follow,max-image-preview:large.
- **ARQ-186** — Title: Essenciais Oferecidos Por Consultoria Lgpd | consultoria LGPD e DPO as a Service em Belo Horizonte | Arquindex · H1: consultoria LGPD e DPO as a Service em Belo Horizonte para empresas. · Description: Entenda como a Arquindex aplica consultoria LGPD e DPO as a Service em Belo Horizonte para empresas, com foco em rastreabilidade, produtividade, LGPD, organização documental e acesso rápido à informação. · Meta robots: index,follow,max-image-preview:large.

- **ARQ-212:** pilar preservado; o detector achou WhatsApp/menu/logo e rota de orçamento. Não localizada no sitemap raiz consultado; não redirecionar para rota alternativa que retornou 404 em 31/12, não retestada nesta rodada. Sem mudança no destino do post de 26/12.
- **ARQ-008 e ARQ-110:** sitemaps locais incluem a URL; canonical coincide com og:url. Preservar as distinções entre escolha de consultoria e escopo de diagnóstico. ARQ-110/165 tiveram só 0,3% de similaridade de sequências de cinco palavras do texto principal nesta amostra; isso não prova originalidade nem exclui sobreposição de intenção. Não juntar rotas com essa métrica.
- **ARQ-165:** permanece 512 px de conteúdo em viewport de 390 px. `og:url` aponta para `https://www.arquindex.com.br/index-seo.html`, divergente da canonical própria, e não foi detectada rota de proposta. Candidato a reparo isolado de overflow e Open Graph após confirmar arquivo, restauração, design e preview; sem ajuste cego no tema, CTA ou canonical.
- **ARQ-186:** `og:url` também aponta para `index-seo.html`; rota de orçamento detectada, mas não validada como conversão. Conferir quebra de intenção com o pilar e utilidade dos entregáveis antes de ligar ao rascunho; não usar valores da página sem confirmação.
- **Inventário:** manifesto contém `dpoemcontagem.arquindex.com.br`; o runner não resolveu o host. HTTPS e publicação não comprovados; não é NXDOMAIN autoritativo. [Linha de base dos 56](./rodada-20261207-manha-inventario56-fechamento.md) preservada. Hoje, rechecagens pontuais de digitalização Nova Lima, ECM Contagem e DPO Contagem; não é um recenso recente dos 56.
- **Capture:** [raiz pública verificada de manhã](./rodada-20270101-manha-ocr.md) e [central de manuais verificada à tarde](./rodada-20270101-tarde-databooks.md). Não houve novo checkout, preview, restauração ou deploy confirmado. Preservadas rotas, formulários e dados.
- **Limites:** teste Chromium com mídia/fontes/imagens bloqueadas; não comprova rodapé, aspecto visual completo, botão flutuante ou funcionamento de todo CTA. Contagem de links não é teste de formulário, evento ou lead. Sinal do servidor HTTP não identifica origem de escrita. [#28 HomeHost](https://github.com/arxazure/arquindex/issues/28) aberta, nenhum backup restaurável e ambiente de escrita/preview demonstrado para os alvos; sem FTP, alteração de DNS/sitemap, Search Console/Bing/IndexNow, posição ou indexação alegadas. ARQ-007 e ARQ-099 preservadas.

## Fechamento editorial e social

[Rascunho LGPD](./rascunho-lgpd-handoff-20270101.md), commit `e25d477b96398e319b588fc13f5f17e3a06df84a`: encaminhar tarefa interna sem replicar o dossiê, com fonte primária e exemplo fictício. [Fila](./fila-editorial-20261229-20270104.md), commit `e41050d4e9a55ec511844d32b50b0b2b4910359b`: pautas planejadas, textos e briefs, não sete dias com arte final.

[ARQ-207](./revisao-social-20261219-manha.md) e [lote de 26/12](./publicacao-social-lote-20261226-noite.md) continuam encerrados; não reenviar, não corrigir o post antigo com UTM divergente. Não localizado novo pacote aprovado nos registros consultados, nem falha transitória que justifique recuperação. Operações de publicação dos três conectores estão disponíveis no catálogo; isso não é verificação de sessão/autorização de escrita. Sem nova chamada de criação ou repetição de leitura Windsor limitada, sem nova geração Canva enquanto não houver mudança comprovada, sem DM de peças incompletas. Não audita postagens manuais externas ao registro.

| Perfil oficial | Confirmados novos nos registros de 01/01 | Estado |
|---|---:|---|
| Instagram @arquindex | 0 | arte final e aprovação pendentes |
| LinkedIn Arquindex BH | 0 | arte final e aprovação pendentes |
| Google Business Arquindex em BH | 0 | arte final e aprovação pendentes |

Consolidação do dia: 18 verificações nas três rodadas (15 HTTP 200, das quais 14 com canonical própria; 3 falhas de resolução na amostra do inventário). Nenhum deploy, submissão ou post comprovado pela rotina; não compensar com duplicatas.
