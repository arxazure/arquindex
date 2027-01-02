# Alfresco — quando uma mudança de busca está pronta para produção?

02/01/2027 · rascunho para a [página existente de implantação Alfresco](https://instalaralfresco.arquindex.com.br/), não nova URL. Diferente do lote de dezembro, que avaliou versão, histórico e acesso: aqui o teste separa busca no corpo, busca por propriedade e filtro de resultados. Não tocar no ambiente de clientes.

**Resposta direta:** em homologação, rode a mesma matriz de consultas antes e depois da mudança. Mantenha a mesma conta de teste, a mesma amostra sintética e o mesmo tempo de estabilização combinado. Compare os identificadores esperados, não apenas o total de resultados. Se o arquivo abre mas não aparece pelo corpo do texto, separe essa falha de um problema de propriedade ou filtro. Registre em qual consulta isso aconteceu.

| Consulta em homologação | Resultado esperado | Evidência |
|---|---|---|
| Palavra distintiva que só existe no corpo do DOC-01 sintético | DOC-01 aparece; DOC-02 não aparece | Lista de IDs observados e hora |
| Código exclusivo de propriedade do DOC-02 sintético | DOC-02 aparece | Valor de teste e ID observado |
| Mesma consulta anterior com filtro de tipo incompatível | Nenhum dos dois aparece | Filtro selecionado e resposta |
| Termo inexistente nos documentos de teste | Nenhum resultado da amostra | Consulta executada e saída |

As consultas devem ser formuladas na interface e versão realmente homologadas. Não use sintaxe ou prazos idênticos para arquiteturas diferentes. Não promover se uma linha falhar: registrar qual comportamento mudou, restaurar a configuração anterior no piloto quando aplicável e repetir com a mesma matriz. Isso é um critério editorial de aceite, não promessa sobre um produto ou oferta.

Fonte: [Hyland, referência de busca textual — Alfresco Search Services 2.0](https://docs.hyland.com/r/Alfresco/Alfresco-Search-Services/2.0/Alfresco-Search-Services/Using/Full-text-search-reference), contexto para a distinção entre busca e campos; a matriz é proposta editorial. Link contextual para a [central de manuais Alfresco](https://arquindex-capture-doc-ocr-scan.arquindex-capture.stream/manuais/alfresco/), sem copiar os guias. Autoria/revisão institucional a confirmar. Para integrar: localizar o bloco atual sobre homologação, eliminar repetição, inserir só a matriz e preservar CTA, canonical e layout. Se o preview regredir, reverter o bloco. Nenhum deploy sem origem e backup/restauração comprovados.

## Instagram @arquindex
Busca no conteúdo e filtro por campo precisam passar por testes separados. Antes de promover a configuração no Alfresco, compare quais documentos a busca encontra no piloto. O total de resultados pode continuar igual mesmo quando os arquivos encontrados mudam.

https://instalaralfresco.arquindex.com.br/?utm_source=instagram&utm_medium=organic_social&utm_campaign=alfresco_aceite_busca_20270102&utm_content=feed_post

#Alfresco #GED #Arquindex

Brief vertical: três cartões fictícios “Texto”, “Campo”, “Filtro”, com documento destacado; marca oficial em azul-marinho, branco e azul elétrico. Título curto “O resultado certo apareceu?”.

## LinkedIn Arquindex BH
Antes de promover uma mudança de busca no Alfresco, compare a mesma amostra e conta de teste. Procure um termo no corpo, um código em uma propriedade e repita com um filtro que deveria excluir o documento. Anote os IDs esperados e os observados. Se a contagem não mudar, mas os IDs mudarem, ainda há uma diferença a investigar.

https://instalaralfresco.arquindex.com.br/?utm_source=linkedin&utm_medium=organic_social&utm_campaign=alfresco_aceite_busca_20270102&utm_content=company_post

Brief horizontal: bancada de homologação com matriz de resultados ilustrativa; foco nos IDs trocados e três etapas. Arte distinta e sem reproduzir uma interface real.

## Google Business Arquindex em BH
Vai alterar a busca no Alfresco? No piloto, compare os documentos esperados e encontrados antes e depois da mudança. Confira texto, propriedade e filtro em testes separados.

Botão Saiba mais: https://instalaralfresco.arquindex.com.br/?utm_source=google&utm_medium=organic_local&utm_campaign=alfresco_aceite_busca_20270102&utm_content=business_profile_post

Brief quadrado: composição com lupa sobre duas fichas de teste diferentes e diagrama curto “Consultar → Comparar → Decidir”.

Estado: textos e briefs, sem mídia final ou aprovação. Antes de revisão privada, conferir artes distintas, logo, escala de celular e destino parametrizado exato. Sem uso de casos, clientes ou ofertas não confirmadas.
