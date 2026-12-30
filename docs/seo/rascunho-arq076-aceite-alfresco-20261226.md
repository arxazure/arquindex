# Alfresco — teste de aceite antes da virada

Rascunho reversível para enriquecer apenas a ficha ARQ-076, se o trecho não existir no conteúdo de origem. Não criar outra página nem duplicar os manuais do PR #80. Autoria proposta: Equipe Arquindex; revisão técnica e data pública a confirmar. Sem preço, cliente, promessa de compatibilidade ou anúncio de oferta.

## Bloco editorial

### Como saber se o repositório de destino está pronto para a virada?

Em homologação, execute o mesmo teste antes e depois da migração: recupere um documento conhecido, confira seus metadados e revisões e repita a consulta com um perfil que **não** deve ter acesso. Registre o resultado esperado, a evidência e o responsável. Se o perfil restrito conseguir ver o documento ou se uma revisão necessária não for recuperada, mantenha a exceção aberta e não trate o teste como aceito.

**Exemplo fictício:** use o procedimento PD-014, com revisão 1 arquivada e revisão 2 vigente. O grupo Operação deve localizar a revisão vigente conforme a regra de acesso definida para o piloto; o revisor deve recuperar o histórico previsto; um usuário fora dos grupos não deve receber conteúdo nem metadados restritos na busca ou no acesso direto. Use dados sintéticos e registre os três resultados, inclusive as negativas. Deixe a restauração documentada e testada em ambiente isolado, com procedimento adequado à edição e à versão efetivamente implantadas.

**Pergunta frequente: passar no teste de pesquisa comprova restauração?** Não. Pesquisa, permissões, histórico e recuperação são verificações separadas. Defina um responsável e um critério de parada para cada uma.

Links candidatos, sem inserir antes do QA: guia de critérios de GED/ECM em https://gestao-eletronica-de-documentos-ged.arquindex.com.br/ e serviço de implantação e sustentação em https://alfresco.arquindex.com.br/. Para a central dos manuais, usar a URL confirmada do PR #80 apenas se servir a biblioteca esperada sem redirecionar para conteúdo genérico. Fonte primária para revisão: [Hyland — validação de upgrade, documentação da edição 7.3](https://docs.hyland.com/r/Alfresco/Alfresco-Content-Services/7.3/Alfresco-Content-Services/Upgrade-Content-Services/Validate-upgrade?contentId=6_do30BC7sYP4~48esa9CQ), versão arquivada, como referência de validação, não instrução de instalação nem recomendação de versão.

## Pauta social — versões de trabalho, não aprovadas

Destino candidato: https://instalaralfresco.arquindex.com.br/. Rotas com UTM devem passar por QA e ser apresentadas completas antes da aprovação. Briefs: azul-marinho, branco e azul elétrico, assinatura com logo oficial, tela fictícia e leitura em celular. Não são artes produzidas.

- Instagram: “Migrar o arquivo não basta. Em homologação, procure a versão vigente, confira o histórico e repita o teste com um perfil sem acesso. Se o documento aparecer para quem não deveria vê-lo, a migração ainda tem uma pendência. #Alfresco #GED #GestãoDocumental”. Arte vertical: Pesquisar → Conferir → Bloquear; tela ilustrada de resultados, sem interface real.
- LinkedIn: “O teste que costuma faltar no aceite do Alfresco: confirme também quem NÃO pode encontrar o documento. Use um procedimento fictício, duas revisões e três perfis. Compare busca, histórico e acesso direto antes e depois da migração. Registre evidência, responsável e ação em aberto antes de liberar a virada.” Arte horizontal: Preparar amostra → Testar perfis → Guardar evidência → Decidir; mesa técnica com matriz de aceite fictícia.
- Google Business: “Vai migrar um repositório Alfresco? Teste em homologação se os documentos certos aparecem para os perfis autorizados e se as versões continuam recuperáveis. Registre as exceções antes da virada.” Botão candidato “Saiba mais”. Arte quadrada: Perfil → Resultado esperado → Evidência; cartão de revisão técnica.

Sem mídia aprovada, nova publicação, hash de mídia ou ID. Não usar artes de permissões e versões de outro lote como substitutas. Não reabrir os lotes ARQ-207, ARQ-224 ou ARQ-225.

## 30/12 — complemento de diagnóstico: abre pelo ID, mas some na busca

O teste de permissões da pauta acima já foi usado no lote de 26/12; não reenviar. O caso abaixo é diferente e complementa o aceite sem duplicar o manual: **busca por metadado e busca no conteúdo devolvem o mesmo resultado?**

Em homologação, com um perfil autorizado, abra o arquivo sintético pelo ID confirmado. Procure-o pelo código gravado em um campo de metadados e, separadamente, por um termo conhecido que exista no texto. Registre as três respostas, horário e versão. Se abrir pelo ID e responder por metadado, mas não por termo interno, confirme primeiro se o arquivo tem texto legível, se a consulta é compatível e se o índice já teve tempo de atualizar. Encaminhe a divergência à equipe responsável; não conclua que o arquivo desapareceu ou que precisa ser reimportado. A reexecução de ingestão pode duplicar o registro.

Exemplo fictício: EQ-071 aparece ao buscar pelo identificador, mas a palavra “calibração” não retorna o PDF. Compare a camada de texto e registre o resultado para diagnóstico. Não execute reparo ou reindexação em produção a partir dessa amostra.

Fonte primária: [Hyland — Troubleshooting de Alfresco Search Community 5.9](https://docs.hyland.com/r/Alfresco/Alfresco-Search-Community/5.9/Alfresco-Search-Community/Using/Troubleshooting?contentId=AOIoYi74G_XQy5bz_edORA), para a distinção entre metadado pesquisável e texto extraído nessa versão. Não presumir serviços ou comandos iguais em 5.2 ou em instalações com Solr. Link contextual candidato: [manual existente de diagnóstico](https://arquindex-capture-doc-ocr-scan.arquindex-capture.stream/manuais/alfresco/erros-alfresco-diagnostico-solucoes/), sem copiar seu conteúdo. Autoria proposta: Equipe Arquindex, revisão técnica e preview antes de publicar.

- **Instagram:** “O documento abre pelo ID, mas não aparece pelo texto? Teste código e termo interno separadamente. Registre o resultado antes de reimportar. #Alfresco #GED #Arquindex”
- **LinkedIn:** “No teste fictício EQ-071, a busca por metadado localiza o PDF; a busca por ‘calibração’ não. Cheque a camada de texto, a consulta e a atualização do índice. Não assuma ausência de arquivo nem repita a ingestão sem diagnóstico.”
- **Google Business:** “Na homologação do Alfresco, teste a recuperação pelo identificador, pelos metadados e pelo conteúdo do arquivo. Conheça o serviço de implantação da Arquindex.” Botão candidato: Saiba mais.

Destino candidato ARQ-076, condicionado a prévia, CTA e revisão do pacote. Artes distintas, ainda em briefing: IG terminal de consulta ilustrativo com três cartões; LI mesa de diagnóstico com matriz ID → Código → Texto; GBP operador examinando PDF em tela fictícia com fluxo Localizar → Comparar → Registrar. Logo oficial a validar; azul-marinho, branco e azul elétrico. Sem arte exportada, aprovação ou envio.
