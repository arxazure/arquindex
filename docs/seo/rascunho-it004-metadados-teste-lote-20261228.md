# Alfresco: como testar a validação de metadados antes de migrar um lote
Rascunho interno, 28/12/2026. Complemento à instrução IT-004 já existente no repositório, não uma página nova. O texto atual orienta testar a importação; este quadro acrescenta entradas, resultados esperados e critérios de bloqueio. Origem de publicação, autoria institucional e revisão técnica ainda a confirmar. Não altera a ARQ-043, ARQ-159 ou o Capture.

## Bloco proposto para IT-004

Teste não só se o documento entra: verifique se cada campo é preservado, se um registro inválido deixa evidência e se a correção não duplica o item. Em homologação, use três registros fictícios e uma chave externa de origem estável, distinta do nome do arquivo.

| Entrada | Resultado esperado no processo piloto | Evidência |
|---|---|---|
| Contrato CT-021 com unidade e data em formato aceito | Importa no tipo previsto, com os valores conferidos no repositório | Chave externa, ID do nó e valores lidos após gravar |
| CT-022 sem unidade obrigatória no mapeamento aprovado | Não avança para o lote aceito; pendência enviada para revisão, sem inventar valor | Campo faltante, motivo, responsável e registro da tentativa |
| CT-023 com unidade fora da lista, depois corrigida | A correção é processada uma vez; uma nova execução não cria outra cópia para a mesma chave | Valor antes/depois, conciliação por chave e contagem |

O tratamento de exceções e a reexecução dependem do importador ou da integração escolhida, não são promessa do Alfresco. Valide onde a restrição é aplicada e se busca e acesso respeitam o resultado antes de liberar o piloto. Se o item inválido aparecer como aceito, o lote não passa. Refaça o teste em ambiente isolado após corrigir o mapeamento.

Fonte primária: [Hyland, Content models — Alfresco Content Services 25.2](https://docs.hyland.com/r/Alfresco/Alfresco-Content-Services/25.2/Alfresco-Content-Services/Configure/Content-models/Introduction?contentId=dIxkvz73bYNWDhat2kjE0w), consultada em 28/12/2026. A documentação fundamenta tipos, aspectos e propriedades; não aplicar seus passos à edição 5.2 sem verificação específica. Link contextual candidato: [implantação e sustentação Alfresco](https://alfresco.arquindex.com.br/); revisar diagnóstico da rodada antes de usar. Autoria proposta: equipe editorial Arquindex, sem assinatura nominal ou data de revisão inventada.

## Próxima pauta social — rascunho inédito, não enviado

- Instagram @arquindex — “O arquivo entrou. E os metadados? Teste um registro correto, um sem campo obrigatório e um com valor inválido. Corrija a pendência e confirme que reprocessar não cria uma cópia a mais. #Alfresco #GED #GestãoDocumental #Arquindex”
- LinkedIn Arquindex BH — “No piloto de migração Alfresco, use três registros fictícios: completo, incompleto e fora do vocabulário. Compare os valores antes/depois, registre a pendência e reexecute pela chave de origem. Se o registro inválido entrar como aceito ou a reexecução duplicar um item, o lote não passou.”
- Google Business Arquindex em BH — “Antes de migrar documentos para um repositório Alfresco, teste o mapeamento dos campos e o tratamento das exceções em um lote piloto. Confira a solução de implantação da Arquindex.” Botão candidato: Saiba mais.

Destino candidato: raiz de implantação Alfresco acima, condicionada a canonical, Open Graph/preview e CTA. Artes pendentes, diferentes por perfil: IG ficha técnica com três amostras, LinkedIn mesa de análise com reconciliação por chave, GBP estação de digitalização com fluxo Mapear → Validar → Conferir. Azul-marinho, branco, azul elétrico, logo oficial verificado e checagem em celular. Sem preço, cliente, anúncio ou pedido de aprovação antes de mídia, texto e destino finais.
