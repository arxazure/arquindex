# Especificações de melhoria — ARQ-169 a ARQ-174 — 15/12/2026 (tarde)

## Controle

Auditoria e validações técnicas. A única tentativa de publicação, ARQ-172, falhou na autenticação FTPS antes de leitura, backup ou escrita. Nenhuma página foi alterada em produção.

Auditoria-base: [run 49604601950](https://github.com/arxazure/arquindex/actions/runs/49604601950), commit `8f4f6d31f6604873b4907943e9cae350d6c554fb`.

Evidências:
- HTTP: `16909708027`, `sha256:d6a831b8c3c51b18fb02044e9ba3c52c5e3483170e122a4853f7cee9c0c9aa41`;
- mobile: `16911366570`, `sha256:b9381332be064504f6a41781c47169f2966f3664ecd172a6c708eeba6d9c83a3`;
- overflow ARQ-170/173: [run 49605176543](https://github.com/arxazure/arquindex/actions/runs/49605176543), artefato `16911542548`, `sha256:c47bbf216ef31c4b1f7cd0890be4a719a56663470772ddb597d58e261aaecb44`;
- estrutura ARQ-172: [run 49605172573](https://github.com/arxazure/arquindex/actions/runs/49605172573), artefato `16909239618`, `sha256:efe45d87eff27ca8104f840cc836e1244d2dd466e0db87bea98ddc202edd1159`;
- publicação ARQ-172: [run 49605723916](https://github.com/arxazure/arquindex/actions/runs/49605723916), falha `530 Login authentication failed`.

## Melhoria 1 — ARQ-170 e ARQ-173: responsividade

As duas páginas medem 512/390 por `.trust-card`; desktop permanece 1440/1440. A correção isolada levou ambas a 390/390 mantendo HTTP 200.

Publicação exige origem/document root, backup e diff individual. ARQ-170 também depende de confirmação de atendimento/logística e requisitos de saúde. ARQ-173 permanece bloqueada por intenção regional incoerente.

## Melhoria 2 — ARQ-172: reparo estrutural mínimo

URL: `https://digitalizaca.arquindex.com.br/`

### Antes confirmado

- HTTP 200;
- H1 vazio;
- duas canonicals idênticas;
- meta robots ausente;
- robots.txt 404;
- sitemap 200 contendo a raiz;
- um formulário, logo, menu e WhatsApp;
- mobile 390/390.

### Simulação validada

- H1: “Checklist para orçamento de digitalização de documentos”;
- exatamente uma canonical autoconsistente;
- meta robots `index,follow,max-image-preview:large`;
- formulário preservado;
- robots.txt planejado com `Allow: /` e referência ao sitemap.

Foi criado um publicador mínimo e reversível, com backup individual, hashes, comparação byte a byte, verificação pública e rollback. A execução parou no login FTPS antes de qualquer acesso ao document root. Não houve backup novo nem escrita.

Para publicar, a credencial HomeHost do secret `FTP_PASSWORD` precisa ser atualizada ou a conexão autorizada restabelecida. Depois, repetir apenas esse workflow e comprovar backup, HTTP 200, H1, canonical única, meta robots, formulário e robots/sitemap.

## Melhoria 3 — ARQ-173: corrigir São Paulo/Belo Horizonte

O hostname promete digitalização em São Paulo, mas title, H1 e meta descrevem Belo Horizonte. Não promover, submeter ou divulgar até:

1. confirmar atendimento/logística em São Paulo sem alegar unidade local;
2. reescrever title/H1/meta;
3. produzir conteúdo regional original e útil;
4. validar diferenciais, preços/ofertas e links contextuais;
5. aplicar o CSS responsivo já testado;
6. comprovar deploy, sitemap e resposta de submissão.

## Páginas preservadas

- ARQ-169: 3.412 palavras, canonical própria, 2 JSON-LD e 390/390; sem logo/WhatsApp/formulário; fora do sitemap; hash preservado.
- ARQ-171: 5.784 palavras, identidade/WhatsApp e 390/390; fora do sitemap; hash preservado.
- ARQ-174: 3.406 palavras, identidade/WhatsApp, 390/390; fora do sitemap; hash preservado.

Nenhuma foi republicada nem recebeu nova peça social.

## Critérios de aceite

Backup restaurável, origem confirmada, HTTP 200, canonical única, H1 útil, meta completa, identidade oficial, mobile/desktop, formulário testado, sitemap pós-deploy e submissão apenas com integração e resposta armazenável.

ARQ-007 e ARQ-099 permanecem preservadas. Nenhuma posição, indexação ou lead foi presumido.
