# Especificação de melhoria — ARQ-133 custo de ECM — 13/12/2026

## Controle

Preparação editorial; não é publicação em produção. A página auditada foi `https://ecm.arquindex.com.br/custo.html`.

Evidência-base: [run 49141961111](https://github.com/arxazure/arquindex/actions/runs/49141961111), commit `5d1c576d40ee72a00caeb0cff238b6f952ed1f59`.

## Diagnóstico atual

- HTTP 200 e canonical própria;
- title e H1 coerentes com custo de ECM;
- 3.533 palavras, 49 H2, dois blocos JSON-LD, logo/menu/WhatsApp;
- 58 links internos e um link de proposta;
- sem formulário e sem UTM;
- mobile 390/390 e desktop 1440/1440;
- sitemap HTTP 200, mas sem a URL;
- meta description termina em “e”, indicando corte/incompletude editorial;
- preços e ofertas atuais não foram comprovados por fonte comercial nesta rodada.

## Melhoria substancial proposta

### Meta description

Proposta sem preço:

> Entenda os fatores que influenciam o custo de um projeto ECM: diagnóstico, migração, infraestrutura, integrações, segurança, treinamento e suporte.

A versão final deve respeitar o limite editorial adotado pelo site e ser verificada no HTML após o deploy.

### Estrutura da seção de custos

1. diagnóstico e inventário de repositórios;
2. desenho de arquitetura e ambientes;
3. migração, saneamento e metadados;
4. licenças ou componentes aplicáveis;
5. infraestrutura cloud/on-premise, armazenamento, backup e recuperação;
6. integrações, automações e OCR;
7. perfis, permissões, auditoria e requisitos LGPD;
8. treinamento, documentação e homologação;
9. suporte, sustentação e evolução;
10. variáveis que exigem proposta: volume, usuários, integrações, SLA e retenção.

Nenhum valor deve ser incluído até validação comercial datada, responsável e registrada. “A partir de” não pode ser usado sem escopo mínimo e vigência.

### Comparativo AEO

| Pergunta | Resposta exigida |
|---|---|
| ECM tem mensalidade? | Explicar que depende de arquitetura, componentes, infraestrutura e suporte; não afirmar plano sem validação |
| Implantação e migração são o mesmo custo? | Separar diagnóstico/configuração de saneamento, transformação e carga |
| O que altera o armazenamento? | Volume inicial, crescimento, versões, retenção, redundância e backup |
| Há custo de integração? | Depende dos sistemas, APIs, autenticação, transformação e testes |
| Como solicitar orçamento? | Informar dados mínimos: usuários, volume, fontes, integrações, prazo, segurança e recuperação |

### Links contextuais verificados na fila

- [Alfresco InCloud GED ECM](https://www.arquindex.com.br/alfresco-incloud-gestao-arquivos.html)
- [GED para empresas](https://ged.arquindex.com.br/empresas.html)
- [Implantação e sustentação Alfresco](https://alfresco.arquindex.com.br/)

Usar no máximo três links e confirmar HTTP/canonical no mesmo deploy.

### Conversão

- preservar o link de proposta já detectado;
- adicionar UTM própria apenas se a camada analítica existente aceitar os parâmetros;
- registrar evento de lead somente após teste de clique e confirmação no analytics;
- não criar formulário sem integração autorizada, política de privacidade e teste de entrega.

## Critérios de aceite

- revisão comercial dos valores/ofertas, se houver;
- backup restaurável e diff;
- meta completa e um único H1;
- HTTP 200, canonical própria e conteúdo esperado após deploy;
- mobile 390/390 e desktop 1440/1440;
- links internos 200 e autoconsistentes;
- sitemap atualizado somente depois do deploy;
- submissão somente quando suportada, com resposta guardada.

## Estado

**Não publicado.** Nenhum preço, oferta, sitemap, submissão ou divulgação foi alterado.
