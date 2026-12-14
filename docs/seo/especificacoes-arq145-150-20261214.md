# Especificações de melhoria — ARQ-145 a ARQ-150 — 14/12/2026

## Controle

Preparação técnica/editorial; não é publicação. Nenhum FTP, deploy, sitemap, submissão ou divulgação foi executado.

Auditoria-base: [run 49277285772](https://github.com/arxazure/arquindex/actions/runs/49277285772), commit `7d01cca81b861476fff345f8c185a48def5d15c9`.

## Melhoria 1 — padrão responsivo compartilhado

As seis páginas apresentam overflow móvel. ARQ-145/146/148/149/150 medem 512/390; ARQ-147 mede 414/390. O padrão envolve `.trust-card` e/ou links longos.

### Correção preparada para validação

- grade de uma coluna abaixo de 760 px para contêineres de cartões;
- `min-width:0`, `max-width:100%` e `box-sizing:border-box`;
- quebra segura de URLs/palavras longas;
- preservação de desktop, conteúdo, canonical e WhatsApp.

A aplicação exige localizar a origem/template, backup restaurável, diff e teste individual. Não executar o script de identidade sem `DESIGN_TARGET`.

## Melhoria 2 — ARQ-147: canonical, title e custo de IA documental

URL: `https://ia.arquindex.com.br/custo.html`

### Diagnóstico

- HTTP 200, 3.417 palavras e H1 coerente;
- canonical aponta para `https://www.arquindex.com.br/ia.arquindex.com.br/custo.html`, não para a URL pública;
- title repete “Arquindex” três vezes;
- meta description termina incompleta;
- mobile 414/390 por links longos;
- um link de proposta, sem UTM ou formulário;
- fora do sitemap;
- preços e ofertas atuais não comprovados nesta rodada.

### Remediação segura

1. localizar origem/template e backup com hash;
2. testar o destino canonical atual e mapear links antes de mudar;
3. se a URL pública for a principal autorizada, preparar canonical autoconsistente;
4. reduzir title para “Custo de IA para documentos | Arquindex” ou variante validada;
5. completar a meta sem preço não confirmado;
6. estruturar fatores de custo: fontes/volume, classificação, extração, OCR, validação humana, integração, infraestrutura, segurança, monitoramento e suporte;
7. não publicar valores ou “a partir de” sem escopo mínimo, vigência e aprovação comercial;
8. preservar CTA de proposta e adicionar UTM/evento somente após teste de analytics;
9. após deploy, comprovar HTTP 200, canonical, title, conteúdo, mobile e sitemap.

## Melhoria 3 — ARQ-146 e ARQ-150: consolidar páginas de custo de arquivos

URLs:
- `https://gestao-arquivos-custo.arquindex.com.br/`
- `https://instalacao-acervos-preco.arquindex.com.br/`

### Diagnóstico

Ambas usam title de preço, H1 genérico, corpo extenso, canonical própria e estão fora do sitemap. Nenhuma possui proposta, UTM ou formulário; os preços não foram revalidados.

### Decisão editorial

- comparar intenção e histórico com ARQ-118 e demais páginas de custo;
- manter URLs separadas somente se houver diferença comprovável:
  - ARQ-146: custo recorrente de guarda/gestão, consulta, movimentação e temporalidade;
  - ARQ-150: implantação inicial do acervo, inventário, classificação, acondicionamento, endereçamento e carga;
- se a diferença não se sustentar, escolher uma pilar com base em Search Console, backlinks, leads e links internos;
- eventual 301 exige backup, mapa de dependências, atualização de links/sitemap e rollback;
- não inserir preço sem validação comercial datada.

### Fatores permitidos sem valor

Volume e estado do acervo; tipologias; classificação; acondicionamento; indexação; localização física; frequência de consulta; transporte; segurança; temporalidade; digitalização complementar; SLA; relatórios e integração.

## Itens auditados sem edição editorial nesta rodada

- ARQ-145: conteúdo RH/Mauá coerente no title/H1/meta, mas atendimento/logística local ainda precisam de comprovação.
- ARQ-148: URL MG mantém title/H1/meta de Belo Horizonte; não promover antes de confirmar cobertura e proposta regional.
- ARQ-149: página de descarte precisa de papel próprio frente às demais URLs e comprovação de processo/entregáveis; nenhum caso ou diferencial foi inventado.

## Critérios gerais de aceite

Backup restaurável, diff aprovado, HTTP 200, canonical correto, um H1, meta completa, identidade oficial, mobile 390/390, links válidos, CTA testado, sitemap somente após deploy e resposta de submissão guardada quando houver.

ARQ-007 e ARQ-099 permanecem preservadas. Nenhuma peça social foi criada ou repetida.
