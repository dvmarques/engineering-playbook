# Checklist de CI/CD e quality gates

Roteiro de adoção e auditoria do [padrão de CI/CD](../standards/ci-cd.md).

**Registro:** projeto, pipeline e versão da configuração, execução/tentativa, candidato e artefato, ambiente, data, responsável, política e evidências.

**Estados:** implementado (configuração e execução verificadas), parcial, ausente, não aplicável (justificar) ou não verificado. Registrar risco, lacuna, ação, responsável e prazo.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Gatilhos e escopo | Eventos, branches, filtros, módulos e dependentes afetados | Todos |
| [ ] Reprodutibilidade | Comandos, runtime, ferramentas, dependências e entradas identificadas | Builds e validação |
| [ ] Orquestração | Dependências, status terminal, timeouts e contrato entre executores | Conforme arquitetura |
| [ ] Gates | Política versionada, resultados por controle e tratamento de falhas técnicas | CI |
| [ ] Consolidação | Inventário esperado, relatórios íntegros, identidade e completude | Execuções agregadas |
| [ ] Baseline | Elegibilidade, comparabilidade, histórico e proteção contra concorrência | Quando adotada |
| [ ] Permissões | Identidades mínimas, segregação de publicação/deploy e revisão de pipeline | Todos |
| [ ] Código não confiável | Isolamento de PRs, cache, inputs e ausência de segredos privilegiados | Contribuições e builds |
| [ ] Artefatos | Identidade, digest, proveniência, armazenamento e integridade | Quando produzidos |
| [ ] Promoção | Artefato validado, autorização por ambiente, controle de concorrência | Entrega/deploy |
| [ ] Verificação posterior | Saúde, smoke, métricas e critérios de interrupção | Entrega/deploy |
| [ ] Recuperação | Versão anterior, estado/dados, plano autorizado e teste de rollback ou correção | Conforme risco |
| [ ] Evidências | Vínculo a SHA/artefato, histórico de tentativas, retenção e recuperação | Todos |
| [ ] Exceções | Regra, justificativa, evidência, responsável, aprovação e validade | Quando houver |

## Casos de validação

Os casos são ilustrativos; executar em ambiente controlado e autorizado antes de adotar gates e promoções.

| Caso | Resultado a verificar |
| --- | --- |
| Candidato completo e gates atendidos | Aprovação vinculada ao candidato correto |
| Achado advisory | Evidência preservada, acompanhamento e decisão conforme política |
| Violação bloqueante | Sem integração ou promoção indevida |
| Timeout, relatório ausente ou job obrigatório ignorado | Falha do controle; baseline anterior preservada |
| Relatório antigo ou SHA divergente | Resultado não elegível |
| Publicações concorrentes de baseline | Referência válida não é sobrescrita por resultado antigo |
| PR não confiável | Sem acesso a credenciais ou execução privilegiada indevida |
| Digest incorreto ou autorização ausente | Promoção impedida |
| Verificação pós-deploy falha | Interrupção, recuperação autorizada e revalidação |
| Mudança incompatível de dados | Plano de recuperação validado; rollback de binário não presumido suficiente |

Voltar ao [catálogo de checklists](README.md).
