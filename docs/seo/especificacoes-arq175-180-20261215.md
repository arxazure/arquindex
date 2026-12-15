# Especificações de melhoria — ARQ-175 a ARQ-180 — 15/12/2026 (noite)

## Controle

Rodada de auditoria e validação sem escrita em produção. A credencial FTPS HomeHost havia retornado `530 Login authentication failed` na rodada da tarde; por segurança, não houve nova tentativa de publicação. ARQ-007 e ARQ-099 permaneceram preservadas.

## Evidências

- auditoria HTTP: [run 49676707560](https://github.com/arxazure/arquindex/actions/runs/49676707560), commit `cf8135b7790cf1b3a81c129c426af0869659f940`;
- artefato HTTP `16943402721`, `sha256:8cd5cd319c46651a4d759f27cb6ebace410f16c2e966b4689322ed920b7903d9`;
- mobile/desktop: [run 49677479229](https://github.com/arxazure/arquindex/actions/runs/49677479229), commit `61e110f93c8c9928b103ea535eb86c23a039241d`;
- artefato mobile `16943783940`, `sha256:8771be0342030942b72a1f6ac8d4d776f018e5ab9602314a3d2dcbf806bca1f3`;
- validação de intenção: [run 49677096340](https://github.com/arxazure/arquindex/actions/runs/49677096340), commit `7d7937857fa4b305eada8c42aee7968ff39767ad`;
- artefato de intenção `16944326480`, `sha256:4c25f7cb2546d5e8f9d47b36fd82c84a32b79755026a18ce971ac19fba57110e`.

As seis URLs resolveram para `177.234.150.42`, negociaram TLS 1.3 e responderam HTTP 200. Todas apresentam canonical única, meta robots indexável, logo, menu, WhatsApp e ausência de overflow em 390 e 1440 px.

## Melhoria 1 — ARQ-175: alinhar intenção de custo

### Antes

- title menciona preços, escopo e critérios;
- H1 e meta description são genéricos de digitalização em Belo Horizonte;
- 5.792 palavras no parser HTTP;
- sem formulário, UTM ou link de proposta;
- sitemap 200 sem a raiz.

### Correção validada

- title: “Quanto custa digitalizar documentos? Fatores de orçamento | Arquindex”;
- H1: “Quanto custa digitalizar documentos? Fatores que definem o orçamento”;
- descrição baseada em volume, estado do acervo, preparo, resolução, OCR, indexação, logística, prazo e segurança;
- nenhum preço foi inventado;
- canonical, layout e 390/390 preservados.

Publicação exige confirmar preços/ofertas atuais, origem do HTML, backup individual e FTPS funcional.

## Melhoria 2 — ARQ-179: quando contratar DPO terceirizado

### Antes

H1 e descrição eram iguais aos da página pilar ARQ-180.

### Correção validada

- title: “Quando contratar DPO terceirizado: critérios e etapas | Arquindex”;
- H1: “Quando contratar um DPO terceirizado”;
- descrição orientada a critérios, comparação interno/terceirizado, etapas e limites de escopo;
- canonical e mobile preservados.

A página deve responder “quando contratar” e não repetir a oferta pilar.

## Melhoria 3 — ARQ-180: pilar DPO as a Service

### Antes

H1 e descrição duplicavam ARQ-179.

### Correção validada

- title: “DPO as a Service: responsabilidades e entregáveis | Arquindex”;
- H1: “DPO as a Service para apoiar a governança de privacidade”;
- descrição orientada a responsabilidades, entregáveis, limites e acompanhamento;
- canonical e mobile preservados.

Antes de publicar, validar oferta, preços vigentes, responsabilidades contratuais e limites reais do serviço.

## Páginas preservadas

- ARQ-176: conteúdo específico de mapeamento de dados, 3.384 palavras, três artigos, canonical própria e 390/390; fora do sitemap.
- ARQ-177: gestão da informação e documentos, 5.805 palavras, canonical própria e 390/390; fora do sitemap.
- ARQ-178: guia independente sobre assinaturas eletrônicas, 390 palavras, canonical própria, 390/390 e única URL da faixa presente no sitemap; preservar transparência de não afiliação e evitar alegações de marca.

Nenhuma dessas páginas foi republicada nem recebeu nova peça social.

## Pendências

1. restaurar a autenticação FTPS;
2. localizar os document roots de ARQ-175, ARQ-179 e ARQ-180;
3. fazer backup individual com hash e teste de restauração;
4. aplicar somente as correções validadas, com diff;
5. confirmar HTTP 200, canonical, conteúdo e mobile após deploy;
6. só então atualizar sitemap e submeter com resposta armazenável.

Não há afirmação de indexação, posição ou leads.
