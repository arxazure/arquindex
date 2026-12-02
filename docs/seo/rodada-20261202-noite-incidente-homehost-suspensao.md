# Rodada SEO/GEO/AEO — 02/12/2026 — noite

## Alerta executivo

A amostra ARQ-217 a ARQ-222 apresentou indisponibilidade de conteúdo na Homehost. Cada URL respondeu HTTP 302 para `https://www.arquindex.com.br/cgi-sys/suspendedpage.cgi`; a página final respondeu HTTP 200 com título **Account Suspended**. Esse 200 não foi tratado como publicação válida.

Na mesma auditoria, `robots.txt` e `sitemap.xml` também terminaram na página de suspensão. A evidência cobre seis URLs e esses dois recursos compartilhados; não comprova cobertura integral de todo o domínio.

## Escopo e ações

- URLs auditadas: 6 — ARQ-217 a ARQ-222.
- Alterações em produção: 0.
- Publicações, artigos e notícias: 0.
- Submissões Search Console, Bing ou IndexNow: 0.
- Divulgação social: 0.
- Melhorias registradas:
  1. Incidente consolidado na [issue #186](https://github.com/arxazure/arquindex/issues/186).
  2. Dependência de backup/restauração vinculada à [issue #28](https://github.com/arxazure/arquindex/issues/28), comentário `7362354686`.
  3. Fichas ARQ-217 a ARQ-222 atualizadas com o estado real, evidências e bloqueio de publicação.
- Commit da fila: `92ee896ef58ab11e187b9658f823f5774a44764b`.
- A fila foi validada após a gravação lógica com 238 IDs únicos.

## Evidências

| Verificação | Workflow | Commit | Artefato | Digest |
|---|---|---|---|---|
| DNS, TLS, HTTP, redirects, SEO, robots e sitemap | [run 46997021899](https://github.com/arxazure/arquindex/actions/runs/46997021899) | `178b06c1b5fd1c3eba4ffd1d1f388377169c9ded` | `15666638574` | `sha256:2fc2e61d1c0add0f5123e0010cf2026a1f4f3b814394c8eba24b5185d1879c91` |
| Mobile e desktop | [run 46997025274](https://github.com/arxazure/arquindex/actions/runs/46997025274) | `0e37fe78044a56bbe2a202ad9c309fce3b34670f` | `15668535539` | `sha256:5e913f8c8b689ef0d80738060f478bceb87011d684181e3868da398d5887d929` |
| Canonical renderizado | [run 46997027479](https://github.com/arxazure/arquindex/actions/runs/46997027479) | `6e46d5d10cea0951125d282161569beec111c7df` | `15668715195` | `sha256:17f034d435f438ba9e98a18dc2b45b9e123cece7960095e4cf2aeff93a00ee07` |

Os três workflows concluíram com sucesso. Os artefatos mantêm a saída bruta e os digests verificáveis.

## Resultado por ficha

| Ficha | Localidade | Estado observado em 02/12/2026, 20h42–20h43 BRT |
|---|---|---|
| ARQ-217 | Vespasiano | 302 para suspensão; final 200 “Account Suspended”; sem H1, canonical, meta, conteúdo Arquindex, links, CTA ou formulário |
| ARQ-218 | Ibirité | 302 para suspensão; final 200 “Account Suspended”; sem H1, canonical, meta, conteúdo Arquindex, links, CTA ou formulário |
| ARQ-219 | Ribeirão das Neves | 302 para suspensão; final 200 “Account Suspended”; sem H1, canonical, meta, conteúdo Arquindex, links, CTA ou formulário |
| ARQ-220 | Lagoa Santa | 302 para suspensão; final 200 “Account Suspended”; sem H1, canonical, meta, conteúdo Arquindex, links, CTA ou formulário |
| ARQ-221 | Boa Vista | 302 para suspensão; final 200 “Account Suspended”; sem H1, canonical, meta, conteúdo Arquindex, links, CTA ou formulário |
| ARQ-222 | Manaus | 302 para suspensão; final 200 “Account Suspended”; sem H1, canonical, meta, conteúdo Arquindex, links, CTA ou formulário |

Para todas as seis URLs:

- DNS resolveu para `177.234.150.42`.
- TLS válido, TLS 1.3, certificado observado com validade até 27/02/2027.
- A página final tinha 16 palavras e nenhum link interno.
- Mobile e desktop renderizaram a página de suspensão, sem overflow.
- A ausência de overflow não valida as páginas comerciais originais, porque elas não foram servidas.
- Canonical, title comercial, H1, meta description, identidade, WhatsApp, CTA e formulários não puderam ser validados no conteúdo original.

## Publicação e recuperação

Não foi feita tentativa de edição via FTP, workflow de deploy, sitemap ou indexação. O acesso disponível nesta rodada não ofereceu uma origem Homehost gravável com backup restaurável comprovado. Publicar arquivos enquanto a conta está suspensa poderia ocultar a causa, perder logs ou agravar a recuperação.

Sequência segura:

1. verificar no painel Homehost a causa da suspensão;
2. preservar aviso, logs e configuração;
3. confirmar backup restaurável;
4. remover a suspensão sem alterar DNS;
5. revalidar homepage, robots, sitemap e esta amostra;
6. somente depois retomar identidade, CTA, conteúdo, sitemap e submissões.

## Inventário e deduplicação

O inventário consolidado dos 56 subdomínios continua referenciado em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`. Ele não foi reexecutado integralmente porque esta rodada ficou limitada a seis URLs e encontrou uma suspensão que torna a confirmação ampla de publicação inconclusiva.

ARQ-007 e ARQ-099 foram preservadas, sem republicação ou nova divulgação. Nenhuma peça social foi criada para ARQ-217 a ARQ-222 enquanto as URLs não entregam conteúdo válido.

## Pendência para a próxima rodada

Antes de avançar para ARQ-223 a ARQ-228, verificar se a suspensão persiste. Se persistir, manter o incidente #186 como bloqueio único e evitar criar issues duplicadas. Se a conta voltar, executar novamente os três validadores e comparar com os artefatos desta rodada antes de declarar recuperação.
