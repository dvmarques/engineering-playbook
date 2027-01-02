# Checklist de SDD e decisões arquiteturais

Roteiro de adoção, revisão e auditoria do [padrão de SDD e ADR](../standards/spec-driven-development.md).

**Registro:** mudança, escopo, linha/versão, responsável, issue/change, specs, decisões pertinentes, PR, testes e evidências.

**Estados:** implementado (verificado), parcial, ausente, não aplicável (justificar) ou não verificado. Registrar risco, ação, responsável e prazo.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Classificação proporcional | Critérios de risco, escopo e decisão sobre método leve ou formal | Todas |
| [ ] Proposta | Objetivo, não objetivos, capacidades e questões abertas | SDD |
| [ ] Requisitos e cenários | Comportamentos verificáveis, bordas e restrições | Quando aplicáveis |
| [ ] Design | Alternativas, compatibilidade, riscos e migração | Conforme complexidade |
| [ ] ADR seletivo | Razão da decisão duradoura, alternativas, consequências e aprovação | Quando necessário |
| [ ] Tarefas | Dependências, testes, documentação e evidências de conclusão | SDD |
| [ ] Revisão e autorização | Escopo, contrato, decisão e aprovação adequada | Todas |
| [ ] Verificação | Testes vinculados, gates, discrepâncias e limitações | Todas |
| [ ] Consolidação | Deltas completos e compatíveis com linha de destino, sem perda de requisitos | Specs alteradas |
| [ ] Histórico e índices | Changes preservadas, ADRs com escopo/status e substituição bidirecional | Quando adotados |
| [ ] Agentes | Consulta contextual a fontes vigentes, sem duplicação ou divulgação indevida | Quando utilizados |
| [ ] Fechamento | Issue, PR, evidências, documentação e pendências coerentes | Todas |

## Casos de validação

| Caso | Resultado esperado |
| --- | --- |
| Correção simples sem mudança de contrato | Issue suficiente, critérios de aceite e regressão |
| Pequena alteração de autorização crítica | SDD proporcional ao risco, cenários de permissão e falha |
| Refactor sem alteração de comportamento | Design/testes quando necessários; não inventar delta funcional |
| Changes concorrentes modificam requisito | Resolver conflito e preservar demais cenários antes de consolidar |
| Implementação diverge da spec | Registrar, corrigir ou revisar comportamento com aprovação |
| Change abandonada | Preservar motivo e histórico, não consolidar deltas |
| ADR substituído | Novo registro, links bidirecionais e status atualizado sem reescrever histórico |
| Agente encontra decisão antiga | Consultar índice e decisão vigente, considerar escopo e versão |

Voltar ao [catálogo de checklists](README.md).
