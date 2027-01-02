# Manual técnico — instalação base Alfresco e critérios de aceite
21/12/2026 — proposta técnica para revisão. Não representa instalação executada.
Referência: https://docs.alfresco.com/

## Escolha da versão
Identifique a versão exata e consulte sua matriz de compatibilidade. Alfresco 5.2 legado não deve receber automaticamente Java 17, Tomcat moderno ou SOLR de outra geração. Separe laboratório legado de ambiente moderno; avalie riscos de componentes sem suporte.

## Instalação nativa
1. Prepare máquina isolada, conta de serviço sem privilégios administrativos e armazenamento persistente.
2. Instale Java, servidor de aplicações e PostgreSQL nas versões suportadas. Crie banco e usuário exclusivos, com credenciais protegidas.
3. Distribua os WARs do repositório e Share conforme o pacote oficial da versão. Configure alfresco-global.properties com conexão ao banco, diretório de conteúdo e parâmetros de busca apropriados. Não reutilize configuração de outra versão.
4. Inicialize o repositório e acompanhe logs até completar a inicialização do esquema. Depois valide Share e autenticação.
5. Configure TLS no proxy, restrinja portas internas e valide URLs externas.
6. Teste upload, download, versionamento, pesquisa e acesso negado a usuário sem permissão. Só depois avance para AMPs.

## Docker Compose
Use a distribuição Compose correspondente à versão selecionada, fixando tags ou digests. Revise volumes, limites de memória, dependências e healthchecks. Não publique portas do banco ou SOLR. Execute em laboratório:
```sh
docker compose config --quiet
docker compose up -d
docker compose ps
docker compose logs --tail=200
```
Não use down -v em ambiente com dados. Não compartilhe saídas contendo segredos. Confirme persistência reiniciando serviços em laboratório e repetindo testes de leitura.

## Matriz de aceite
| Teste | Evidência exigida |
|---|---|
| Repositório | Inicialização sem falha fatal e resposta autenticada |
| Share | Login e navegação |
| Banco | Persistência após reinício controlado |
| Conteúdo | Upload/download com hash equivalente |
| Pesquisa | Documento de teste encontrado após indexação |
| Permissões | Acesso permitido e negado conforme grupo |
| Recuperação | Restauração isolada e repetição dos testes |

## Extensões
Instalar RM somente após aceite da base e snapshot consistente. Conferir compatibilidade do AMP com o WAR e edição, usar o procedimento oficial da versão e registrar logs. Validar Physical File Manager separadamente, sem presumir disponibilidade. Se falhar, restaurar o snapshot e repetir o aceite da base.
