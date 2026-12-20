# Rodada complementar — prioridades editoriais — 20/12/2026

## Objetivo

Reorganizar a fila conforme as prioridades de Marina: manhã técnica de Alfresco/GED, tarde de databook de engenharia e noite de LGPD/DPO. ARQ-225 foi mantida como reserva e o lote DPO ARQ-207 não foi reutilizado.

## Auditoria

- Workflow: `.github/workflows/auditoria-prioridades-editoriais-20261220.yml`
- Commit: `56c88e54375dbe42764e3256ca4e053291da8057`
- Run: https://github.com/arxazure/arquindex/actions/runs/50628594360
- Artefato: `17367296315`
- Digest: `sha256:8d2ec706fbec5f168746f17a76b080b40ae8361e2dc9faedffe7551aa274b8ff`

### ARQ-181 — ECM/GED

- DNS `177.234.150.42`; TLS 1.3 válido; HTTP 200 direto.
- Canonical própria; title, H1, meta description e `index,follow`.
- 5.767 palavras; identidade, menu, WhatsApp, 1 CTA de proposta, 26 links internos e 1 JSON-LD.
- Mobile 390/390 e desktop 1440/1440, sem overflow ou mojibake renderizado.
- `og:url` incorreto: `https://www.arquindex.com.br/index-seo.html`.
- URL ausente do sitemap local.
- Sem formulário.
- **Decisão:** não promover enquanto `og:url` e sitemap não forem corrigidos e revalidados com origem/backup.

### ARQ-224 — Databooks de engenharia em Pedro Leopoldo

- DNS/TLS válidos; HTTP 200 direto.
- Canonical própria igual ao `og:url`; title/H1/meta; `index,follow`.
- 1.076 palavras; identidade, menu, WhatsApp, 2 CTAs de proposta com UTM, 18 links internos e 1 JSON-LD.
- Mobile 390/390 e desktop 1440/1440, sem overflow ou mojibake.
- URL ausente do sitemap raiz; sem formulário.
- **Decisão:** destino adequado para revisão social; inclusão no sitemap continua dependente da integração responsável e backup.

### ARQ-195 — LGPD

- DNS `177.234.150.42`; TLS 1.3 válido; HTTP 200 direto.
- Canonical própria; title, H1, meta description e `index,follow`.
- 5.852 palavras; identidade, menu, WhatsApp, 1 CTA de proposta, 27 links internos e 1 JSON-LD.
- Mobile 390/390 e desktop 1440/1440, sem overflow ou mojibake renderizado.
- `og:url` incorreto: `https://www.arquindex.com.br/index-seo.html`.
- URL ausente do sitemap local; sem formulário.
- **Decisão:** não promover enquanto `og:url` e sitemap não forem corrigidos e revalidados com origem/backup.

## Canva e fila editorial

Revisão consolidada: https://github.com/arxazure/arquindex/blob/master/docs/seo/revisao-social-20261221-consolidada.md

Foram preparados nove textos exatos com UTMs e SHA-256. O Canva produziu cinco artes utilizáveis e distintas:

- Alfresco/GED: Instagram e Google Business.
- Databook engenharia: Instagram e Google Business.
- LGPD: Google Business.

Quatro formatos continuam pendentes:

- LinkedIn Alfresco/GED: geração resultou em canvas 1200 × 1200 vazio; arte rejeitada.
- LinkedIn Databook: limite de créditos do Canva.
- Instagram e LinkedIn LGPD: limite de créditos do Canva.

Nenhuma imagem substituta foi usada. Nenhum post foi publicado.

## Alterações em produção

- Páginas: 0
- Sitemap: 0
- IndexNow/Search Console/Bing: 0
- Posts sociais: 0
- DNS/FTP/redirects: 0

Motivo: ARQ-181 e ARQ-195 têm divergência técnica de `og:url`; ARQ-224 ainda não possui o conjunto completo de três artes e não recebeu aprovação exata do novo lote.

## Próximas ações seguras

1. Localizar a origem e comprovar backup/restauração de ARQ-181 e ARQ-195 antes de corrigir `og:url` e sitemap.
2. Completar as quatro artes quando a capacidade do Canva estiver disponível.
3. Obter aprovação exata dos textos, artes e destinos da revisão consolidada.
4. Publicar cada versão somente após retorno confirmado do respectivo conector e registrar ID/URL/href final.
