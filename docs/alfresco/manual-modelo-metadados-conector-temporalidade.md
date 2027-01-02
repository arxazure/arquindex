# Alfresco ECM — modelos de conteúdo, metadados e conector de temporalidade
Autoria proposta: Marina Lopes — especialista em Alfresco no Brasil pela Arquindex.
Estado: projeto de referência, não conector implementado ou homologado.
Central: https://arquindex-capture-doc-ocr-scan.arquindex-capture.stream/manuais/alfresco/
Manuais relacionados: [Instalação](manual-instalacao-base-e-docker.md), [RM e arquivo físico](manual-records-management-arquivo-fisico.md), [LDAP](manual-ldap-permissoes-auditoria.md), [SOLR](manual-search-services-solr.md).
Referência oficial para validação: https://docs.alfresco.com/

## 1. Modelo de conteúdo
Definir namespace próprio, tipos derivados de cm:content e aspectos reutilizáveis. Exemplo de fragmento XML (inserir em modelo completo com imports, namespace arq e validação de esquema):
```xml
<type name="arq:documento">
  <title>Documento corporativo</title>
  <parent>cm:content</parent>
  <properties>
    <property name="arq:codigo"><type>d:text</type><mandatory>true</mandatory></property>
    <property name="arq:classe"><type>d:text</type><mandatory>true</mandatory></property>
    <property name="arq:dataEvento"><type>d:date</type></property>
    <property name="arq:dataRevisao"><type>d:date</type></property>
    <property name="arq:bloqueioDescarte"><type>d:boolean</type><default>false</default></property>
  </properties>
</type>
```
Completar com unidade, processo, responsável, versão da tabela de temporalidade, evento inicial, destinação, estado e identificador de custódia. Usar listas controladas para classes e estados. Não armazenar dados sensíveis desnecessários em propriedades pesquisáveis. Validar modelo em laboratório antes de ativar; configurar formulários Share separadamente conforme versão.

## 2. Repositório e captura
Criar sites por domínio de negócio e grupos de acesso. Configurar classificação por tipo documental e metadados, evitando depender apenas da hierarquia de pastas. No Capture Pro, validar campos obrigatórios, OCR e hash; registrar identificador externo único para evitar duplicação. Enviar documento e propriedades via API suportada pela versão. Confirmar leitura e permissões após criação. Não usar API v1 moderna em 5.2 sem verificar disponibilidade.

## 3. Conector de temporalidade
Manter tabela versionada de regras por classe, evento inicial, prazo, unidade, destinação e fundamento. Um trabalhador agendado consulta candidatos paginados, lê propriedades atuais diretamente do repositório, calcula vencimento segundo regra aprovada, registra proposta de revisão e cria tarefa de aprovação. Não usar data de upload como início universal. Datas ausentes, regras ambíguas e bloqueios jurídicos devem encaminhar para revisão humana.
```text
para cada candidato:
  ler estado e propriedades atuais
  se bloqueio jurídico ou regra ausente: registrar pendência; continuar
  calcular data de revisão conforme evento e regra versionada
  se vencido: criar tarefa idempotente de avaliação
  registrar decisão, versão da regra e identificador da execução
```
Chave idempotente: nodeId + versão da regra + evento + etapa. Usar fila persistente, retentativas limitadas, dead-letter queue e conta de serviço de menor privilégio. Conferir estado novamente antes de qualquer transição. Descarte físico ou digital não é automático; requer autorização e evidência de impedimentos verificados. Quando RM suportado estiver disponível, preferir suas funções nativas de retenção e legal hold, sem criar regras concorrentes.

## 4. Indexação e relatórios
Configurar indexação de propriedades conforme modelo e mecanismo de busca. Testar pesquisa por código, classe, data e unidade com usuários de permissões diferentes. Não tratar SOLR como fonte transacional para decisões de descarte; revalidar no repositório. Gerar relatórios paginados de documentos sem metadados, revisão vencida, bloqueios, tarefas pendentes, transferências e destinação aprovada. Restringir exportações por perfil e registrar auditoria. Indicadores: completude = documentos com campos obrigatórios válidos / documentos avaliados; atraso = tarefas vencidas não concluídas; latência de indexação = instante pesquisável menos instante de captura.

## 5. Ciclo de vida
Capturado → validado → classificado → ativo → revisão de temporalidade → transferência, guarda permanente ou descarte autorizado. Bloqueio jurídico impede destinação incompatível. Cada transição registra ator, data, estado anterior, estado novo e justificativa. Manter trilha de auditoria protegida e política de retenção própria.

## 6. Homologação
Testar modelo inválido, metadados ausentes, documento duplicado, alteração de regra, evento inexistente, ano bissexto, bloqueio jurídico, acesso negado, atraso SOLR, falha de rede, repetição do trabalhador e recuperação de backup. Aceite: nenhuma tarefa duplicada, nenhuma destinação sem autorização, relatórios reconciliados com amostra do repositório e evidências de auditoria. Aplicações possíveis: prefeituras, engenharia, mineração e logística; não atribuir implantação específica a clientes sem evidências.
