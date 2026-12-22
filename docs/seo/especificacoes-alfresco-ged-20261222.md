# Especificações reversíveis — Alfresco e GED — 22/12/2026

Estado: **preparadas, não publicadas**. Aplicar somente depois de identificar origem individual, acesso de escrita, backup/restauração e preview. Não alterar DNS, URL, canonical ou arquitetura.

## 1. ARQ-102 — permissões, versões e recuperação

**URL:** https://gestao-eletronica-de-documentos-ged.arquindex.com.br/  
**Intenção única:** como validar permissões, versionamento e recuperação antes de aprovar um GED/ECM.

### Bloco editorial proposto

**H2: Um teste simples antes do aceite**

Use um conjunto fictício de três documentos: contrato, procedimento e desenho técnico. Crie os grupos Leitura, Colaboração e Gestão. A validação deve demonstrar, com usuários de teste, quem consegue visualizar, editar, criar versão e excluir; registrar herança ou exceção de permissão; publicar uma nova versão com comentário; recuperar a versão anterior; e restaurar um item excluído ou um conjunto de backup em ambiente controlado.

**Exemplo verificável:** o usuário de Leitura abre a versão vigente, mas não altera o arquivo; Colaboração envia uma revisão sem apagar o histórico; Gestão aprova a versão e consulta o registro da alteração. O aceite documenta resultado, evidência, responsável e pendência. Isso não substitui desenho de segurança nem garante conformidade.

### FAQ real

- **Permissão por pasta basta?** Não necessariamente. O teste deve confirmar herança, exceções, grupos e o efeito no documento real.
- **Versionamento é backup?** Não. Versões ajudam a acompanhar alterações do conteúdo; recuperação operacional exige backup e restauração testados.
- **O que registrar no piloto?** Usuário/grupo, ação esperada, resultado observado, evidência, responsável e ação aberta.

### Links contextuais internos

- Implantação e sustentação Alfresco: https://alfresco.arquindex.com.br/
- Alfresco InCloud e gestão de arquivos: https://www.arquindex.com.br/alfresco-incloud-gestao-arquivos.html

### Fontes primárias

- Hyland/Alfresco — User roles and permissions: https://docs.hyland.com/r/Alfresco/Alfresco-Content-Services/23.3/Alfresco-Content-Services/Using/User-roles-and-permissions
- Hyland/Alfresco — About Versioning: https://docs.hyland.com/r/Alfresco/Alfresco-Content-Services/25.5/Alfresco-Content-Services/Configure/Repository/About-Versioning
- Hyland/Alfresco — Back up and restore repository: https://docs.hyland.com/r/Alfresco/Alfresco-Content-Services/26.2/Alfresco-Content-Services/Administer/Backup-and-migrate/Back-up-and-restore/Back-up-and-restore-repository

**Autoria/revisão proposta:** Equipe Arquindex; revisão técnica institucional obrigatória antes da publicação. Não atribuir a pessoa sem confirmação.

## 2. ARQ-043 — identidade, `og:url` e interlinks

**URL:** https://www.arquindex.com.br/alfresco-belo-horizonte.html

- Preservar title, H1, meta description, canonical e conteúdo de implantação/migração.
- Usar o logo oficial público e os componentes atuais do cabeçalho, menu responsivo, rodapé e WhatsApp do site principal.
- Incluir `<meta property="og:url" content="https://www.arquindex.com.br/alfresco-belo-horizonte.html">`.
- Adicionar links editoriais, sem bloco repetitivo, para:
  - https://alfresco.arquindex.com.br/
  - https://gestao-eletronica-de-documentos-ged.arquindex.com.br/
  - https://www.arquindex.com.br/alfresco-incloud-gestao-arquivos.html
- Inserir CTA “Solicitar diagnóstico de implantação” apenas se o destino atual de orçamento for validado; usar UTM somente no href final aprovado.
- Critério de aceite: logo/menu/rodapé/WhatsApp presentes, 390 px e 1440 px sem overflow, canonical=`og:url`, links HTTP 200 e nenhuma alegação nova de versão, arquitetura, cliente ou prazo.

## 3. ARQ-133 — meta e fatores de custo

**URL:** https://ecm.arquindex.com.br/custo.html

**Meta proposta:** “Entenda os fatores que influenciam o custo de um ECM: migração, infraestrutura, integrações, permissões, suporte e critérios de aceite. Solicite diagnóstico.”

Estruturar resposta direta em seis fatores: volume e qualidade do acervo; metadados; migração; infraestrutura; integrações/permissões; suporte e recuperação. Não publicar faixa, preço, desconto ou oferta sem validação comercial datada.

**Critério de aceite:** title/H1/canonical preservados; meta completa; resposta sem valor histórico; CTA apontando a destino verificado; 390 px e 1440 px sem overflow; sitemap somente após deploy confirmado.
