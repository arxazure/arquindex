# Especificações de melhoria — ARQ-127 a ARQ-129 — 13/12/2026

## Escopo e controle

Documento de preparação editorial/técnica. Não é publicação em produção. Nenhum arquivo remoto foi alterado por FTP, nenhum deploy foi executado e nenhuma URL foi adicionada ao sitemap ou submetida a mecanismo de busca.

Auditoria-base: [GitHub Actions 49104928799](https://github.com/arxazure/arquindex/actions/runs/49104928799), commit `4e35cec10b903a3589b7b3e4aa5ade1afa81647c`.

## Melhoria 1 — ARQ-127 e ARQ-132: consolidação antes de nova edição

URLs:
- `https://solucoes-digitalizacao-documentos-empresariais.arquindex.com.br/`
- `https://digitalizar-arquivos-solucao.arquindex.com.br/`

### Diagnóstico

As duas páginas disputam a intenção genérica “digitalização de documentos”, apresentam corpo extenso e semelhante, canonical própria e não constam no sitemap. Criar mais conteúdo genérico aumentaria a sobreposição.

### Especificação segura

1. Definir uma única URL pilar somente após cruzar Search Console, backlinks, leads e links internos.
2. Conservar a URL com melhor histórico e ajustar title/H1/meta para uma intenção única e comprovável.
3. Para a outra URL, preparar redirecionamento 301 apenas depois de:
   - backup restaurável do HTML/configuração;
   - inventário de backlinks e links internos;
   - teste de destino HTTP 200, canonical própria e preservação de conteúdo útil;
   - atualização simultânea de links internos e sitemap;
   - plano documentado de rollback.
4. Não usar canonical cruzada como substituto de decisão editorial permanente.
5. Não publicar peça social para nenhuma das URLs enquanto a consolidação não estiver concluída.

### Critério de aceite

Uma página pilar única, sem duplicação de intenção, com canonical autoconsistente, links internos atualizados e evidência de 301 somente se o redirecionamento for autorizado e implantado.

## Melhoria 2 — ARQ-128: protocolo CEDOC diferenciador

URL: `https://cedoc.arquindex.com.br/`

### Diagnóstico

A página responde HTTP 200, possui identidade/WhatsApp e canonical própria, mas o H1 e o corpo permanecem amplos. Não há formulário, parâmetros UTM nem presença no sitemap.

### Estrutura editorial proposta

- **H1:** “CEDOC: organização, localização e controle de documentos físicos”
- Explicar o fluxo sem prometer recursos ainda não comprovados:
  1. inventário inicial e plano de classificação;
  2. identificação de caixa/pasta/documento e localização física;
  3. regras de autorização por perfil;
  4. solicitação, retirada, entrega, consulta e devolução;
  5. registro de movimentação e cadeia de custódia;
  6. temporalidade e destinação conforme política aprovada;
  7. indicadores acordados em contrato, sem inventar SLA.
- FAQ AEO: “O que é um CEDOC?”, “Como localizar documentos?”, “Quem pode solicitar uma retirada?”, “Como funciona a devolução?”, “Quando digitalizar em vez de consultar o físico?”
- CTA contextual para páginas já existentes, sujeito a conferência final:
  - [Arquivamento de documentos](https://arquivamento.arquindex.com.br/o-que-e.html)
  - [Fatores de custo do arquivamento](https://arquivamento.arquindex.com.br/custo.html)
  - [Gestão de arquivos físicos](https://gestao-de-arquivos-fisicos.arquindex.com.br/)
- CTA principal: orçamento por WhatsApp com UTM própria da página; evento de lead somente após validar a camada analítica existente.

### Critério de aceite

Conteúdo próprio de CEDOC, sem alegação comercial não comprovada, um único H1, canonical autoconsistente, teste mobile/desktop, CTA rastreável e formulário apenas se houver integração autorizada e testada.

## Melhoria 3 — ARQ-129: profundidade técnica sobre o Decreto nº 10.278/2020

URL: `https://consultoria-decreto10278-solucao.arquindex.com.br/`

### Diagnóstico

Title e H1 estão alinhados ao tema, mas o corpo auditado permanece genérico. A página não deve afirmar que toda digitalização gera validade automática.

### Conteúdo técnico proposto

**Autoria:** Equipe técnica Arquindex.

- Delimitar o âmbito do Decreto: documentos físicos digitalizados nas hipóteses previstas; não generalizar para documentos nato-digitais nem para as exclusões do art. 2º.
- Explicar que os procedimentos devem assegurar integridade/confiabilidade, rastreabilidade/auditabilidade, qualidade/legibilidade, confidencialidade quando aplicável e interoperabilidade.
- Distinguir:
  - uso perante pessoa jurídica de direito público: assinatura digital ICP-Brasil, padrões técnicos mínimos e metadados mínimos;
  - relações entre particulares: meio de comprovação de autoria, integridade e, quando necessário, confidencialidade, aceito pelas partes ou pelo destinatário.
- Incluir tabela de controle do projeto: tipo documental, resolução/cor/formato aplicável, metadados, responsável, amostragem de qualidade, assinatura, hash/registro de integridade, exceção e destinação.
- Não prometer descarte automático do original. Classificação, temporalidade, valor permanente e demais obrigações precisam ser avaliados no contexto do acervo e da entidade.
- CTA para diagnóstico técnico, sem preço/oferta não confirmados, com 1–3 links internos verificados na publicação.
- FAQ AEO: “O Decreto se aplica a qualquer documento?”, “Quando a ICP-Brasil é exigida?”, “Quais controles provam integridade?”, “Digitalizar permite descartar o original?”

### Fontes primárias

1. [Decreto nº 10.278, de 18 de março de 2020 — Planalto](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/decreto/d10278.htm)
2. [Resolução CONARQ nº 48, de 10 de novembro de 2021](https://www.gov.br/conarq/pt-br/legislacao-arquivistica/resolucoes-do-conarq/resolucao-no-48-de-10-de-novembro-de-2021)
3. [Diretrizes para a Digitalização de Documentos de Arquivo nos termos do Decreto nº 10.278/2020 — CONARQ](https://www.gov.br/conarq/pt-br/centrais-de-conteudo/publicacoes/Diretrizes_digitalizacao__2021.pdf)

### Critério de aceite

Revisão editorial/jurídica, fontes visíveis, ausência de promessa de validade ou descarte automáticos, canonical autoconsistente, HTTP 200, mobile/desktop sem overflow e conteúdo conferido após deploy autorizado.

## Itens auditados sem melhoria nesta rodada

ARQ-130, ARQ-131 e ARQ-132 receberam diagnóstico e rastreabilidade, mas não edição adicional. ARQ-130 depende de comprovação comercial/logística em Curitiba; ARQ-131 depende de validação de preços/ofertas e consolidação do grupo de custo; ARQ-132 integra a especificação de consolidação acima e não deve receber conteúdo duplicado.

ARQ-007 e ARQ-099 foram preservadas. Nenhuma divulgação individual foi repetida.
