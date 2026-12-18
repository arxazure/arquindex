# Especificações de melhoria — ARQ-199 a ARQ-204 — 18/12/2026 (noite)

## Controle

Seis URLs auditadas e três melhorias validadas em ambiente isolado. Não houve escrita em produção. O FTPS HomeHost continua sem evidência de autenticação restaurada após `530 Login authentication failed` em 15/12/2026; portanto, nenhum arquivo foi alterado sem backup. ARQ-007 e ARQ-099 permaneceram preservadas.

## Evidências

- auditoria: [run 50412585194](https://github.com/arxazure/arquindex/actions/runs/50412585194), commit `341a3f5f0b7a8fd90b2f73a8f9a5db5ddc3673c8`;
- HTTP: artefato `17276234737`, `sha256:d701184524de4114ed3c39367768507457ad4784427ccc4a7c348b70629f8d74`;
- mobile: artefato `17277962248`, `sha256:1ad460162d297bcd39455f68a0f28e4fd902e2df08cddad0ff732b3c24edfaf6`;
- validação: [run 50412844798](https://github.com/arxazure/arquindex/actions/runs/50412844798), commit `39743d7d296df7bdb11492ee9a7c1c00b05fcbf8`;
- validação: artefato `17276354833`, `sha256:2d658cb594a34472b74904ce04e718d694b881024e367837343ac94547371a47`.

Todas as seis URLs resolveram para `177.234.150.42`, negociaram TLS 1.3 e responderam HTTP 200. Robots e sitemaps responderam HTTP 200. Somente ARQ-202 consta no próprio sitemap.

## Melhoria 1 — ARQ-199: canonical e intenção de custo

Validação aprovada sem publicação:

- canonical corrigida do caminho incorreto em `www.arquindex.com.br` para a própria URL;
- title sem a repetição tripla de “Arquindex”;
- H1: “Fatores que compõem o custo de processamento com OCR para RH”;
- descrição baseada em volume, preparação, qualidade, campos, conferência e entrega, sem publicar preço não confirmado;
- layout 390/390 preservado.

A produção ainda não possui logo ou WhatsApp e o atendimento em Niterói não está comprovado. A página não deve ser promovida antes de confirmar atendimento, preço, origem e backup.

## Melhoria 2 — ARQ-201: grandes volumes

Validação aprovada sem publicação:

- title: “Digitalização de grandes volumes: etapas e controle | Arquindex”;
- H1: “Digitalização de grandes volumes com preparação, captura e conferência”;
- descrição própria cobrindo inventário, lotes, captura, OCR, indexação, qualidade e entrega;
- canonical, identidade, WhatsApp e 390/390 preservados.

Nenhuma capacidade, prazo, volume ou equipamento específico foi inventado. A publicação depende de confirmar o processo real e localizar origem/backup.

## Melhoria 3 — ARQ-204: hub de soluções

Validação aprovada sem publicação:

- mobile: 512/390 → 390/390;
- title: “Como escolher soluções de gestão documental | Arquindex”;
- H1: “Soluções de gestão documental conforme o problema e o processo”;
- descrição diferencia digitalização, OCR, guarda, organização, GED e ECM por critérios;
- canonical, identidade e WhatsApp preservados.

O corpo publicado continua genérico. O hub precisa de arquitetura de links e conteúdo próprio antes de deploy.

## Páginas preservadas

- ARQ-200: pilar OCR, 5.805 palavras, canonical própria, identidade, WhatsApp e 390/390. Hash anterior preservado.
- ARQ-202: pequenas empresas, 6.110 palavras e 512/390; conteúdo genérico e sobreposição com ARQ-007. Não criar doorway nem nova divulgação.
- ARQ-203: entregáveis LGPD, 6.110 palavras e 512/390; sobreposição direta com ARQ-186/187. Consolidar ou diferenciar antes de editar.

## Conversão, sitemap e divulgação

Nenhuma página possui formulário ou link UTM. ARQ-200 e ARQ-201 têm um link classificado como proposta/orçamento/agendamento; as demais não. Nenhum CTA ou evento foi criado sem origem editável e confirmação comercial.

ARQ-202 é a única URL presente no próprio sitemap. Nenhum sitemap foi alterado e não houve envio a Search Console, Bing ou IndexNow.

Não foi criada peça social: nenhuma melhoria foi publicada. ARQ-007 e ARQ-099 não foram repetidas.

## Inventário de subdomínios

Não houve nova varredura integral dos 56 nomes nesta rodada. Permanece a evidência consolidada de 07/12/2026: 56 nomes examinados, 55 NXDOMAIN e `adequacaolgpd.arquindex.com.br` em HTTP 200, porém canonicalizando o site principal e sem publicação autônoma comprovada. Cobertura parcial.

## Pendências

1. restaurar e comprovar autenticação FTPS;
2. localizar e fazer backup dos document roots de ARQ-199, ARQ-201 e ARQ-204;
3. confirmar atendimento e preço antes de qualquer promoção de ARQ-199;
4. confirmar o processo real de grandes volumes para ARQ-201;
5. estruturar conteúdo e interlinks próprios para ARQ-204;
6. consolidar ARQ-202 com a arquitetura de pequenas empresas sem tocar ARQ-007;
7. consolidar ou diferenciar ARQ-203 de ARQ-186/187;
8. atualizar sitemaps apenas após deploy comprovado.

Não há afirmação de indexação, posição ou leads.
