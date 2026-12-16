# Especificações de melhoria — ARQ-181 a ARQ-186 — 16/12/2026 (manhã)

## Controle

Auditoria e validações sem escrita em produção. A autenticação FTPS HomeHost continua sem evidência de restauração após o erro `530 Login authentication failed` de 15/12/2026. ARQ-007 e ARQ-099 permaneceram preservadas.

## Evidências

- auditoria: [run 49788555415](https://github.com/arxazure/arquindex/actions/runs/49788555415), commit `a71cbc960ef4bbf4b82e7228c4a27b342a7ec3fd`;
- HTTP: artefato `16994197204`, `sha256:4d40bed023965424a3b7544de3d2951b29bd4e81ca4217751c451c83bf13b787`;
- mobile: artefato `16995026993`, `sha256:0218fb9a4a4d6be002a7369d17124758b37f7db115bc0b171710b0ca36b2cfbb`;
- ARQ-183: [run 49790558354](https://github.com/arxazure/arquindex/actions/runs/49790558354), commit `8bd3991acf653befd09153c564d42ac0bd6b2ab5`, artefato `16995462948`, `sha256:b286ab518d0fa3fb80de604ff253322f75863d9f1560e536209e76a4f2ee3de0`;
- ARQ-184 diagnóstico: [run 49789290621](https://github.com/arxazure/arquindex/actions/runs/49789290621), artefato `16995886472`, `sha256:4a3c53bff14d42e170f76364c53924a7d9743b45fb42ba4b531d66504716dc5b`.

Todas as seis URLs resolveram para `177.234.150.42`, negociaram TLS 1.3 e responderam HTTP 200.

## Melhoria 1 — ARQ-183: responsividade

### Antes

- mobile 512/390;
- desktop 1440/1440;
- canonical própria;
- identidade e WhatsApp presentes.

### Validação

O CSS isolado para a grade de confiança reduziu a página a 390/390. Canonical, logo, menu, WhatsApp e ausência de formulário foram preservados.

## Melhoria 2 — ARQ-183: intenção de confidencialidade

### Antes

Title, H1 e descrição eram genéricos de digitalização em Belo Horizonte, apesar do hostname e da consulta-alvo tratarem de confidencialidade.

### Validação

- title: “Confidencialidade na digitalização de documentos | Arquindex”;
- H1: “Confidencialidade e segurança na digitalização de documentos”;
- descrição baseada em controle de acesso, rastreabilidade, cadeia de custódia, transporte, retenção e descarte seguro;
- nenhum caso, certificação ou garantia foi inventado.

A publicação exige revisão dos diferenciais reais e origem/backup individual.

## Melhoria 3 — ARQ-184: correção estrutural proposta, responsividade ainda bloqueada

### Problemas confirmados

- canonical aponta para caminho incorreto em `www.arquindex.com.br`;
- title repete “Arquindex” três vezes;
- título/H1 afirmam “Melhores empresas” sem base comprovada;
- logo não detectado;
- mobile 554/390;
- sitemap não lista a URL.

### Estrutura proposta

- title: “Critérios para comparar empresas de digitalização | Arquindex”;
- H1: “Como comparar empresas de digitalização documental”;
- descrição baseada em critérios verificáveis;
- canonical autoconsistente;
- logo oficial reaproveitado da raiz;
- textos dos links sociais substituídos por rótulos acessíveis, preservando os destinos.

O diagnóstico identificou como primeiro ofensor a URL extensa do YouTube, com 507 px. Entretanto, as simulações completas ainda mantiveram 554/390 após a inclusão da identidade. A correção responsiva de ARQ-184 não está aprovada e não deve ser publicada.

## Bloqueio urgente — ARQ-182

ARQ-182 continua expondo `Index of /`:

- 24 palavras;
- nenhuma canonical;
- sem description ou meta robots;
- sem logo, menu ou WhatsApp;
- robots.txt 404;
- sitemap 404.

Não criar uma landing page artificial. A ação correta é localizar o document root autorizado, fazer backup, desabilitar a listagem de diretório e decidir entre reconstrução original ou redirecionamento justificado para uma página verificada.

## Páginas preservadas

- ARQ-181: ECM/GED, 5.767 palavras, canonical própria e 390/390; fora do sitemap.
- ARQ-185: 5.807 palavras, canonical própria, 390/390 e sitemap contendo a raiz.
- ARQ-186: 5.883 palavras, canonical própria e 390/390; fora do sitemap e com sobreposição no cluster LGPD.

Nenhuma recebeu nova divulgação.

## Pendências

1. restaurar autenticação FTPS;
2. localizar e fazer backup dos document roots de ARQ-182, ARQ-183 e ARQ-184;
3. tratar listagem de diretório de ARQ-182;
4. aplicar ARQ-183 somente após revisar diferenciais reais;
5. diagnosticar o segundo ofensor de layout de ARQ-184 após a inclusão do logo;
6. atualizar sitemap apenas após deploy comprovado.

Não há afirmação de indexação, posição ou leads.
