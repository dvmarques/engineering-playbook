# Checklist de segurança de software

Roteiro de adoção e auditoria do [padrão de segurança de software](../standards/software-security.md).

**Registro:** escopo, commit ou artefato, data, responsável, ferramenta e versão, configuração, fontes de dados, política, estado técnico e referência das evidências redigidas.

**Estados:** implementado (configuração e execução verificadas), parcial, ausente, não aplicável (justificar) ou não verificado. Marcar somente com evidência suficiente; registrar lacunas, risco, ação, responsável e prazo.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Escopo e ferramentas | Inventário de módulos, linguagens, dependências, artefatos e versões | Todos |
| [ ] SAST | Regras, cobertura, resultados e triagem contextual | Código compatível |
| [ ] SCA | Identidade de componentes, versões e advisories | Dependências e artefatos |
| [ ] Segredos | Cobertura de commits/histórico conforme política, relatórios redigidos | Repositórios e artefatos pertinentes |
| [ ] Segurança móvel | Variante e artefato, regras e limites da inspeção estática | Aplicações móveis |
| [ ] IaC | Escopo, módulos e valores resolvidos, políticas e relatório | Quando houver infraestrutura declarativa |
| [ ] DAST | Autorização, escopo, ambiente, cobertura e evidências | Aplicações em execução, conforme risco |
| [ ] Atualização de bases | Origem, data, versão/snapshot, integridade e tolerância | Scanners dependentes de bases |
| [ ] PR e varredura completa | Frequência, escopo, SHA e controles de completude | Controles automatizados |
| [ ] Priorização | Severidade, exposição, risco, responsável e prazo | Achados aplicáveis |
| [ ] Falsos positivos e exceções | Evidência, escopo específico, aprovador, validade e revisão | Quando houver |
| [ ] Baseline | Referência completa, identidade dos achados e comparabilidade | Quando adotada |
| [ ] Gate | Testes de achado, violação, execução limpa e falha técnica | Controles adotados |
| [ ] Correção e revalidação | Alteração, testes, análise posterior e decisão de risco | Quando houver remediação |
| [ ] Resposta a exposição | Procedimento de revogação/rotação e comunicação sem valor do segredo | Quando houver risco de credenciais |
| [ ] Segurança operacional | Isolamento, permissões mínimas, acesso e retenção de relatórios | Todos |
| [ ] Consolidação | Inventário esperado, completude, histórico e publicação autorizada | Análise de múltiplos módulos |

## Modelo de registro de achado

Registrar: identificador estável, fonte e regra, localização ou componente/versão/ocorrência, advisory e aliases quando aplicáveis, severidade original, exposição, prioridade contextual, classificação, evidência redigida, estado, responsável, prazo, decisão e referência à revalidação. Para exceções, acrescentar justificativa, risco residual, aprovador, validade e condição de reavaliação. Não registrar valores de credenciais.

Exemplo fictício: uma dependência de biblioteca em um módulo de relatórios recebe alerta de associação incorreta de produto. Investigar identidade, versão e advisory; registrar evidência de não aplicabilidade e, se necessário, supressão específica aprovada. Não declarar resolução até revalidar.

Voltar ao [catálogo de checklists](README.md).
