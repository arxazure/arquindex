# Especificações de melhoria — ARQ-163 a ARQ-168 — 15/12/2026 (manhã)

## Controle

Preparação e validação técnica; não é publicação. Nenhum FTP, deploy, sitemap, submissão ou divulgação foi executado.

Auditoria-base: [run 49531535357](https://github.com/arxazure/arquindex/actions/runs/49531535357), commit `55195adb108a3c39e96d9ce9b176f254c78782a4`.

Evidências:
- HTTP: artefato `16872499783`, digest `sha256:bd764089b139dd9d0ea28d57772dfeffb27bc109e8a979fbf99d4824a6347573`;
- mobile/desktop: artefato `16872069685`, digest `sha256:fac762c7c09d793b8438c6b4edba14f885c96e0c3c219a9d29e399e9fb6944c5`;
- correção responsiva: [run 49531871810](https://github.com/arxazure/arquindex/actions/runs/49531871810), artefato `16873902383`, digest `sha256:2c5236971626ffd873c90788d2008abd5a6a6c1b026432e1c0e3c823491de86b`.

A busca exata dos hostnames no branch padrão localizou documentação, filas, workflows e um script histórico para `dados.arquindex.com.br`, mas não um conjunto atual de HTMLs implantáveis para os quatro alvos. Isso não comprova o document root nem substitui backup restaurável.

## Melhoria 1 — correção responsiva compartilhada

URLs:
- ARQ-163: `https://compliance.arquindex.com.br/`;
- ARQ-165: `https://consultorias-adequacao-lgpd-diagnostico-completo-privacidade.arquindex.com.br/`;
- ARQ-166: `https://dados.arquindex.com.br/`;
- ARQ-168: `https://decreto10278-contratos-sao-paulo.arquindex.com.br/`.

### Resultado

Todas mediam 512/390 em mobile por grade de `.trust-card`; desktop era 1440/1440. O CSS isolado converteu as quatro para 390/390, mantendo HTTP 200.

### Condição para publicar

Localizar document root, obter backup e hash, aplicar diff por alvo, testar mobile/desktop, canonical, conteúdo e WhatsApp, e confirmar deploy. O teste não autoriza execução indiscriminada do script de identidade.

## Melhoria 2 — ARQ-168: corrigir intenção São Paulo/Belo Horizonte

### Diagnóstico

A URL declara São Paulo, mas title, H1 e meta description continuam “Belo Horizonte”. A página tem 6.037 palavras, canonical própria, identidade e WhatsApp, porém não possui formulário, UTM ou proposta e está fora do sitemap.

### Decisão

Não promover, enviar a buscadores ou publicar peça social até:

1. confirmar atendimento e logística para contratos em São Paulo;
2. verificar se a Arquindex possui oferta regional real sem alegar unidade local;
3. reescrever title, H1 e meta para a intenção aprovada;
4. produzir conteúdo original sobre contratos, preparação, captura, metadados, controle de qualidade e evidências;
5. citar fontes primárias aplicáveis sem prometer validade automática;
6. incluir somente 1–3 links contextuais para serviços verificados;
7. validar preço/oferta antes de qualquer menção comercial;
8. comprovar HTTP 200, canonical, conteúdo, 390/390 e sitemap após deploy.

## Melhoria 3 — diferenciar ARQ-163, ARQ-165 e ARQ-166

As três páginas possuem corpos extensos e estrutura genérica; precisam de papéis próprios antes de ampliar conteúdo ou conversão:

- ARQ-163 — compliance documental: responsáveis, controles, evidências, exceções, auditoria e ciclo de vida;
- ARQ-165 — diagnóstico LGPD: inventário, entrevistas, mapa de dados, bases legais, riscos, plano priorizado e limites; sem promessa de conformidade automática;
- ARQ-166 — governança de dados/documentos: fontes, classificação, qualidade, metadados, acesso, retenção, linhagem e responsáveis.

Cada página deve ter CTA específico com UTM única e evento testado. Formulário exige destino, aviso de privacidade, antispam e recebimento comprovado. As raízes só entram nos sitemaps após backup e deploy verificado.

## Páginas preservadas

- ARQ-164: HTTP 200, canonical própria, 5.788 palavras, identidade, WhatsApp e 390/390; hash de publicação preservado; fora do sitemap.
- ARQ-167: HTTP 200, canonical própria, 733 palavras, 2 JSON-LD, 4 links UTM, proposta, 390/390 e sitemap contendo a raiz; hash preservado.

Não houve fonte ou material novo suficiente para republicar ARQ-164 ou ARQ-167, nem para repetir divulgação.

## Critérios de aceite

Backup restaurável, origem confirmada, diff aprovado, HTTP 200, canonical correta, title/H1/meta coerentes, identidade oficial, 390/390 e 1440/1440, links válidos, CTA testado, sitemap somente após deploy e resposta de submissão guardada quando suportada.

ARQ-007 e ARQ-099 permanecem preservadas. Nenhuma posição, indexação ou lead foi presumido.
