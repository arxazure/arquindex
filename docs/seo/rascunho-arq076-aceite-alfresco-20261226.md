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
