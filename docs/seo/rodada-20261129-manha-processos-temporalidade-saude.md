# Rodada da manhã — ARQ-151 a ARQ-156

**Data:** 29/11/2026 (horário de Brasília)  
**Escopo:** seis URLs da fila de 238 fichas  
**Tipo:** auditoria somente leitura, revalidação móvel/canonical e governança  
**Publicações em produção:** nenhuma  
**Melhorias de página publicadas:** 0 (backup/origem e validações editoriais/comerciais pendentes)

## Resultado executivo

As seis URLs existem e respondem HTTP 200 com DNS/TLS válidos e UTF-8 correto.

ARQ-151, ARQ-154 e ARQ-155 mantêm canonical para caminhos `/output`, title com marca duplicada, conteúdo curto e ausência de logo/WhatsApp/formulário. ARQ-152 e ARQ-156 mantêm overflow móvel `512/390`. ARQ-153 permanece saudável e deve ser preservada: canonical própria, identidade, WhatsApp, sitemap e layout responsivo; o conteúdo público agora mede 885 palavras, contra 752 no registro anterior, sem publicação executada nesta rodada.

## URLs auditadas

| ID | URL | Achado principal | Mobile | Sitemap | Estado |
|---|---|---|---|---|---|
| ARQ-151 | https://mapa-de-processos.arquindex.com.br/ | Canonical `/output`, title duplicado, 314 palavras, sem logo/WhatsApp/formulário | 390/390 | URL presente | Issue #174; bloquear submissão |
| ARQ-152 | https://negocios.arquindex.com.br/ | Hub genérico, 6.040 palavras | **512/390** | URL ausente | Definir função própria e corrigir mobile |
| ARQ-153 | https://simagestao.arquindex.com.br/ | Canonical própria, 885 palavras, identidade e WhatsApp | 390/390 | URL presente | Preservada; não republicar |
| ARQ-154 | https://tabela-de-temporalidade-arquivar-documentos.arquindex.com.br/ | Canonical `/output`, title duplicado, 320 palavras, sem identidade/CTA | 390/390 | URL presente | Issue #174; não inventar prazos |
| ARQ-155 | https://tabela-de-temporalidade-documental.arquindex.com.br/ | Canonical `/output`, title duplicado, 317 palavras, sem identidade/CTA | 390/390 | URL presente | Issue #174; reconstruir método |
| ARQ-156 | https://acervos-medico-baixada-fluminense.arquindex.com.br/ | Intenção saúde/região coerente; atendimento ainda não comprovado | **512/390** | URL presente | Confirmar logística/requisitos e corrigir mobile |

O navegador confirmou `charset=UTF-8`; o indicador de mojibake do cliente HTTP simples é falso positivo.

## Evidências

- Auditoria SEO: https://github.com/arxazure/arquindex/actions/runs/46258312059  
  Commit: `bd07d4b2d4253fd247b12d2b290c8aba261db35f`  
  Artefato: `auditoria-prioridades-20261129-manha`  
  SHA-256: `2f8d62108a7462e7c9337b3cbc3a1dfc4586fdb99b9acfe7e98fd7deec334b7d`
- Mobile/desktop: https://github.com/arxazure/arquindex/actions/runs/46258313230  
  Commit: `bc28c07801cdb50c028207a9704e47cd03f0e583`  
  Artefato: `validacao-mobile-prioridades-20261129-manha`  
  SHA-256: `b18959835ff5c8f24a6cec4aab7b86bd6ea056e526a1cfc0a0477f5c4aece706`
- Canonical renderizada: https://github.com/arxazure/arquindex/actions/runs/46258314657  
  Commit: `fb67b8ae2d9df306a1007517af61cbeac40ffa6a`  
  Artefato: `canonical-dinamico-20261129-manha`  
  SHA-256: `ad5c90458b69e523f78fed2cc4c13d1ec9c17d82697326f96374c7e9ed8dfeff`

Todos os workflows terminaram com `success`.

## Governança e deduplicação

- Issue consolidada ARQ-151/154/155: https://github.com/arxazure/arquindex/issues/174
- Overflows ARQ-152/156 na issue existente #159: https://github.com/arxazure/arquindex/issues/159#issuecomment-7255279326
- Fila atualizada: commit `cd37b3b47a4f85315e73013f88b663b48bcbc4a1`
- Validação: 238 IDs únicos; ARQ-151 a ARQ-156 com um registro cada.
- ARQ-153, ARQ-007 e ARQ-099 foram preservadas; nenhuma divulgação foi repetida.
- O inventário consolidado dos 56 subdomínios permanece em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`; não foi alegada nova cobertura integral.

## Publicação e indexação

- FTP Homehost: não utilizado.
- Railway, Hostinger e ChatGPT Site: nenhum deploy executado ou declarado.
- Sitemap: nenhuma alteração.
- Search Console, Bing e IndexNow: nenhum envio.
- Artigo/notícia e redes sociais: nenhum material novo.
- Indexação, posição e leads: não verificados nem alegados.

## Próximas ações seguras

1. Mapear origem/template e concluir backup recuperável das ARQ-151, 154 e 155 antes de corrigir canonical e identidade.
2. Corrigir individualmente o overflow de ARQ-152 e ARQ-156.
3. Preservar ARQ-153 e medir conversão somente quando analytics estiver disponível.
