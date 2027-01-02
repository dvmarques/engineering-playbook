# Checklist de estratégia de testes e cobertura

Roteiro de adoção ou auditoria do [padrão de estratégia de testes](../standards/testing-strategy.md).

**Registro:** projeto, módulos, commit ou artefato, data, responsável, ambiente, ferramenta e versão, configuração, critérios vigentes e referências das evidências.

**Estados:** implementado (configuração e execução comprovadas), parcial, ausente, não aplicável (justificar) ou não verificado. Marcar somente com evidência suficiente; registrar estado, risco, lacuna, ação e responsável para os demais casos.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Estratégia por risco | Matriz de níveis, responsabilidades, frequência e gates | Todos |
| [ ] Requisitos e cenários | Relação entre requisito, risco, teste e resultado | Comportamentos relevantes |
| [ ] Unitários e componentes | Casos positivos, negativos, limites e asserções úteis | Conforme arquitetura |
| [ ] Integração e persistência | Fronteiras reais isoladas, transações, erros e recuperação | Quando houver integração |
| [ ] Contratos | Compatibilidade de APIs/eventos ou artefatos e consumidores | Quando houver contratos |
| [ ] E2E e smoke | Jornadas críticas e efeitos esperados | Conforme risco e interface |
| [ ] Regressão | Cenário reproduzível ou evidência alternativa justificada | Correções e refatorações |
| [ ] Cenários transversais | Autorização, concorrência, idempotência, acessibilidade ou desempenho | Conforme riscos |
| [ ] Dados e ambientes | Fixtures sintéticas, isolamento, permissões e limpeza | Todos os testes aplicáveis |
| [ ] Cobertura | Métricas, escopo, exclusões, baseline e política justificada | Quando adotada |
| [ ] Desempenho e carga | Perfil, ambiente autorizado, métricas, limites, baseline e relatório | Conforme requisitos não funcionais |
| [ ] Mutation testing | Escopo, operadores, resultados e triagem de sobreviventes | Quando benefício justificar custo |
| [ ] Instabilidade | Falhas preservadas, diagnóstico, quarentena controlada e prazo | Quando houver instabilidade |
| [ ] Execução e CI | Comandos, commit, suítes esperadas e resultados completos | Controles automatizados |
| [ ] Evidências e exceções | Relatórios, limitações, decisões aprovadas e responsáveis | Todos |
| [ ] Segurança operacional | Autorização e limites de efeitos externos; sem dados privados em artefatos | Quando houver efeitos externos |

## Modelo de catálogo de cenários

Preencher por cenário com identificador estável. Os registros abaixo são fictícios e exemplificam o planejamento, não uma execução.

| ID | Risco / requisito | Nível | Cenário e resultado esperado | Frequência |
| --- | --- | --- | --- | --- |
| RES-01 | Intervalos sobrepostos | Unitário | Detectar conflito em intervalos válidos sobrepostos | PR |
| RES-02 | Reserva duplicada | Integração | Operações concorrentes não criam duas reservas incompatíveis | PR relevante |
| RES-03 | Contrato de erro | Contrato | Resposta de conflito respeita o contrato público | Mudança de contrato |
| RES-04 | Comunicação ao usuário | E2E | Conflito exibido, sem reserva duplicada | Suíte crítica |

Associar a cada registro responsável, criticidade, automação existente, ambiente autorizado, dados, precondições e limpeza quando aplicável. Registrar execução separadamente: identificador da execução, SHA/artefato, versão do ambiente, casos esperados/executados, resultado, tentativa inicial e retries, referência do relatório e pendências. Não preencher como aprovado sem executar.

Voltar ao [catálogo de checklists](README.md).
