# Alfresco — roteiro de homologação técnica
Data: 21/12/2026. Material editorial em revisão; não constitui instalação homologada.
Central existente: https://arquindex-capture-doc-ocr-scan.arquindex-capture.stream/manuais/alfresco/
Referência primária: https://docs.alfresco.com/

## 1. Inventário e compatibilidade
Registrar versão exata do repositório, Share, Java, banco, sistema operacional e mecanismo de busca. Consultar a matriz de plataformas suportadas da versão escolhida. Não misturar imagens ou AMPs de versões diferentes. Community 5.2 é uma linha legada: não presumir compatibilidade com Java 17, Debian 13 ou Search Services moderno.

## 2. Instalação base
Em ambiente isolado, provisionar banco e armazenamento persistente; configurar credenciais fora do código, DNS interno e TLS. Instalar o repositório e Share conforme a documentação da versão. Antes de módulos adicionais, testar autenticação, criação de site, upload, download, versionamento, permissões e pesquisa. Registrar logs e versões. Não expor banco ou busca diretamente à internet.

## 3. Diagnóstico
Em Docker Compose, executar docker compose ps e docker compose logs --tail=200 para identificar serviços indisponíveis. Conferir conectividade entre Share e repositório, configuração de proxy e URLs externas. HTTP 404 no SOLR exige verificar versão, contexto e endpoint configurado, não reinstalação automática. Redigir segredos antes de compartilhar logs.

## 4. Records Management e arquivo físico
Confirmar compatibilidade e disponibilidade do módulo para a edição escolhida. Fazer snapshot consistente do banco e contentstore, testar restauração em ambiente separado e instalar somente um módulo por etapa. Validar classificação, declaração de registros, retenção, permissões e trilha de auditoria. Gestão de caixas físicas exige validação específica de localização, movimentação e cadeia de custódia; não presumir que está incluída no módulo.

## 5. OCR e integração
Testar documentos representativos: imagem, PDF pesquisável e documentos multipágina. Medir qualidade de extração com amostra revisada manualmente. Preservar original e metadados; usar hash para verificar integridade. Hash isolado não substitui assinatura digital nem os requisitos aplicáveis do Decreto 10.278/2020. Integrações REST/CMIS devem usar autenticação e autorização de menor privilégio.

## 6. Backup e aceite
Coordenar backup consistente do banco, contentstore e configurações. Registrar manifesto e hashes, testar recuperação em ambiente isolado e medir RPO/RTO. Aceite somente com evidência de recuperação, testes funcionais e controle de acesso. Nenhuma funcionalidade é declarada homologada por este roteiro.

## Integração editorial
Vincular os manuais existentes sem republicar cópias concorrentes. Páginas comerciais de digitalização, OCR, guarda, LGPD, DPO e gestão documental devem apontar para recursos técnicos pertinentes, com autoria e revisão verificadas. Não alterar canonical, sitemap ou produção antes de validar o destino e backup.
