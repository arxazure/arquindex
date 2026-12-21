# Rodada SEO/GEO/AEO — fechamento do inventário de 56 subdomínios

**Data:** 13/11/2026 (tarde, America/Sao_Paulo)  
**Fonte do escopo:** `seo-regional/56-sites/manifest.json`  
**Cobertura:** 56/56 nomes auditados em dez lotes  
**Modo:** auditoria pública somente leitura; nenhuma alteração de produção

## Resultado consolidado

O inventário histórico foi integralmente percorrido, sem confundir presença no repositório com publicação pública:

- **55/56 hosts:** NXDOMAIN, sem resolução DNS.
- **1/56 host — `adequacaolgpd.arquindex.com.br`:** DNS resolvido para `177.234.150.42` e TLS 1.3 válido na auditoria do lote 02, porém a conexão HTTP foi encerrada sem status utilizável.
- **0/56 hosts:** publicação completa comprovada por HTTP 200, canonical e conteúdo.
- **0 melhorias publicadas:** não havia alvo com origem/document root e backup verificáveis.
- **0 submissões:** nenhum sitemap, Search Console, Bing ou IndexNow foi acionado para estes hosts.
- **0 divulgações:** nenhuma peça social foi criada para URL indisponível.

Os valores de palavras no manifesto descrevem artefatos do repositório e não comprovam conteúdo online.

## Lote final — itens 55–56

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 55 | https://escaneardossiefuncionario-novalima.arquindex.com.br/ | NXDOMAIN | Não | Bloqueada por DNS |
| 56 | https://digitalizacaodepartamentopessoal-novalima.arquindex.com.br/ | NXDOMAIN | Não | Bloqueada por DNS |

## Evidência do lote final

- Workflow: `.github/workflows/inventario-56-lote10-final-20261113.yml`
- Commit do workflow: `18fafee2eb2a512923ce6792a82d2da64c490c09`
- Execução: https://github.com/arxazure/arquindex/actions/runs/43475148958
- Resultado: `success`
- Artefato: `inventario-56-lote10-final` — ID `14063105983`
- Digest: `sha256:ad7dd372eaff707e69515d355d0c98fdc4efc2065c247c121d5d3c3d42223cc3`
- Job: `audit` — ID `132056940536`

## Cadeia de evidências dos dez lotes

| Lote | Itens | Resultado resumido | Execução |
|---:|---:|---|---|
| 01 | 1–6 | 6 NXDOMAIN | [42476557258](https://github.com/arxazure/arquindex/actions/runs/42476557258) |
| 02 | 7–12 | 5 NXDOMAIN; 1 DNS/TLS sem HTTP | [42923293308](https://github.com/arxazure/arquindex/actions/runs/42923293308) |
| 03 | 13–18 | 6 NXDOMAIN | [43013846059](https://github.com/arxazure/arquindex/actions/runs/43013846059) |
| 04 | 19–24 | 6 NXDOMAIN | [43070864091](https://github.com/arxazure/arquindex/actions/runs/43070864091) |
| 05 | 25–30 | 6 NXDOMAIN | [43121630294](https://github.com/arxazure/arquindex/actions/runs/43121630294) |
| 06 | 31–36 | 6 NXDOMAIN | [43211528304](https://github.com/arxazure/arquindex/actions/runs/43211528304) |
| 07 | 37–42 | 6 NXDOMAIN | [43272648388](https://github.com/arxazure/arquindex/actions/runs/43272648388) |
| 08 | 43–48 | 6 NXDOMAIN | [43331143650](https://github.com/arxazure/arquindex/actions/runs/43331143650) |
| 09 | 49–54 | 6 NXDOMAIN | [43419077706](https://github.com/arxazure/arquindex/actions/runs/43419077706) |
| 10 | 55–56 | 2 NXDOMAIN | [43475148958](https://github.com/arxazure/arquindex/actions/runs/43475148958) |

## Gate de publicação e próxima ação segura

A reconstrução em massa não deve começar apenas porque o manifesto contém HTML com mais de 3.000 palavras. Antes de habilitar qualquer página regional, é necessário:

1. Confirmar a estratégia: hosts individuais realmente necessários versus páginas-pilar regionais, evitando conteúdo repetido por cidade.
2. Comprovar atendimento local e diferenciais reais para cada intenção.
3. Definir DNS e origem autorizada, além do document root correto.
4. Executar backup individual recuperável da origem antes da primeira alteração.
5. Publicar uma URL piloto e validar HTTP 200, canonical próprio, title, H1, meta description, viewport, robots, sitemap, identidade Arquindex, links internos, CTA e formulário.
6. Somente depois expandir de forma controlada, com logs, hashes e peças sociais exclusivas.

## Preservações e deduplicação

- ARQ-007 não foi reprocessada.
- ARQ-099 permaneceu preservada e não foi republicada.
- Nenhuma postagem existente foi duplicada.
- Nenhuma indexação, posição ou lead foi inferido.
- A fila de 238 fichas permanece separada deste inventário; conclusão do inventário não significa conclusão permanente da operação SEO.

## Revalidação parcial — lote 1, itens 1–6 (04/12/2026, manhã BRT)

**Cobertura desta atualização:** 6/56 hosts. Esta seção atualiza somente os itens abaixo; não altera nem reapresenta como atual o estado dos outros 50 hosts.

| Item | URL | DNS | SSL/HTTP | Canonical/mobile/conteúdo | Publicação comprovada |
|---:|---|---|---|---|---|
| 1 | https://digitalizacaodedocumentosembh.arquindex.com.br/ | NXDOMAIN | Não aplicável | Não verificável | Não |
| 2 | https://guardadocumentalembh.arquindex.com.br/ | NXDOMAIN | Não aplicável | Não verificável | Não |
| 3 | https://gestaodocumentalembh.arquindex.com.br/ | NXDOMAIN | Não aplicável | Não verificável | Não |
| 4 | https://incineracaodedocumentosembh.arquindex.com.br/ | NXDOMAIN | Não aplicável | Não verificável | Não |
| 5 | https://escaneardocumentosembh.arquindex.com.br/ | NXDOMAIN | Não aplicável | Não verificável | Não |
| 6 | https://alfrescoembh.arquindex.com.br/ | NXDOMAIN | Não aplicável | Não verificável | Não |

O workflow de rede registrou, para os seis nomes, `Name or service not known` em DNS/TLS e `NameResolutionError` em HTTP. Os validadores Playwright foram ajustados para registrar `ERR_NAME_NOT_RESOLVED` por URL sem abortar o lote, produzindo artefatos completos com estado `reachable: false`. Logo, ausência de title, H1, meta description, canonical, viewport, identidade, links internos, CTA, formulário, robots e sitemap não é tratada como defeito de uma página publicada: não existe origem pública alcançável para avaliá-los.

### Evidências atuais

- Auditoria DNS/TLS/HTTP: workflow `.github/workflows/auditoria-inventario56-20261204-manha.yml`; commit `5baad8684f1df5385ab6c28c46c46be66733e6af`; execução [47328264608](https://github.com/arxazure/arquindex/actions/runs/47328264608); job `145024964298`; artefato `15838730557`; digest `sha256:6876e8abd3230987bc0788fbd8a8bbe4d201f9d4d3d652a9c867a9aae41c76b0`.
- Mobile/desktop: workflow `.github/workflows/validar-mobile-inventario56-20261204-manha.yml`; commit `171e67ae14be9666219a4bbb8ae4fcfbb2968a71`; execução [47328622285](https://github.com/arxazure/arquindex/actions/runs/47328622285); job `145026187748`; artefato `15838321339`; digest `sha256:2f23ac1e1209b997b0cb069954b7b7ffeff44a56c69930d548d3595e1e7ccb6f`.
- Canonical/renderização: workflow `.github/workflows/validar-canonical-inventario56-20261204-manha.yml`; commit `7690c64dab026821a854d18fc1090bc1ac9086cc`; execução [47328625967](https://github.com/arxazure/arquindex/actions/runs/47328625967); job `145026200207`; artefato `15838046552`; digest `sha256:8ad1755a8869e558be8d18eb3ebd8cd6bad9854d54a88107fa3f720380e91745`.
- Acompanhamento: [issue #10](https://github.com/arxazure/arquindex/issues/10), comentário `7410627550`.

### Decisão da rodada

- **0 publicações e 0 alterações de produção:** sem DNS não existe alvo público seguro para melhoria.
- **0 backups de produção:** nenhuma escrita Homehost/FTP foi iniciada.
- **0 atualizações de sitemap e 0 submissões:** URLs NXDOMAIN não foram enviadas ao Search Console, Bing ou IndexNow.
- **0 peças sociais:** não foi promovida URL indisponível.
- ARQ-007 e ARQ-099 permaneceram preservadas, sem nova publicação ou divulgação.

## Revalidação parcial — lote 2, itens 7–12 (04/12/2026, tarde BRT)

**Cobertura desta atualização:** 6/56 hosts. O resultado abaixo não atualiza os outros 50 nomes.

| Item | URL | DNS/TLS/HTTP | SEO e conversão observáveis | Publicação própria comprovada |
|---:|---|---|---|---|
| 7 | https://consultorialgpd.arquindex.com.br/ | NXDOMAIN | Não verificável | Não |
| 8 | https://adequacaolgpd.arquindex.com.br/ | DNS `177.234.150.42`; TLS 1.3 válido até 27/02/2027; HTTP 200 | Mobile/desktop sem overflow; title e H1 institucionais; canonical para `https://www.arquindex.com.br/`; robots 200; sitemap 200 sem mencionar a URL; WhatsApp presente; 0 formulários | **Não como página própria** |
| 9 | https://dpoembh.arquindex.com.br/ | NXDOMAIN | Não verificável | Não |
| 10 | https://canaldedenunciaslgpd.arquindex.com.br/ | NXDOMAIN | Não verificável | Não |
| 11 | https://ecmembh.arquindex.com.br/ | NXDOMAIN | Não verificável | Não |
| 12 | https://escanearprontuariomedicoembh.arquindex.com.br/ | NXDOMAIN | Não verificável | Não |

### Divergência fonte × produção no item 8

- Produção renderizada: título `Arquindex | Digitalização de Documentos, Gestão Documental, LGPD e Databooks em Belo Horizonte | Arquindex`; canonical `https://www.arquindex.com.br/`; H1 institucional; 4.588 palavras; 25 artigos; WhatsApp e identidade presentes; nenhum formulário.
- Fonte no repositório: `seo-regional/56-sites/adequacaolgpd.arquindex.com.br/index.html`, blob `8e54d8a420095b94002777ce63a072c16dc84374`; título `Adequação LGPD em Belo Horizonte | Arquindex`; canonical próprio; WhatsApp presente; nenhum formulário.
- Interpretação limitada: o host existe e responde, mas o conteúdo público não corresponde ao artefato dedicado e consolida sinais de indexação no domínio principal. Não se afirma publicação própria, indexação, posição ou lead.

### Evidências atuais

- Rede/SEO: workflow `.github/workflows/auditoria-inventario56-20261204-tarde.yml`; commit `b6b9c2fb33442a76e5f1c347ba7d2cebc2041124`; execução [47389415284](https://github.com/arxazure/arquindex/actions/runs/47389415284); job `145238439693`; artefato `15869605480`; digest `sha256:b20513a22e9e70e2a5aa666575554294f44fa1b43a8d42c1cf80613f50ba91f6`.
- Mobile/desktop: workflow `.github/workflows/validar-mobile-inventario56-20261204-tarde.yml`; commit `fb68131b5f955c8db59539a5011da6c89eabdf62`; execução [47389421451](https://github.com/arxazure/arquindex/actions/runs/47389421451); job `145238458500`; artefato `15868658667`; digest `sha256:eeceb7e4bbcb2ce03e0a63366ad94ba8836f239f1ddec64018f939d8984e572c`.
- Canonical renderizado: workflow `.github/workflows/validar-canonical-inventario56-20261204-tarde.yml`; commit `135fcecb366f5c61c0970fdc184d32c8736bb2a7`; execução [47389418799](https://github.com/arxazure/arquindex/actions/runs/47389418799); job `145238449534`; artefato `15870220678`; digest `sha256:a880add4b25c7dc9231105c16f3d57551d328c7bdd62a516445bb125677d912f`.
- Acompanhamento: [issue #10](https://github.com/arxazure/arquindex/issues/10), comentário `7419312842`.

### Decisão da rodada

- **0 melhorias de produção e 0 uploads:** falta confirmar o document root e um backup individual recuperável antes de substituir o conteúdo.
- **0 alterações de sitemap e 0 submissões:** o item 8 não foi enviado porque o canonical não é próprio e o sitemap não o lista.
- **0 peças sociais:** nenhuma URL deste lote foi considerada elegível para divulgação.
- O workflow `publicar-56-subdominios.yml` não foi acionado; seu escopo de 56 raízes é incompatível com uma correção individual não validada.
- ARQ-007 e ARQ-099 permaneceram preservadas.

## Revalidação parcial — lote 3, itens 13–18 (04/12/2026, noite BRT)

**Cobertura desta atualização:** 6/56 hosts. Esta seção não atualiza os outros 50 nomes.

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 13 | https://escaneardossiefuncionario.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 14 | https://digitalizacaodepartamentopessoal.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 15 | https://digitalizacaodedocumentosembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 16 | https://guardadocumentalembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 17 | https://gestaodocumentalembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 18 | https://incineracaodedocumentosembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

As três verificações independentes registraram `NameResolutionError`/`ERR_NAME_NOT_RESOLVED` para todos os nomes. Sem DNS, SSL, HTTP, canonical, title, H1, meta description, mobile, robots, sitemap, links internos, conteúdo, CTA e formulários não são avaliáveis como atributos de páginas publicadas.

### Evidências atuais

- Rede/SEO: workflow `.github/workflows/auditoria-inventario56-20261204-noite.yml`; commit `7854a2d59b5a39fec106d4b5c6a6f65ffd4b5a59`; execução [47448647750](https://github.com/arxazure/arquindex/actions/runs/47448647750); job `145444472017`; artefato `15900867265`; digest `sha256:28e405523aa8ad7cae9808223240e062967c9d9fe24135c8e7a13cf27717b42b`.
- Mobile/desktop: workflow `.github/workflows/validar-mobile-inventario56-20261204-noite.yml`; commit `91fda11d95d1484476fcf7cddda0aaa6ad044b49`; execução [47448653294](https://github.com/arxazure/arquindex/actions/runs/47448653294); job `145444489212`; artefato `15900397906`; digest `sha256:de3c6ebcec418a4e8343806e1ed4f1a2c5e168fc3a1abc357454e616548a1d94`.
- Canonical renderizada: workflow `.github/workflows/validar-canonical-inventario56-20261204-noite.yml`; commit `e387bf26888b694bf47e68d93f1d5b4b1677c43c`; execução [47448650648](https://github.com/arxazure/arquindex/actions/runs/47448650648); job `145444480224`; artefato `15900357815`; digest `sha256:2085b1e330404c9d595edf77adaf9d84c69275bdba861dc723e61d0d640c5ce9`.
- Acompanhamento: [issue #10](https://github.com/arxazure/arquindex/issues/10), comentário `7427372278`.

### Decisão da rodada

- **0 melhorias de produção e 0 uploads:** não há host resolvido nem document root público verificável.
- **0 alterações de sitemap e 0 submissões:** URLs NXDOMAIN não foram enviadas.
- **0 peças sociais:** nenhuma URL indisponível foi promovida.
- ARQ-007 e ARQ-099 permaneceram preservadas.

## Revalidação parcial — lote 4, itens 19–20 e 29–32 (05/12/2026, manhã BRT)

**Correção de mapeamento registrada em 05/12/2026 à tarde:** o relatório inicial chamou o lote de “itens 19–24”, mas as URLs efetivamente testadas correspondem aos itens 19, 20 e 29–32 do manifesto. Os resultados técnicos continuam válidos para as URLs testadas; a numeração foi corrigida sem apagar as evidências.

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 19 | https://escaneardocumentosembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 20 | https://alfrescoembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 29 | https://digitalizacaodedocumentosemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 30 | https://guardadocumentalemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 31 | https://gestaodocumentalemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 32 | https://incineracaodedocumentosemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

As verificações de rede, Playwright mobile/desktop e canonical renderizada concordaram em `NameResolutionError`/`ERR_NAME_NOT_RESOLVED`.

### Evidências

- Rede/SEO: execução [47515708959](https://github.com/arxazure/arquindex/actions/runs/47515708959); commit `27ea2b40d53773f30d9d14ce69fbed84bad82764`; job `145660666815`; artefato `15931030803`; digest `sha256:5c4318b5437109dc657316c87b043ffc531cd83445389ef65d25db90f75ebdff`.
- Mobile/desktop: execução [47515712177](https://github.com/arxazure/arquindex/actions/runs/47515712177); commit `df619d56d82e6f2449c909638b515f4dfa622c29`; job `145660676170`; artefato `15930333608`; digest `sha256:80ac357718c79b1937bebd4b0450afa801bbda1d5cfa4b4bccb72764f392a69b`.
- Canonical renderizada: execução [47515710766](https://github.com/arxazure/arquindex/actions/runs/47515710766); commit `9050d0b131ed317c07407f115fb190fee1494d5d`; job `145660671613`; artefato `15930751696`; digest `sha256:5f60f2dead517dc5d86862243ec4623e8f494d8490c2291e24467cfee6108787`.
- Correção acompanhada no comentário `7442366035` da [issue #10](https://github.com/arxazure/arquindex/issues/10).

### Decisão

0 uploads, 0 submissões e 0 peças sociais. ARQ-007 e ARQ-099 permaneceram preservadas.


## Revalidação corretiva — itens 21–26 (05/12/2026, tarde BRT)

**Cobertura desta atualização:** 6/56 hosts, selecionados para fechar a lacuna de numeração identificada na rodada da manhã.

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 21 | https://consultorialgpd-betim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 22 | https://adequacaolgpd-betim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 23 | https://dpoembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 24 | https://canaldedenunciaslgpd-betim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 25 | https://ecmembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 26 | https://escanearprontuariomedicoembetim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

### Evidências

- Rede/SEO: execução [47548921509](https://github.com/arxazure/arquindex/actions/runs/47548921509); commit `d55f9db7bfd11ff3a7eb233cfb901207c45fb238`; job `145763848239`; artefato `15944821492`; digest `sha256:29cb5cffc7f07c8c9a0a32a6c83e5dc00ae56f9d964b90bba6d926bee03afd41`.
- Mobile/desktop: execução [47548923398](https://github.com/arxazure/arquindex/actions/runs/47548923398); commit `9c5f221e74df0af1e6ca18e91d3ced42dd4d3e86`; job `145763854303`; artefato `15944499621`; digest `sha256:b5253ff431711b8f50ef55748f6b4f57bd976e0790e5008f0bb62dec7cd49e54`.
- Canonical renderizada: execução [47548925304](https://github.com/arxazure/arquindex/actions/runs/47548925304); commit `1083f03904a62cc6ac79d054964d8f624c60f151`; job `145763860507`; artefato `15944816708`; digest `sha256:bf30edbd3c88e8148b8e25661ee593958a13e7d556dd8ce8916524d4b22072c7`.
- Acompanhamento: [issue #10](https://github.com/arxazure/arquindex/issues/10), comentário `7442366035`.

### Decisão

Sem DNS, não há SSL, HTTP, canonical, title, H1, meta description, mobile, robots, sitemap, links internos, conteúdo, CTA ou formulário publicamente verificáveis. Foram realizados 0 uploads, 0 submissões e 0 peças sociais. ARQ-007 e ARQ-099 permaneceram preservadas.

## Revalidação parcial — itens 27–28 e 33–36 (05/12/2026, noite BRT)

**Cobertura desta atualização:** 6/56 hosts. Seleção feita para completar a faixa contínua 1–36 após a correção de cursor.

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 27 | https://escaneardossiefuncionario-betim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 28 | https://digitalizacaodepartamentopessoal-betim.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 33 | https://escaneardocumentosemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 34 | https://alfrescoemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 35 | https://consultorialgpd-contagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 36 | https://adequacaolgpd-contagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

### Evidências

- Rede/SEO: workflow `.github/workflows/auditoria-inventario56-20261205-noite.yml`; commit `d638d008e7c99f76ba1aa4bf356fa7a4821743f9`; execução [47584126334](https://github.com/arxazure/arquindex/actions/runs/47584126334); job `145875085723`; artefato `15959137801`; digest `sha256:5e3bdeeefeb1ab983b778ce6660cd5cf9f19941d9e3c3e1f5299deeeb853c851`.
- Mobile/desktop: workflow `.github/workflows/validar-mobile-inventario56-20261205-noite.yml`; commit `a8aa6f72a3309728e2a988791cc249a48ebb4ca9`; execução [47584128136](https://github.com/arxazure/arquindex/actions/runs/47584128136); job `145875091508`; artefato `15958879101`; digest `sha256:05bdfd73766bba31bef10c806f6340f726fdb62e3fd4c67ad4b6e2c258801333`.
- Canonical renderizada: workflow `.github/workflows/validar-canonical-inventario56-20261205-noite.yml`; commit `22530149be00935514a27afb897162f9af620858`; execução [47584124343](https://github.com/arxazure/arquindex/actions/runs/47584124343); job `145875080093`; artefato `15959975922`; digest `sha256:ee4644613c88ee7f21c2d2f5cd622b245a07d3e11e428355b0b04a5ec14173ca`.
- Acompanhamento: [issue #10](https://github.com/arxazure/arquindex/issues/10), comentário `7447832273`.

### Fechamento contínuo atualizado

Após reconciliar o cursor do manifesto, os itens 1–36 possuem evidência atual de 04–05/12/2026:

- **35/36:** NXDOMAIN.
- **1/36 — `adequacaolgpd.arquindex.com.br`:** DNS, TLS e HTTP 200, mas canonical para `https://www.arquindex.com.br/`, ausência no sitemap auditado e divergência com o HTML dedicado do repositório.
- **0/36:** publicação própria completa comprovada nesta revalidação.

### Decisão

0 uploads, 0 submissões e 0 peças sociais. Sem DNS ou canonical próprio/document root comprovado, não houve URL elegível. ARQ-007 e ARQ-099 permaneceram preservadas.

## Revalidação parcial — itens 37–42 (06/12/2026, manhã BRT)

**Cobertura desta atualização:** 6/56 hosts; continuidade da faixa revalidada, sem afirmar atualização dos outros 50.

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 37 | https://dpoemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 38 | https://canaldedenunciaslgpd-contagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 39 | https://ecmemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 40 | https://escanearprontuariomedicoemcontagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 41 | https://escaneardossiefuncionario-contagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 42 | https://digitalizacaodepartamentopessoal-contagem.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

### Evidências

- Rede/SEO: execução [47645381549](https://github.com/arxazure/arquindex/actions/runs/47645381549); commit `590683c6e1475b5161038e9601b0d155bb5edd31`; job `146069003675`; artefato `15985823104`; digest `sha256:62a88b5e532a2c45ad97d23cdfd851fa7a35f9992674657ed28caec8dc9e5038`.
- Mobile/desktop: execução [47645379471](https://github.com/arxazure/arquindex/actions/runs/47645379471); commit `0737d132d5395af4dad3c45418194da93cefdd23`; job `146068996509`; artefato `15986140570`; digest `sha256:29629137cea6aab775cf7af036a74faf72ba150f2eda4b289689b67e8af6301e`.
- Canonical renderizado: execução [47645382870](https://github.com/arxazure/arquindex/actions/runs/47645382870); commit `bd3381143e5ebdb4f5c7b02c49ce390537806bca`; job `146069007241`; artefato `15985624015`; digest `sha256:6278d68eff0a61c1b33f6bdca0034803ddd886a114b71ba02bd82c105deb315d`.

### Fechamento contínuo atualizado

Itens 1–42 revalidados em 04–06/12/2026: 41 NXDOMAIN e 1 host HTTP 200 sem canonical próprio/publicação dedicada comprovada. Portanto, 0/42 possuem publicação própria completa comprovada.

### Decisão

0 uploads, 0 submissões e 0 peças sociais. A fila de divulgação registra canal “Não elegível”, data 06/12/2026, hash e ID ausentes por inexistência de publicação. ARQ-007 e ARQ-099 permaneceram preservadas.

## Revalidação parcial — itens 43–48 (06/12/2026, tarde BRT)

**Cobertura desta atualização:** 6/56 hosts; continuidade da faixa revalidada, sem afirmar atualização dos outros 50.

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 43 | https://digitalizacaodedocumentosemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 44 | https://guardadocumentalemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 45 | https://gestaodocumentalemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 46 | https://incineracaodedocumentosemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 47 | https://escaneardocumentosemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 48 | https://alfrescoemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

### Evidências

- Rede/SEO: execução [47680127327](https://github.com/arxazure/arquindex/actions/runs/47680127327); commit `73d7f65352f2b7f383714038a725d42c06f8f1f4`; job `146178995482`; artefato `16000900284`; digest `sha256:0fea04b36248136430c45e42d68d3f158fefc72c7b8ea877b85d0b9cc8a1cf85`.
- Mobile/desktop: execução [47680132146](https://github.com/arxazure/arquindex/actions/runs/47680132146); commit `c2e3613507cbb4cb59e50edf41eedaeb51a6f010`; job `146179012556`; artefato `16000483103`; digest `sha256:085866c5a8914946c7dc5bfa1861a213e710f658e949465e7207fe82d6a25ac2`.
- Canonical renderizado: execução [47680129458](https://github.com/arxazure/arquindex/actions/runs/47680129458); commit `2feb34aaa75ea597eb0196e9a3314f606b544d3f`; job `146179001758`; artefato `16000761667`; digest `sha256:66a1bb22f44afd440bdc0843f6419e9198a369101c801047220250bbeab1f2ad`.

### Fechamento contínuo atualizado

Itens 1–48 revalidados em 04–06/12/2026: 47 NXDOMAIN e 1 host HTTP 200 sem canonical próprio/publicação dedicada comprovada. Portanto, 0/48 possuem publicação própria completa comprovada.

### Decisão

0 uploads, 0 submissões e 0 peças sociais. A fila de divulgação registra canal “Não elegível”, data 06/12/2026, hash e ID ausentes por inexistência de publicação. ARQ-007 e ARQ-099 permaneceram preservadas.

## Revalidação parcial — itens 49–54 (06/12/2026, noite BRT)

**Cobertura desta atualização:** 6/56 hosts; continuidade da faixa revalidada, sem afirmar atualização dos outros 50.

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 49 | https://consultorialgpd-novalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 50 | https://adequacaolgpd-novalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 51 | https://dpoemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 52 | https://canaldedenunciaslgpd-novalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 53 | https://ecmemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 54 | https://escanearprontuariomedicoemnovalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

### Evidências

- Rede/SEO: execução [47717961850](https://github.com/arxazure/arquindex/actions/runs/47717961850); commit `142d677af13658d77354eed0e15b57c542aa82f4`; job `146298626923`; artefato `16015944287`; digest `sha256:c7334557e554fdea4407a4f3145dd5a55e510b4445009133e9cc0895c520b92c`.
- Mobile/desktop: execução [47717965170](https://github.com/arxazure/arquindex/actions/runs/47717965170); commit `42b5946dbf90a2438c54808beb34b711d7935078`; job `146298637369`; artefato `16014989931`; digest `sha256:440d3f130a0911bfda4b8b3ede25b3804e782d6d636beceb9295b33d01b2680c`.
- Canonical renderizado: execução [47717963064](https://github.com/arxazure/arquindex/actions/runs/47717963064); commit `8209180ef3bed3e5a16484d164422d1302da6075`; job `146298630576`; artefato `16016083668`; digest `sha256:d6585ffd7da6dfe104a2908572435489a8470ab5afac4a7d12875bb6c835b72c`.

### Fechamento contínuo atualizado

Itens 1–54 revalidados em 04–06/12/2026: 53 NXDOMAIN e 1 host HTTP 200 sem canonical próprio/publicação dedicada comprovada. Portanto, 0/54 possuem publicação própria completa comprovada.

### Decisão

0 uploads, 0 submissões e 0 peças sociais. A fila de divulgação registra canal “Não elegível”, data 06/12/2026, hash e ID ausentes por inexistência de publicação. ARQ-007 e ARQ-099 permaneceram preservadas.

## Fechamento da revalidação — itens 55–56 e total 56/56 (07/12/2026, manhã BRT)

| Item | URL | DNS | Publicação comprovada | Estado |
|---:|---|---|---|---|
| 55 | https://escaneardossiefuncionario-novalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |
| 56 | https://digitalizacaodepartamentopessoal-novalima.arquindex.com.br/ | NXDOMAIN | Não | Não publicado |

### Evidências do lote final

- Rede/SEO: execução [47812810012](https://github.com/arxazure/arquindex/actions/runs/47812810012); commit `a4399f825438d8a369539fe7c27fbd0bff3f31a4`; job `146607318261`; artefato `16056975879`; digest `sha256:93e349e6fcaa171f435eedc99ad982dec48ec6229413b8b42a7d1e4a8bfd5d68`.
- Mobile/desktop: execução [47812818507](https://github.com/arxazure/arquindex/actions/runs/47812818507); commit `6d2507704602bd75d85f2a1cfbc21d64fb0ee01f`; job `146607348563`; artefato `16056702926`; digest `sha256:d000e9938f621118fdbc1c6adfeacf2a049a7a730eea898d08d7af4f4f4a0c8e`.
- Canonical renderizado: execução [47812814382](https://github.com/arxazure/arquindex/actions/runs/47812814382); commit `5f57cc39000eae6fc6ca4e0e1de4836c5169b960`; job `146607333533`; artefato `16054619845`; digest `sha256:fe156c53465b755f5c3d05c335db399b7d5db4021a71c38be353992d24dec700`.

### Resultado consolidado atual

Revalidação concluída para 56/56 nomes do manifesto: 55 NXDOMAIN; 1 host HTTP 200 sem canonical próprio, sem presença no sitemap auditado e com conteúdo divergente do artefato dedicado. Assim, 0/56 possuem publicação própria completa comprovada.

0 uploads, 0 submissões e 0 peças sociais. A fila do lote final registra canal “Não elegível”, data 07/12/2026, sem hash ou ID por inexistência de publicação. ARQ-007 e ARQ-099 permaneceram preservadas.



## Revalidação parcial — rodada de mineração/databooks (21/12/2026, 14h35–14h39 BRT)

- `databook-petrobras-elaboracao.arquindex.com.br` (ARQ-086): DNS publicado em 177.234.150.42, TLS 1.3 válido, HTTP 200 direto, canonical próprio, robots/sitemap válidos e URL listada; conteúdo e identidade renderizados em 390 e 1440 px sem overflow.
- `databook.arquindex.com.br` (ARQ-167): DNS publicado em 177.234.150.42, TLS 1.3 válido, HTTP 200 direto, canonical próprio, robots/sitemap válidos e URL listada; mobile/desktop sem overflow. Revisão manual pendente para alerta automatizado de mojibake e ausência de og:url.
- Evidência: workflow https://github.com/arxazure/arquindex/actions/runs/50859844451; artefato `17464015953`; digest `sha256:74c4c5a4188e56a739b19ec871650948205dd9b96735b584b1cb72519fa9572f`.
- Escopo total do inventário permanece 56 raízes; esta passagem reconcilia 2 itens, não comprova revalidação simultânea dos 56.
- Nenhuma criação de subdomínio, mudança de DNS, upload ou publicação social.


## Revalidação parcial — governança e DPO (21/12/2026, 20h44–20h47 BRT)

Cinco raízes do inventário foram revalidadas: `vantagens-contratar-dpo-terceirizado-empresa` (ARQ-094), `vantagens-contratar-dpo-terceirizado` (ARQ-207), `dpo-terceirizado-funciona-brasil` (ARQ-179), `dpo` (ARQ-180) e `lgpd` (ARQ-195). Todas resolveram em 177.234.150.42, apresentaram TLS 1.3 válido, HTTP 200 direto, canonical própria, identidade/WhatsApp e renderização 390/390 e 1440/1440 sem overflow. ARQ-094 está no sitemap da própria raiz; as outras quatro não. Todas as cinco declararam `og:url=https://www.arquindex.com.br/index-seo.html`, divergente da canonical.

Evidência: workflow https://github.com/arxazure/arquindex/actions/runs/50928136389; artefato `17492039856`; digest `sha256:8b6b879aad1113412dc7b8809ee353b75bce93a7b4af91c14ee98623e3e9bd4b`.

Esta passagem confirma 5 das 56 raízes, não cobertura total. Nenhum DNS, subdomínio, sitemap ou conteúdo de produção foi alterado.
