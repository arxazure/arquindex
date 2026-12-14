# Especificações de melhoria — ARQ-151 a ARQ-156 — 14/12/2026 (tarde)

## Controle

Preparação técnica/editorial; não é publicação. Nenhum FTP, deploy, sitemap, submissão ou divulgação foi executado.

Auditoria-base: [run 49351829539](https://github.com/arxazure/arquindex/actions/runs/49351829539), commit `1390bbef3dbc95f366088583eb729794d0147fc8`.

Evidências:
- HTTP: artefato `16791066322`, digest `sha256:fbd6ff068765660c4e136708fa6c1c151ca00acd44a37a459ff90c1ef32de478`;
- mobile/desktop: artefato `16789637213`, digest `sha256:738ae68c48a82da258102261d83c00e2a639415de878db2fba2f3bb1286392db`;
- validação de overflow: [run 49352274249](https://github.com/arxazure/arquindex/actions/runs/49352274249), artefato `16791551587`, digest `sha256:581b992127db2f7f1bd5d3c434ed3e6104e2164e61899cae49e44ffb858d24f1`.

## Melhoria 1 — padrão responsivo compartilhado em ARQ-152 e ARQ-156

URLs:
- `https://negocios.arquindex.com.br/`;
- `https://acervos-medico-baixada-fluminense.arquindex.com.br/`.

### Diagnóstico e validação

As duas páginas medem 512/390 em mobile por uma grade de `.trust-card`; desktop permanece 1440/1440. A correção isolada foi validada em 390 px:

- ARQ-152: 512/390 → 390/390;
- ARQ-156: 512/390 → 390/390.

O CSS testado converte a grade em uma coluna abaixo de 760 px, limita largura, aplica `box-sizing:border-box` e quebra segura de links longos. O teste preservou HTTP 200 e não alterou conteúdo ou canonical.

### Condição para publicar

Localizar a origem/template, obter backup restaurável e hash, aplicar diff mínimo por `DESIGN_TARGET`, testar desktop/mobile e comprovar deploy. ARQ-156 não deve alegar unidade, logística ou cobertura local sem validação comercial.

## Melhoria 2 — ARQ-151: canonical, identidade e intenção de mapa de processos

URL: `https://mapa-de-processos.arquindex.com.br/`

### Diagnóstico

- HTTP 200, DNS e TLS válidos;
- canonical incorreto: `https://www.arquindex.com.br/output/mapa-de-processos.arquindex.com.br/index.html`;
- title duplica “Arquindex”;
- 314 palavras;
- sem logo, WhatsApp, formulário, UTM ou CTA de proposta;
- sitemap contém a URL;
- mobile e desktop sem overflow.

### Remediação segura

1. mapear a origem e concluir backup;
2. verificar se há links/backlinks para o canonical `/output`;
3. definir a URL pública como principal somente após confirmar que não existe outra versão autorizada;
4. corrigir canonical autoconsistente e title sem duplicação;
5. adotar logo, cabeçalho/menu responsivo, cores/tipografia, rodapé e WhatsApp oficiais;
6. substituir conteúdo genérico por método útil: escopo, atores, entradas/saídas, riscos, documentos, controles, indicadores e revisão;
7. incluir 1–3 links contextuais apenas para serviços já verificados;
8. CTA de diagnóstico/orçamento com UTM e evento somente após teste;
9. revalidar HTTP 200, canonical, conteúdo, mobile, sitemap e rollback após deploy.

Não inventar caso, certificação, preço, prazo ou benefício mensurado.

## Melhoria 3 — ARQ-154 e ARQ-155: deduplicar temporalidade antes de reconstruir

URLs:
- `https://tabela-de-temporalidade-arquivar-documentos.arquindex.com.br/`;
- `https://tabela-de-temporalidade-documental.arquindex.com.br/`.

### Diagnóstico

As duas páginas são quase equivalentes: 320 e 317 palavras, canonical para `/output`, title duplicado, sem logo, WhatsApp, formulário, UTM ou proposta. Ambas estão no sitemap e não apresentam overflow.

### Decisão editorial

Não reconstruir as duas páginas como destinos concorrentes. Antes de qualquer publicação:

1. comparar Search Console, backlinks, histórico, links internos e conversões;
2. escolher uma URL principal para “tabela de temporalidade documental”;
3. preparar conteúdo original baseado em método: levantamento de séries, fundamento legal/regulatório aplicável, fase corrente/intermediária, destinação, responsável, aprovação e revisão;
4. não prescrever prazos universais nem substituir análise jurídica/regulatória;
5. para a URL secundária, preparar 301 apenas se a consolidação for aprovada e houver mapa de dependências;
6. atualizar links e sitemap no mesmo deploy, com backup e rollback;
7. comprovar HTTP, redirect/canonical, conteúdo e mobile antes de submissão.

## Página preservada

ARQ-153 permanece sem republicação: HTTP 200, canonical própria, 885 palavras, identidade, WhatsApp, 4 links com UTM, CTA de proposta, sitemap e mobile 390/390. A publicação anterior e o hash `sha256:ebb928c185d1a86b523dbb42f0198ab1aa39eba2a66abe8c48ea461f06f742e6` foram preservados.

## Critérios gerais de aceite

Backup restaurável, diff aprovado, HTTP 200, canonical/redirect corretos, um H1, meta completa, identidade oficial, mobile 390/390, links válidos, CTA testado, sitemap somente após deploy e resposta de submissão guardada quando houver.

ARQ-007 e ARQ-099 permanecem preservadas. Nenhuma peça social foi criada ou repetida. Nenhuma posição, indexação ou lead foi presumido.
