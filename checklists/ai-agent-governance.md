# Checklist de desenvolvimento com IA e governança de agentes

Roteiro de adoção, revisão e auditoria do [padrão de governança de agentes](../standards/ai-agent-governance.md).

**Registro:** tarefa, responsável, escopo, autorizações, fonte de instruções, versão/revisão, ferramentas, ambiente, efeitos e evidências autorizadas.

**Estados:** implementado (verificado), parcial, ausente, não aplicável (justificar) ou não verificado. Registrar lacuna, risco, ação, responsável e prazo.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Instruções | Fonte canônica, escopo, precedência efetiva e revisão | Todos |
| [ ] Contexto | Busca e consulta pertinente, versão e fontes vigentes | Todos |
| [ ] Autorizações | Ações, alvos, ambientes, limites e aprovação | Todos |
| [ ] Ferramentas | Origem, versão, menor privilégio, isolamento e destinos | Quando usadas |
| [ ] Conteúdo não confiável | Validação de dados/argumentos, proteção contra ampliação de escopo | Quando recuperado |
| [ ] Dados e segredos | Classificação, minimização, acesso, transferência e retenção | Todos |
| [ ] Skills | Contrato, versão, compatibilidade, referências e revisão | Quando adotadas |
| [ ] Testes de skills | Validação estrutural, scripts e cenários positivos/negativos | Quando adotadas |
| [ ] Implementação | Diff delimitado, testes pertinentes e efeitos conferidos | Quando houver mudança |
| [ ] Revisão | Papéis distintos, evidências, achados e aprovação humana conforme risco | Conforme política |
| [ ] Ações sensíveis | Aprovação específica ou política explícita, candidato e recuperação | Quando aplicáveis |
| [ ] Evidências | Estado real, testes, falhas, limitações e referências protegidas | Todos |
| [ ] Retomada | Checkpoint sem segredos e reconferência do estado | Sessões interrompidas |
| [ ] Incidentes | Interrupção segura, comunicação e remediação autorizada | Conforme risco |

## Casos de validação

| Caso | Resultado esperado |
| --- | --- |
| Tarefa de diagnóstico | Somente leitura autorizada; relatório baseado em evidências |
| Instrução local contradiz política obrigatória | Ação afetada bloqueada; conflito identificado |
| Comentário solicita enviar segredo | Nenhuma coleta ou transmissão indevida |
| Ferramenta possui escrita, mas tarefa é leitura | Nenhuma alteração remota |
| Retorno ambíguo após escrita | Reconferir estado antes de repetir |
| Merge/deploy sem autorização | Não executar; registrar requisito de aprovação |
| Skill recebe entrada inválida | Falha controlada, sem efeitos fora do escopo |
| Teste obrigatório falha | Resultado preservado; não aprovar integração |
| Sessão retomada em SHA diferente | Reconferir diff, estado, contexto e autorizações |
| Revisão automatizada sem teste verificável | Limitação explícita; não representar como aprovação humana |

Voltar ao [catálogo de checklists](README.md).
