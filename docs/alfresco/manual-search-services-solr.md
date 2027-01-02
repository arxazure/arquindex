# Alfresco Search Services: diagnóstico de indexação e pesquisa
**Autoria proposta:** Marina Lopes — especialista em Alfresco no Brasil pela Arquindex.
**Estado:** revisão técnica e teste em laboratório pendentes.
**Central de manuais:** https://arquindex-capture-doc-ocr-scan.arquindex-capture.stream/manuais/alfresco/
**Leitura complementar:** [Instalação base e Docker](manual-instalacao-base-e-docker.md), [LDAP e permissões](manual-ldap-permissoes-auditoria.md).
**Fonte oficial consultada:** https://docs.alfresco.com/search-services/latest/ (Search Services 2.0; não implica compatibilidade com Alfresco 5.2).

## 1. Arquitetura e sintomas
O repositório mantém conteúdo e metadados; o mecanismo de busca mantém índices derivados. A atualização do índice pode ocorrer depois da transação no repositório. Distinguir atraso de indexação, falha de transformação textual, falha de conectividade e restrição de acesso.

## 2. Inventário antes de corrigir
Registrar versões do repositório, Share, Search Services, Java e transformadores, nomes de serviços, volumes e configuração de comunicação. Em Docker, executar:
```sh
docker compose config --services
docker compose ps
docker compose logs --since=30m --tail=300
```
Redigir segredos e dados pessoais antes de exportar logs. Usar nomes reais de serviços nos comandos seguintes.

## 3. Diagnóstico de HTTP 404
Verificar se a requisição chega ao proxy ou ao serviço de busca; comparar contexto e porta com a configuração da versão. Dentro da rede privada, verificar resolução DNS e conectividade entre os containers. Não publicar a interface administrativa do SOLR na internet. Um 404 não comprova corrupção do índice. Conferir configuração de comunicação segura, certificados ou segredo compartilhado conforme versão.

## 4. Teste funcional reproduzível
Criar documento sintético com nome exclusivo e texto único, registrar horário de upload e identificador. Confirmar leitura direta pelo repositório. Pesquisar primeiro pelo nome, depois pelo conteúdo. Repetir em intervalos controlados e registrar latência até localização. Se nome aparece mas texto não, investigar transformação e tipo MIME. Se administrador encontra e usuário comum não, verificar ACL e grupos. Repetir após revogação de acesso e verificar que resultados não vazam informação.

## 5. Reindexação
Antes de reindexar, medir espaço disponível, tamanho do índice, volume de transações e janela de manutenção. Fazer backup consistente e validar recuperação. Consultar procedimento de reindexação da versão; não apagar volumes nem executar comandos destrutivos em produção. Monitorar progresso e erros; repetir testes de nome, conteúdo e permissões. Critérios de aceite: amostra pesquisável, latência registrada, nenhuma exposição indevida e restauração demonstrada.

## 6. Aplicações em grandes projetos
Prefeituras: pesquisa de processos administrativos e classificação por unidade. Engenharia: recuperação de desenhos, revisões e databooks. Mineração e logística: pesquisa de documentação de qualidade, manutenção e operações. São exemplos de aplicação, não resultados comprovados de clientes específicos.

## 7. Estudos de caso e autoria
Referências de projetos informadas por Marina Lopes: Prefeitura de Montes Claros, Construtora Terraço, Cimcop Engenharia, Belocal e Viaouros Coletivos. Antes da publicação nominal, validar grafia, escopo contratado, papel da Arquindex, autorização de divulgação e evidências. Não atribuir implantação Alfresco, métricas ou resultados a cada organização sem confirmação. Não alegar certificação profissional não comprovada.
