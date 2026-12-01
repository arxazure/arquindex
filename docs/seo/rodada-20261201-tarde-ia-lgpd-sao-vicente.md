# Rodada SEO/GEO/AEO — tarde de 01/12/2026

## Escopo e limites

Rodada executada sobre **ARQ-193 a ARQ-198** (6 URLs). Cobertura parcial: não representa nova varredura integral das 238 fichas nem novo inventário dos 56 subdomínios. O inventário consolidado permanece em `docs/seo/rodada-20261113-tarde-inventario-56-consolidado.md`.

Nenhuma escrita foi feita em produção. A integração FTPS/Homehost não estava disponível e não houve comprovação de origem individual e backup recuperável para as páginas críticas. Não houve deploy em Railway, Hostinger ou ChatGPT Site.

## Evidências

| Verificação | Commit | Run | Resultado/Artifact |
|---|---|---|---|
| Canonical, title, H1 e metadados renderizados | `79116d24783323e8a291db0d785fae2fd8614d06` | [46706601396](https://github.com/arxazure/arquindex/actions/runs/46706601396) | sucesso; artifact 15518044412; SHA-256 `8de76295b49094d682dc423f0f19b1321a5794fcedd84d5e151097beefa6d700` |
| Mobile/desktop e identidade | `c0595b1da58de323153a9480bcd107e8eb3f625d` | [46706592971](https://github.com/arxazure/arquindex/actions/runs/46706592971) | sucesso; artifact 15517817203; SHA-256 `892eff2a1c3d5ceec923ae978d58aa202dca672344a594b7b4e5c60537ea1a51` |
| DNS/TLS/HTTP direto, robots e sitemap | `b4f2e39b8f5a403fdce260b8dcab72397b047643` | [46706596636](https://github.com/arxazure/arquindex/actions/runs/46706596636) | DNS resolvido; timeout TLS/HTTP em todo o lote; artifact 15519226272; SHA-256 `ea686d3e2f6ffe0bd423d8536a42e78c87b578f2a99b317ad972dbaa21880ad2` |

O navegador, que não ignora erros HTTPS por padrão, confirmou HTTP 200 nas seis URLs. A auditoria direta sofreu timeout simultâneo no IP compartilhado; por isso **robots e sitemap não são declarados revalidados** nesta rodada.

## Resultado por ficha

### ARQ-193 — inteligência/IA documental

- Navegador: HTTP 200, canonical própria, `index,follow`, logo/menu/WhatsApp e mobile 390/390.
- Title e H1 continuam genéricos de gestão da informação, sobrepondo ARQ-190.
- Sem formulário.
- Publicação anterior preservada; sitemap pendente de novo teste.

### ARQ-194 — LGPD para compras em São Vicente

- Navegador: HTTP 200, canonical própria, title/H1 coerentes com São Vicente e compras, identidade e WhatsApp.
- Overflow móvel 512/390; sem formulário.
- Atendimento/logística local não comprovados.
- Não divulgada; pendência regional deduplicada na issue #176.

### ARQ-195 — pilar LGPD

- Navegador: HTTP 200, canonical própria, `index,follow`, identidade/WhatsApp e mobile 390/390.
- Mantém conteúdo de consultoria LGPD/DPO em BH.
- Papel de pilar versus páginas de apoio ainda indefinido; sem formulário.
- Publicação anterior preservada.

### ARQ-196 — privacidade de dados

- Navegador: HTTP 200, canonical própria, `index,follow`, identidade/WhatsApp.
- Title/H1 equivalentes ao cluster LGPD em BH.
- Overflow móvel 512/390; sem formulário.
- Não divulgada.

### ARQ-197 — mapeamento jurídico em São Vicente

- Navegador: HTTP 200, canonical própria, title/H1 locais, identidade e WhatsApp.
- Overflow móvel 512/390; sem formulário.
- Atendimento/logística local não comprovados.
- Não divulgada; pendência regional deduplicada na issue #176.

### ARQ-198 — melhores consultorias LGPD

- Navegador: HTTP 200, canonical própria, `index,follow`, identidade e WhatsApp.
- Title usa “Melhores Consultorias” sem base comparativa documentada; H1/description são genéricos de consultoria em BH.
- Overflow móvel 512/390; sem formulário.
- Bloqueio registrado na [issue #182](https://github.com/arxazure/arquindex/issues/182).

## Até três melhorias substanciais registradas

1. **Fila persistente atualizada** para ARQ-193 a ARQ-198, com estado, limitações e três runs. Commit: `7713c14e3e0d769637a226cbd5e13d15fb7bcc50`.
2. **Issue #182 criada** para a alegação comparativa sem comprovação em ARQ-198.
3. **Pendências deduplicadas**:
   - issue #159, comentário `7319880718`: overflow de ARQ-194/196/197/198;
   - issue #176, comentário `7319880244`: alegações locais de São Vicente em ARQ-194/197.

## Conteúdo, conversão e divulgação

- As seis páginas possuem WhatsApp renderizado; nenhuma contém formulário.
- Não foram inventados preços, ofertas, casos, diferenciais, UTMs, eventos ou leads.
- Não houve artigo: não apareceu fonte nova que justificasse material editorial distinto.
- Não houve divulgação social: ARQ-194/197 dependem de atendimento local comprovado; ARQ-198 está bloqueada; ARQ-193/195/196 exigem diferenciação editorial.
- ARQ-007 e ARQ-099 permaneceram intocadas.

## Sitemap e submissão

Nenhum sitemap foi alterado e não houve Search Console, Bing ou IndexNow. A checagem fresca de sitemap/robots ficou inconclusiva por timeout direto; não há alegação de indexação, posição, envio ou cobertura total.

## Próximas ações seguras

1. Repetir somente a checagem direta de robots/sitemap quando o host estiver estável.
2. Confirmar atendimento/logística em São Vicente antes de qualquer conteúdo local.
3. Corrigir overflow individualmente em ARQ-194/196/197/198 após origem e backup.
4. Definir pilar e consolidação do cluster LGPD.
5. Substituir “melhores” por critérios objetivos antes de promover ARQ-198.
