# Rodada de 02/01/2027 — manhã — Alfresco, Betim e Capture

Seis URLs verificadas: cinco HTTP 200, quatro com canonical própria. Nenhuma escrita em produção.

[Workflow](https://github.com/arxazure/arquindex/actions/runs/53292215042) · commit `ecae7c9066bd7f175c9561e5b3aac38f02b742c9` · [artefato JSON](https://github.com/arxazure/arquindex/actions/runs/53292215042/artifacts/18463680961) · `sha256:95879f3fc81a1dbcca8cb99d36d056de372b8e0bdc7fee70f725f9c89e264a37`.

| Ficha | Rede/HTTP | Canonical/og:url | Robots/sitemap raiz | Mobile; desktop (viewport/conteúdo) | Links internos/proposta/UTM/forms |
|---|---|---|---|---|---|
| [ARQ-043](https://www.arquindex.com.br/alfresco-belo-horizonte.html) | DNS/TLS OK · 200 | própria / ausente | 200/200; URL não localizada | 390/390; 1440/1440 | 5/0/0/0 |
| [ARQ-076](https://instalaralfresco.arquindex.com.br/) | DNS/TLS OK · 200 | própria / ausente | 200/200; URL encontrada | 390/390; 1440/1440 | 0/3/1/0 |
| [ARQ-159](https://alfresco.arquindex.com.br/) | DNS/TLS OK · 200 | própria / divergente | 200/200; URL não localizada | 390/390; 1440/1440 | 27/1/0/0 |
| [MANIFEST-ALFRESCO-BETIM](https://alfrescoembetim.arquindex.com.br/) | Não resolveu no runner; TLS/HTTP não comprovados | — | — | — | — |
| [CAPTURE-MANUAIS](https://arquindex-capture-doc-ocr-scan.arquindex-capture.stream/manuais/alfresco/) | DNS/TLS OK · 200 | própria / igual | 200/200; URL encontrada | 390/390; 1440/1440 | 12/0/0/0 |
| [CAPTURE-PUBLICO](https://arquindex-captura-online.arquindex-ex-2480.chatgpt.site/) | DNS/TLS OK · 200 | ausente / ausente | 404/404; URL não localizada | 390/390; 1440/1440 | 6/0/0/8 |

- **ARQ-043** — Title: Alfresco em BH: Implantação de GED e ECM | Arquindex · H1: Alfresco ECM em Belo Horizonte: implantação, migração e evolução com critérios de aceite · Descrição: Implantação e migração de Alfresco em Belo Horizonte: metadados, permissões, organização documental e testes. Solicite um diagnóstico à Arquindex. · Robots: index,follow,max-image-preview:large.
- **ARQ-076** — Title: Implantação Alfresco: Aceite e Recuperação | Arquindex · H1: Como validar a recuperação de uma implantação Alfresco · Descrição: Veja quais evidências solicitar em um teste de recuperação do Alfresco: documentos, versões, metadados, permissões e critérios de aceite. · Robots: index,follow.
- **ARQ-159** — Title: Alfresco | implantação e sustentação Alfresco em Belo Horizonte | Arquindex · H1: implantação e sustentação Alfresco em Belo Horizonte para empresas. · Descrição: Entenda como a Arquindex aplica implantação e sustentação Alfresco em Belo Horizonte para empresas, com foco em rastreabilidade, produtividade, LGPD, organização documental e acesso rápido à informação. · Robots: index,follow,max-image-preview:large.
- **CAPTURE-MANUAIS** — Title: Manuais Alfresco: implantação, instalação e diagnóstico | Arquindex · H1: Alfresco: planejar, implantar e resolver. · Descrição: Guias técnicos Arquindex sobre planejamento, Debian Docker, erros, migração Windows e avaliação de Railway. · Robots: index,follow.
- **CAPTURE-PUBLICO** — Title: Arquindex Capture · H1: Do papel ao destino certo. · Descrição: Digitalização, revisão e indexação documental Arquindex. · Robots: ausente.

### Decisões

- **ARQ-043** — menu/WhatsApp detectados, logo e rota de proposta não detectados. Preservar intenção BH. Revisar logo e destino do CTA em preview, sem inferir ausência pelo filtro.
- **ARQ-076** — presente no sitemap raiz, canonical própria, logo/menu/WhatsApp e três links do tipo proposta detectados. Nenhum link para a central dos manuais achado no HTML. Candidato a um link contextual no trecho de homologação, sem copiar guia. O lote de 26/12 **já foi confirmado** no Google Business; ID de envio `2722266519261631764`, cartão público localizado em 27/12 conforme [ledger](./publicacao-social-lote-20261226-noite.md). A instrução antiga de verificar PROCESSING não é pendência ativa; não reenviar.
- **ARQ-159** — `og:url` genérico (`index-seo.html`) diverge da canonical; não localizada no sitemap raiz. Comparação por conjuntos de cinco palavras do texto principal com ARQ-076 arredondou para zero; não é prova de originalidade nem de intenções distintas. Conservar implantação/sustentação em ARQ-159 e aceite/recuperação em ARQ-076, verificar fonte antes de inserir links.
- **Manuais e Capture** — central Cloudflare tem canonical própria e quatro hrefs de manuais observados. Não se verificou HTTP individual desses quatro destinos: o link candidato é para a central, não cópias indexáveis. Raiz pública do projeto Sites, também em Cloudflare, responde 200 sem canonical, com robots/sitemap 404. São dois destinos distintos, sem mudança de rotas, formulários, configuração ou dados. Nenhum checkout, backup, preview ou deploy do projeto confirmado nesta rodada.
- **Inventário** — `alfrescoembetim.arquindex.com.br` consta no manifesto, mas não resolveu no runner. Publicação não comprovada, sem inferir NXDOMAIN autoritativo nem criar DNS. [Linha de base dos 56](./rodada-20261207-manha-inventario56-fechamento.md) preservada.

A auditoria rodou em Chromium sem mídia/fontes/imagens; não atesta aplicação completa da identidade, rodapé ou WhatsApp flutuante. A contagem HTML não comprova o fluxo de CTA, formulário, lead ou evento. LiteSpeed não identifica provedor ou raiz FTP. Sem evidência nova de restauração e preview na [issue #28](https://github.com/arxazure/arquindex/issues/28); sem FTP, novo deploy, mudança DNS/sitemap ou submissão Search Console/Bing/IndexNow. Sem alegação de indexação ou posição. ARQ-007/099 preservadas.

### Editorial e social

[Matriz nova de aceite de busca](./rascunho-alfresco-aceite-busca-20270102.md) · commit `06120cf7dc477d9101c88e7e6a4031d829b171a5`; referência Hyland e teste fictício de corpo, propriedade e filtro, distintos da pauta anterior de versão e acesso. [Fila](./fila-editorial-20261229-20270104.md) · commit `a7c5a1af24126eb2caef6193438c2fec2338cab2`. Sem oferta/preço ou cliente citado. Três textos e briefs, sem artes finais ou aprovação, e não equivalem a sete dias de peças prontas. Nenhum novo lote aprovado achado nos registros consultados; o catálogo expõe as três ações de publicação, sem provar sessão habilitada. Não houve nova tentativa de criação nem repetição de leitura bloqueada ou geração em quota sem mudança conhecida. Instagram **0**, LinkedIn **0**, GBP **0** novos confirmados pela rotina nesta rodada. Nenhum DM de peças incompletas.
