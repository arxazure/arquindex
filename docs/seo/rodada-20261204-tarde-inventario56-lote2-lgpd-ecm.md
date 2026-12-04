# Rodada SEO/GEO/AEO — inventário 56, lote 2 (itens 7–12)

**Data:** 04/12/2026, tarde (America/Sao_Paulo)  
**Escopo auditado:** 6 URLs  
**Melhorias substanciais de produção:** 0, por bloqueio de document root e backup  
**Publicação em produção:** nenhuma

## Resultado executivo

Cinco hosts permanecem NXDOMAIN. O host `adequacaolgpd.arquindex.com.br` apresentou uma mudança relevante: DNS, TLS e HTTP 200 estão ativos, mas o conteúdo público usa a canonical do domínio principal e diverge do HTML dedicado existente no repositório.

| Item | Host | Estado público | Classificação |
|---:|---|---|---|
| 7 | consultorialgpd.arquindex.com.br | NXDOMAIN | Não publicado |
| 8 | adequacaolgpd.arquindex.com.br | HTTP 200, canonical para www.arquindex.com.br | Host existente; publicação própria não comprovada |
| 9 | dpoembh.arquindex.com.br | NXDOMAIN | Não publicado |
| 10 | canaldedenunciaslgpd.arquindex.com.br | NXDOMAIN | Não publicado |
| 11 | ecmembh.arquindex.com.br | NXDOMAIN | Não publicado |
| 12 | escanearprontuariomedicoembh.arquindex.com.br | NXDOMAIN | Não publicado |

## Auditoria do item 8

- DNS: `177.234.150.42`.
- TLS: 1.3, certificado válido até 27/02/2027.
- HTTP: 200 direto.
- Canonical renderizada: `https://www.arquindex.com.br/`.
- Title: institucional genérico, não a intenção “Adequação LGPD”.
- H1: único e institucional.
- Meta description: presente.
- Mobile e desktop: sem overflow, UTF-8 e sem mojibake.
- Identidade: logo e navegação presentes.
- Conversão: WhatsApp presente; nenhum formulário.
- Robots: HTTP 200.
- Sitemap: HTTP 200, mas não menciona a URL auditada.
- Conteúdo: 4.588 palavras e 25 elementos `article`; a originalidade/dedicação à URL não foi comprovada porque o canonical aponta ao domínio principal.

## Fonte comparada

O arquivo `seo-regional/56-sites/adequacaolgpd.arquindex.com.br/index.html` (blob `8e54d8a420095b94002777ce63a072c16dc84374`) contém:

- title `Adequação LGPD em Belo Horizonte | Arquindex`;
- canonical próprio;
- CTA de WhatsApp;
- nenhum formulário.

A divergência comprova que o artefato dedicado não é o conteúdo atualmente entregue pelo host. Não foi realizado upload porque o document root individual e o backup recuperável ainda não estão comprovados.

## Evidências

- [Rede e SEO — run 47389415284](https://github.com/arxazure/arquindex/actions/runs/47389415284), artefato `15869605480`, digest `sha256:b20513a22e9e70e2a5aa666575554294f44fa1b43a8d42c1cf80613f50ba91f6`.
- [Mobile/desktop — run 47389421451](https://github.com/arxazure/arquindex/actions/runs/47389421451), artefato `15868658667`, digest `sha256:eeceb7e4bbcb2ce03e0a63366ad94ba8836f239f1ddec64018f939d8984e572c`.
- [Canonical renderizada — run 47389418799](https://github.com/arxazure/arquindex/actions/runs/47389418799), artefato `15870220678`, digest `sha256:a880add4b25c7dc9231105c16f3d57551d328c7bdd62a516445bb125677d912f`.
- [Issue #10](https://github.com/arxazure/arquindex/issues/10), comentário `7419312842`.

## Publicação, sitemap e divulgação

Nenhum FTP/deploy foi executado. Não houve alteração de sitemap, envio ao Search Console/Bing/IndexNow ou publicação social. O workflow de 56 subdomínios não foi acionado, evitando uma alteração em massa para corrigir um único host. ARQ-007 e ARQ-099 não foram reprocessadas.

## Próxima ação segura

Confirmar no Homehost o document root de `adequacaolgpd.arquindex.com.br`, ler e guardar o arquivo atualmente servido com SHA-256 e comprovar restauração. Só depois preparar uma alteração individual, validar HTTP 200/canonical próprio/conteúdo/CTA/formulário e decidir sobre sitemap e submissão.
