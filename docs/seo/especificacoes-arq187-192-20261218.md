# Especificações de melhoria — ARQ-187 a ARQ-192 — 18/12/2026 (manhã)

## Controle

Rodada retomada por deduplicação: o workflow de auditoria de 16/12/2026 havia concluído, mas a fila e o relatório não tinham sido consolidados. Foram auditadas seis URLs e validadas três melhorias isoladas. Não houve escrita em produção: a autenticação FTPS HomeHost continua sem evidência de restauração após o erro `530 Login authentication failed` de 15/12/2026. ARQ-007 e ARQ-099 permaneceram preservadas.

## Evidências

- auditoria: [run 49862651436](https://github.com/arxazure/arquindex/actions/runs/49862651436), commit `b6790456f8b786b4ca3229d23df99c1e6a4bd821`;
- HTTP: artefato `17029657492`, `sha256:d636124c5b12d1b26181d5506709cae5fcd9d61fece50fb0a714e0c7c0950a8f`;
- mobile: artefato `17030093300`, `sha256:f78b57668b1468ad3f813cc2079c3d58f41353257f75a83d3989994118441aa7`;
- validação: [run 50287489712](https://github.com/arxazure/arquindex/actions/runs/50287489712), commit `d2545a44c62608b51e442361789c5f3d74784a6d`;
- validação: artefato `17220664552`, `sha256:a91fbcdefe3eed136ddb38132e4c24059b79a0ed29c543e57fe74b3f40d0720c`.

Todas as seis URLs resolveram para `177.234.150.42`, negociaram TLS 1.3 e responderam HTTP 200.

## Melhoria 1 — ARQ-187

Validação aprovada sem publicação:

- mobile: 512/390 → 390/390;
- title: “O que faz uma consultoria de adequação à LGPD | Arquindex”;
- H1: “O que faz uma consultoria de adequação à LGPD”;
- descrição limitada a etapas, entregáveis e limites, sem prometer conformidade;
- canonical, logo, menu e WhatsApp preservados.

A aplicação depende de localizar a origem, fazer backup e verificar os entregáveis reais da oferta.

## Melhoria 2 — ARQ-188

Validação aprovada sem publicação:

- canonical corrigida de `https://www.arquindex.com.br/output/gestao-da-informacao.arquindex.com.br/index.html` para a própria raiz;
- title sem duplicação: “Organização da informação, GED e ECM: diferenças | Arquindex”;
- H1: “Organização da informação, GED e ECM: entenda as diferenças”;
- descrição diferencia organização, GED e ECM sem tratá-los como sinônimos;
- mobile permaneceu 390/390.

A página publicada ainda tem 314 palavras e não possui logo ou WhatsApp. A identidade e o conteúdo original precisam ser tratados no arquivo de origem, sem injeção indiscriminada.

## Melhoria 3 — ARQ-189

Validação aprovada sem publicação:

- mobile: 512/390 → 390/390;
- title: “Gestão especializada de adequação à LGPD | Arquindex”;
- H1 alinhado à intenção do hostname;
- descrição baseada em diagnóstico, prioridades, responsáveis, evidências e acompanhamento;
- canonical, logo, menu e WhatsApp preservados.

O corpo publicado continua genérico de gestão documental. A correção não deve ser publicada sem conteúdo próprio e sem revisão da sobreposição com ARQ-186/187/203.

## Páginas preservadas

- ARQ-190: HTTP 200, canonical própria, identidade, WhatsApp e 390/390; intenção de IA ainda genérica e sitemap sem a raiz.
- ARQ-191: HTTP 200, canonical própria, identidade, WhatsApp e 390/390; sitemap sem a raiz. Nenhuma afirmação sobre método/cadeia de custódia foi criada.
- ARQ-192: `Index of /`, 28 palavras, sem canonical, descrição, robots, identidade, WhatsApp, robots.txt ou sitemap. Bloqueada.

## Conversão, sitemap e divulgação

Nenhuma das seis páginas possui formulário, link UTM ou link identificado de proposta. Não foram criados CTAs, eventos ou peças sociais sem origem editável e sem comprovação de oferta. Nenhum sitemap foi alterado, porque não houve deploy. Nenhum envio a Search Console, Bing ou IndexNow foi feito.

## Inventário de subdomínios

Não houve nova varredura integral dos 56 nomes nesta rodada. Permanece a evidência consolidada de 07/12/2026: 56 nomes examinados, 55 NXDOMAIN e `adequacaolgpd.arquindex.com.br` em HTTP 200, porém canonicalizando o site principal e sem publicação autônoma comprovada. Cobertura parcial.

## Pendências

1. restaurar e comprovar a autenticação FTPS;
2. localizar e fazer backup dos document roots de ARQ-187, ARQ-188, ARQ-189 e ARQ-192;
3. desabilitar a listagem de diretório de ARQ-192;
4. confirmar entregáveis reais antes de publicar ARQ-187;
5. completar identidade e conteúdo original de ARQ-188;
6. diferenciar ARQ-189 do cluster LGPD antes de publicar;
7. atualizar sitemaps somente após deploy comprovado.

Não há afirmação de indexação, posição ou leads.
