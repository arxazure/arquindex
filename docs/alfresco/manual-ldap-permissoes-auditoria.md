# LDAP, Active Directory e permissões no Alfresco
Proposta técnica — validar na versão escolhida.
Fonte: https://docs.alfresco.com/

## Arquitetura
Identificar diretório corporativo, domínio, grupos e política de autenticação. Usar LDAPS ou mecanismo TLS suportado, validar cadeia de certificados e restringir conectividade. Criar conta de consulta com privilégios mínimos; guardar segredo em mecanismo protegido, nunca no GitHub.

## Configuração
Consultar a documentação da versão para cadeia de autenticação e subsistema LDAP/AD. Definir base de pesquisa, filtro de usuários, grupos e mapeamento de atributos. Testar com unidade organizacional piloto antes de sincronizar toda a empresa. Preservar conta administrativa de contingência protegida.

## Autorização
Autenticação não equivale a autorização. Mapear grupos de negócio para papéis e permissões nos sites e pastas. Evitar concessões diretas indiscriminadas. Avaliar herança, compartilhamento externo e acesso anônimo. Testar usuários autorizados, não autorizados e desligados, inclusive via API e busca.

## Auditoria e aceite
Registrar sucesso e falha de login, alteração de grupos, acesso negado e mudanças de permissões conforme recursos da versão. Validar política de retenção dos logs e acesso restrito. Testar indisponibilidade do diretório, recuperação e revogação de acesso; medir atraso de sincronização. Não expor dados pessoais ou credenciais nos relatórios.
