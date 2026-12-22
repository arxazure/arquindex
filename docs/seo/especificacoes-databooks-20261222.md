# Especificações reversíveis — Databooks — 22/12/2026

Estado: **preparadas, não publicadas**. Aplicar somente após origem individual, acesso de escrita, backup restaurável e preview. Não alterar DNS, URL, canonical, hospedagem ou sitemap em lote.

## 1. ARQ-086 — vínculo entre compra, equipamento, inspeção e revisão

**URL:** https://databook-petrobras-elaboracao.arquindex.com.br/  
**Intenção:** montagem e conferência de databook técnico.  
**Regra:** o exemplo é fictício e não comprova liberação de engenharia, cliente, oferta ou afiliação.

### Bloco proposto

**H2: Da ordem de compra ao registro de inspeção: sua equipe encontra a versão certa?**

Um índice de databook deve permitir seguir o vínculo entre a origem contratual, o equipamento, o registro de inspeção, os anexos e o estado de revisão. Exemplo fictício:

| Campo | Exemplo | Estado que precisa ser registrado |
|---|---|---|
| Ordem de compra | OC 024 | referência de origem |
| Equipamento | CV-014 | item relacionado à OC |
| Inspeção | INSP-031 | registro vinculado ao equipamento |
| Anexos | A/B | presença, legibilidade e vínculo |
| Revisão | Rev. A | última versão aceita |
| Revisão em análise | Rev. B | não liberada |
| Responsável | responsável pela revisão | nome/função confirmados no projeto |
| Pendência | ação em aberto | responsável, prazo e evidência de encerramento |

**Resposta direta:** o databook não deve tratar “último arquivo recebido” como “última revisão aceita”. O índice precisa separar recebido, em análise, aceito, substituído e pendente. No exemplo, Rev. A continua sendo a última versão aceita; Rev. B deve aparecer como em análise e não pode ser apresentada como liberada.

### Checklist de conferência

1. confirmar o vínculo OC → equipamento → inspeção;
2. conferir se anexos A/B pertencem ao mesmo registro;
3. registrar revisão, data, estado e responsável;
4. distinguir versão aceita de versão em análise;
5. abrir ação para ausência, divergência ou documento ilegível;
6. encerrar a ação somente com evidência verificável.

### Links contextuais internos

- Página pilar de montagem de databooks: https://databook.arquindex.com.br/
- Databooks de engenharia em Pedro Leopoldo: https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/pedro-leopoldo/

**Autoria proposta:** Equipe Arquindex.  
**Revisão obrigatória:** responsável técnico institucional confirmado antes do deploy.  
**CTA:** “Solicitar diagnóstico do índice e das pendências” somente se o destino atual for validado. Não usar inscrição em curso ou referência histórica de 2020.

## 2. ARQ-167 — `og:url`, caracteres e links internos

**URL:** https://databook.arquindex.com.br/

- Preservar title, H1, meta description, canonical, JSON-LD, sitemap, identidade e CTAs existentes.
- Incluir `<meta property="og:url" content="https://databook.arquindex.com.br/">`.
- Revisar o texto renderizado em UTF-8; o detector marcou possível mojibake, sem overflow.
- Inserir links editoriais, não um rodapé repetitivo, para:
  - https://databook-petrobras-elaboracao.arquindex.com.br/
  - https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/pedro-leopoldo/
- Critério de aceite: canonical=`og:url`; caracteres corretos em 390 e 1440 px; links HTTP 200; sitemap preservado; nenhuma alegação nova de cliente, certificação ou liberação.

## 3. ARQ-217/ARQ-218 — controle contra páginas regionais artificiais

**URLs:**
- https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/vespasiano/
- https://www.arquindex.com.br/seo-regional/gestao-documental-ecm-databooks/ibirite/

**Evidência:** similaridade neutralizada por cidade de 82,17%, workflow https://github.com/arxazure/arquindex/actions/runs/51127274005.

Antes de qualquer identidade, CTA, sitemap ou divulgação, registrar para cada URL:

- atendimento/logística real e distinta;
- intenção de busca própria;
- exemplo técnico diferente e publicável;
- perguntas frequentes específicas;
- links internos recebidos e enviados;
- decisão de manter, consolidar ou redirecionar.

Sem essas evidências, preservar as páginas sem nova expansão e priorizar ARQ-086, ARQ-167 e ARQ-224. Nenhum redirect deve ser criado sem mapear backlinks, sitemap, canonical e rota de destino.
