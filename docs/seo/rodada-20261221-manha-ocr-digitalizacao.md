# Rodada SEO/GEO/AEO — 21/12/2026 (manhã) — digitalização/OCR

## Resultado executivo

Seis URLs foram auditadas em leitura: ARQ-182, ARQ-183, ARQ-185, ARQ-190, ARQ-192 e ARQ-200. Todas resolveram para `177.234.150.42`, negociaram TLS 1.3 e responderam HTTP 200.

Nenhuma é elegível para divulgação nesta rodada. ARQ-182 e ARQ-192 expõem `Index of /`; ARQ-183 mantém overflow 512/390; ARQ-185, ARQ-190 e ARQ-200 têm `og:url` divergente. ARQ-200, candidata à pauta de amostragem e qualidade de OCR, também está fora do sitemap, sem formulário/UTM e apresentou alerta de mojibake no viewport móvel.

Nenhuma página, sitemap, DNS, FTP ou rede social foi alterada.

## Evidências

- Workflow: https://github.com/arxazure/arquindex/actions/runs/50792463251
- Commit do workflow: `8d29691dfa2e2da20661312e58b0f8c0fb247098`
- Artefato: `17433123617`
- Digest: `sha256:4a4d79aef4c10516705ebad8ae3aa858d0c9f5d9ea591813b19b6100840dbfbc`

## Resultado por URL

| Ficha | Estado técnico | Mobile | Sitemap | Funil | Decisão |
|---|---|---:|---|---|---|
| ARQ-182 | HTTP 200 com `Index of /`; sem canonical/metadados/identidade | 390/390 | 404 | sem CTA/formulário | bloquear e localizar origem |
| ARQ-183 | canonical própria; identidade; `og:url` divergente | 512/390 | raiz ausente | sem proposta/formulário/UTM | não promover |
| ARQ-185 | canonical própria; identidade; `og:url` divergente | 390/390; alerta de encoding | raiz presente | 1 proposta; sem formulário/UTM | preservar; diferenciar |
| ARQ-190 | canonical própria; intenção genérica; `og:url` divergente | 390/390; alerta de encoding | raiz ausente | 1 proposta; sem formulário/UTM | não promover como IA |
| ARQ-192 | HTTP 200 com `Index of /`; sem canonical/metadados/identidade | 390/390 | 404 | sem CTA/formulário | bloquear e localizar origem |
| ARQ-200 | canonical própria; identidade; `og:url` divergente | 390/390; alerta de encoding | raiz ausente | 1 proposta; sem formulário/UTM | bloquear pauta OCR |

## Melhorias preparadas, não aplicadas

1. **ARQ-182:** desabilitar listagem de diretório e decidir reconstrução original ou redirecionamento justificado, após localizar origem e backup.
2. **ARQ-192:** mesma contenção da listagem, preservando decisão arquitetural e evitando página artificial.
3. **ARQ-200:** corrigir `og:url`, encoding móvel e sitemap; depois incluir resposta direta sobre amostragem, legibilidade, orientação, campos críticos e conferência manual.

Não são melhorias publicadas: faltam acesso de escrita confirmado, backup/restauração e preview.

## Social e deduplicação

Nenhuma peça foi criada ou publicada. O lote DPO ARQ-207 de 19/12 foi preservado. A revisão consolidada de 21/12 continua sem aprovação exata e com zero publicações nesta manhã.

## ChatGPT Site Capture

O projeto `appgprj_6ac67fe07cf881918d15facc73386f57` permanece ativo em Cloudflare, versão 22, sem preview, sem credencial de origem e sem função de edição confirmada. Nenhuma alteração foi feita.

## Cobertura

Cobertura parcial: seis das 238 fichas. O inventário consolidado dos 56 subdomínios não foi refeito integralmente nesta rodada.
