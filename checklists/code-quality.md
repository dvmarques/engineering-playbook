# Checklist de qualidade de código

Roteiro para adoção ou auditoria do [padrão de qualidade de código](../standards/code-quality.md). Preencher por projeto, módulo ou conjunto coerente de módulos.

**Registro:** projeto e escopo, commit, data, responsável, ferramenta e versão, configuração, política adotada e referências das evidências.

**Estados:** implementado (configuração e execução verificadas), parcial, ausente, não aplicável (justificar) ou não verificado. Marcar um item somente com evidência suficiente; em auditorias, registrar o estado e as pendências mesmo quando o item não estiver atendido.

| Controle | Evidência a registrar | Aplicabilidade |
| --- | --- | --- |
| [ ] Formatação e lint | Configuração versionada, comando e resultado | Conforme linguagem |
| [ ] Tipagem e build | Execução bem-sucedida no commit analisado | Quando aplicável |
| [ ] Análise estática de qualidade | Regras, versão, relatório e escopo | Conforme risco e tecnologia |
| [ ] Análise de uso | Inventário de entradas e candidatos a código morto/dependências | Quando existir ferramenta adequada |
| [ ] Pontos cegos revisados | Entradas dinâmicas, consumidores, APIs, variantes e perfis | Conforme arquitetura |
| [ ] Triagem e exceções | Classificação, justificativa, evidência, responsável e prazo | Quando houver achados |
| [ ] Baseline confiável | Commit, configuração, escopo e achados identificáveis | Quando adotada |
| [ ] Gate proporcional | Política, exemplo de regressão bloqueada e tratamento de falha técnica | Quando adotado |
| [ ] Reprodutibilidade | Comando local, versões e resultado CI associado ao SHA | Controles automatizados |
| [ ] Remoção segura | Diff, revisão de contratos, testes e validação antes/depois | Quando houver remoção |
| [ ] Relatórios e acompanhamento | Referências, responsáveis, dívida e plano de revisão | Quando houver análises |

## Resumo da avaliação

Registrar em tabela ou no sistema de acompanhamento: controle, estado, evidência, lacuna, risco, ação, responsável e data de revisão. Não considerar uma execução incompleta como sucesso; não usar a contagem de itens marcados como medida isolada de qualidade.

Voltar ao [catálogo de checklists](README.md).
