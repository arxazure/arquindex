# Especificações de melhoria — ARQ-157 a ARQ-162 — 14/12/2026 (noite)

## Controle

Preparação e validação técnica; não é publicação. Nenhum FTP, deploy, sitemap, submissão ou divulgação foi executado.

Auditoria-base: [run 49421406991](https://github.com/arxazure/arquindex/actions/runs/49421406991), commit `bf24f27583d9ce1d5ac5d9342a3ec66c3d86f0e2`.

Evidências:
- HTTP: artefato `16823212923`, digest `sha256:7138b3074b3fedf26fac38ac2a84ad900c6ef53e2620b46956a4692ce2ddf789`;
- mobile/desktop: artefato `16823901954`, digest `sha256:ef83fd628a4985322528e7225f658997ab7addb05c31f19e798012b78a46f221`;
- ARQ-160: [run 49421776411](https://github.com/arxazure/arquindex/actions/runs/49421776411), artefato `16824087256`, digest `sha256:b5403172dea0129def0cf3697e45a5b357ec125143f183e32d95283ec2eb48c5`.

A busca pelo hostname exato no branch padrão não localizou fonte HTML implantável de ARQ-160; os resultados relevantes são documentação, fila e workflows históricos. Portanto, não há alvo versionado seguro para publicação nesta rodada.

## Melhoria 1 — ARQ-160: correção responsiva validada

URL: `https://armazenamento.arquindex.com.br/`

### Diagnóstico

- HTTP 200, canonical própria, title/H1/meta, 6.040 palavras;
- logo, menu e WhatsApp presentes;
- desktop 1440/1440;
- mobile 512/390, causado pela terceira `.trust-card` e links longos;
- sem formulário, UTM ou link de proposta;
- sitemap 200 sem a raiz.

### Resultado do teste

O CSS isolado converteu a grade para uma coluna abaixo de 760 px, limitou largura e permitiu quebra segura. Resultado: 512/390 → 390/390, mantendo HTTP 200.

### Condição para publicar

1. localizar document root/origem real;
2. criar backup restaurável e hash antes/depois;
3. aplicar diff mínimo apenas ao alvo ARQ-160;
4. validar 390/390 e 1440/1440, conteúdo, canonical e WhatsApp;
5. confirmar deploy antes de alterar sitemap;
6. preservar o bloqueio editorial: a página precisa ter papel próprio frente a guarda, digitalização e gestão documental.

## Melhoria 2 — sitemap das páginas já publicadas

URLs fora do sitemap local:
- ARQ-157;
- ARQ-158;
- ARQ-159;
- ARQ-160;
- ARQ-162.

ARQ-161 já está listada e deve ser preservada.

### Remediação segura

- confirmar document root e backup do sitemap de cada host;
- inserir apenas a raiz canonical 200;
- manter XML válido, URL absoluta e sem duplicatas;
- validar resposta 200 e presença da URL após upload;
- submeter somente quando a integração estiver disponível e guardar resposta;
- não afirmar indexação a partir da simples inclusão.

Não atualizar os cinco sitemaps enquanto a issue #175 e a localização de origem permanecerem pendentes.

## Melhoria 3 — conversão sem duplicar conteúdo

As seis páginas têm WhatsApp, mas nenhuma possui formulário. ARQ-157/158/159/160/161/162 também não exibem UTM ou link de proposta na auditoria atual.

### Proposta por intenção

- ARQ-157: “Avaliar organização e guarda de documentos de RH”, condicionada à confirmação de atendimento em Santa Luzia;
- ARQ-158: “Solicitar diagnóstico LGPD”, sem promessa de conformidade automática;
- ARQ-159: “Planejar piloto Alfresco”, distinguindo arquitetura, migração, versão, recuperação e sustentação;
- ARQ-160: “Avaliar o procedimento para o acervo”, após definir papel próprio;
- ARQ-161: “Mapear localização e cadeia de custódia”;
- ARQ-162: “Avaliar piloto de automação documental”, com revisão humana, privacidade e integrações.

Cada CTA deverá apontar a um serviço verificado, usar UTM única por ficha e evento de lead somente após teste de analytics. Formulário só pode ser incluído após validar destino, consentimento/aviso de privacidade, antispam e recebimento real.

## Páginas preservadas

ARQ-157, ARQ-158, ARQ-159, ARQ-161 e ARQ-162 mantêm HTTP 200, canonical própria, identidade, WhatsApp e mobile 390/390. Seus hashes e datas de publicação anteriores permanecem inalterados; não houve material novo suficiente para republicação ou nova peça social.

## Critérios de aceite

Backup restaurável, origem confirmada, diff aprovado, HTTP 200, canonical correta, um H1, meta completa, identidade oficial, 390/390 e 1440/1440, links válidos, CTA testado, sitemap somente após deploy e resposta de submissão guardada quando suportada.

ARQ-007 e ARQ-099 permanecem preservadas. Nenhuma posição, indexação ou lead foi presumido.
