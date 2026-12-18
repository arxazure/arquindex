# Especificações de melhoria — ARQ-193 a ARQ-198 — 18/12/2026 (tarde)

## Controle

Seis URLs auditadas e três melhorias validadas em ambiente isolado. Não houve escrita em produção. O último estado comprovado do FTPS HomeHost continua sendo falha `530 Login authentication failed` em 15/12/2026; portanto, nenhum document root foi alterado sem backup. ARQ-007 e ARQ-099 permaneceram preservadas.

## Evidências

- auditoria: [run 50351541761](https://github.com/arxazure/arquindex/actions/runs/50351541761), commit `4e487d5369e8f0d4f23f6a215d5bf311d53bbfce`;
- HTTP: artefato `17251587067`, `sha256:6e57bd50699d1769546b81d128155894f971cc0c9b2a3286ebc8b58f01318ead`;
- mobile: artefato `17251810556`, `sha256:35962a3c7020cbc6fca464e0146f75548493eefcdb08fe0700ed607fcfe54cd9`;
- validação: [run 50351856056](https://github.com/arxazure/arquindex/actions/runs/50351856056), commit `47d2272a8badfac567964b469825710b4ebf9ddf`;
- validação: artefato `17250882298`, `sha256:708fb4ef9f98d1fbe450d2d6b94fbb966107e01f9e49e77929e97087e6cbb2aa`.

Todas as seis URLs resolveram para `177.234.150.42`, negociaram TLS 1.3, responderam HTTP 200, declararam canonical própria e expuseram robots.txt e sitemap.xml em HTTP 200. Nenhum sitemap contém sua respectiva raiz.

## Melhoria 1 — ARQ-193: IA documental

Validação aprovada sem publicação:

- title: “Automação e IA documental com revisão humana | Arquindex”;
- H1: “Automação e inteligência artificial aplicada a documentos”;
- descrição diferencia classificação, extração, busca e conferência, exigindo revisão humana e limites;
- canonical, identidade, WhatsApp e layout 390/390 preservados;
- nenhuma capacidade, integração ou resultado comercial foi inventado.

A aplicação depende de confirmar a oferta real de IA documental, entradas aceitas, revisão humana, privacidade, integrações e limites.

## Melhoria 2 — ARQ-196: privacidade

Validação aprovada sem publicação:

- mobile: 512/390 → 390/390;
- title: “Privacidade e proteção de dados na prática | Arquindex”;
- H1: “Privacidade e proteção de dados: controles, direitos e evidências”;
- descrição diferencia a página pela governança de controles, titulares, registros, incidentes e evidências;
- canonical, identidade e WhatsApp preservados.

O corpo publicado continua equivalente ao cluster LGPD. A página deve ser consolidada ou receber conteúdo próprio antes de qualquer publicação.

## Melhoria 3 — ARQ-198: remover alegação comparativa

Validação aprovada sem publicação:

- mobile: 512/390 → 390/390;
- title alterado de alegação de “melhores consultorias” para “Como avaliar uma consultoria de adequação à LGPD | Arquindex”;
- H1: “Critérios para avaliar consultorias de adequação à LGPD”;
- descrição usa critérios verificáveis: escopo, entregáveis, responsabilidades, evidências, acompanhamento e limites;
- canonical, identidade e WhatsApp preservados.

Nenhum ranking, comparação ou caso foi inventado. A URL continua semanticamente problemática; avaliar redirecionamento ou conteúdo de critérios antes de publicar.

## Páginas preservadas

- ARQ-194: São Vicente/compras, 6.115 palavras e 512/390. Atendimento e logística locais não comprovados; não promover.
- ARQ-195: pilar LGPD/DPO em BH, 5.852 palavras e 390/390. Publicação e hash preservados.
- ARQ-197: São Vicente/jurídico, 6.061 palavras e 512/390. Atendimento e logística locais não comprovados; não promover.

## Conversão, sitemap e divulgação

Nenhuma página possui formulário ou link UTM. ARQ-193 e ARQ-195 têm um link classificado como orçamento/proposta/agendamento; os demais não. Nenhum CTA, evento ou oferta foi criado sem origem editável e confirmação comercial. Nenhum sitemap foi alterado e nenhum envio foi feito a Search Console, Bing ou IndexNow.

Não foi criada peça social: as páginas locais não têm atendimento comprovado e as melhorias ainda não estão publicadas. ARQ-007 e ARQ-099 não foram repetidas.

## Inventário de subdomínios

Não houve nova varredura integral dos 56 nomes nesta rodada. Permanece a evidência consolidada de 07/12/2026: 56 nomes examinados, 55 NXDOMAIN e `adequacaolgpd.arquindex.com.br` em HTTP 200, porém canonicalizando o site principal e sem publicação autônoma comprovada. Cobertura parcial.

## Pendências

1. restaurar e comprovar autenticação FTPS;
2. localizar e fazer backup dos document roots de ARQ-193, ARQ-196 e ARQ-198;
3. confirmar a oferta real de IA documental antes de aplicar ARQ-193;
4. decidir consolidação ou intenção própria para ARQ-196;
5. substituir a alegação comparativa de ARQ-198 e avaliar a própria URL;
6. comprovar atendimento/logística antes de qualquer ação em ARQ-194 e ARQ-197;
7. atualizar sitemaps somente após deploy comprovado.

Não há afirmação de indexação, posição ou leads.
