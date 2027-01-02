# Checklist de gestão e atualização de dependências

Roteiro para adoção, revisão de upgrades ou auditoria do [padrão de gestão de dependências](../standards/dependency-management.md).

**Registro:** projeto, escopo, commit, artefato, data, responsável, ferramenta/versão, política e evidências.

**Estados:** implementado (configuração e execução verificadas), parcial, ausente, não aplicável (justificar) ou não verificado. Registrar risco, lacuna, ação, responsável e prazo.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Política de versões | Preferência por estável mais recente compatível, suporte e exceções | Todos |
| [ ] Inventário | Dependências diretas/transitivas, escopos, origem e versões resolvidas | Dependências |
| [ ] Compatibilidade | Matriz de runtime/framework/plugins, notas de release e consumidores | Upgrade |
| [ ] Reprodutibilidade | Manifestos, lockfiles ou controles equivalentes, gerenciador e build limpo | Todos |
| [ ] Supply chain | Fontes autorizadas, integridade, permissões e scripts avaliados | Resolução/build |
| [ ] Transitivas e overrides | Grafo antes/depois, motivo, evidência e validade | Quando aplicável |
| [ ] Agrupamento | Conjunto coerente, escopo e integração atômica quando necessária | Upgrades relacionados |
| [ ] Automação | Configuração validada, cadência, limite de PRs, responsáveis e gates | Quando adotada |
| [ ] Idade mínima de release | Regra aprovada, cobertura de timestamps e transitivas, comportamento de updates de segurança e exceções | Quando adotada |
| [ ] Testes | Build, testes, variantes, contratos e regressões pertinentes | Upgrade |
| [ ] Segurança | SCA e demais controles, ocorrência resolvida e exceções | Conforme risco |
| [ ] Licenças | Inventário/SBOM, termos e avisos atualizados | Conforme escopo |
| [ ] Artefato | Conteúdo efetivamente resolvido e distribuído verificado | Build/release |
| [ ] Rollback | Referência anterior, compatibilidade e plano de recuperação | Conforme risco |
| [ ] Exceções | Restrição, justificativa, responsável, prazo e aprovação | Quando houver |
| [ ] Acompanhamento | Pendências, EOL, alertas, PRs obsoletas e próxima revisão | Todos |

## Modelo de registro de atualização

Registrar componente, ecossistema, origem, versão anterior declarada/resolvida, versão candidata e efetivamente resolvida, data e fonte da avaliação, motivo, dependências relacionadas, mudanças de contrato, impacto de segurança e licença, referência da issue/PR, commit/artefato, testes e gates, plano de rollback, exceções e decisão. Não incluir informações privadas em registros públicos.

## Casos ilustrativos

| Caso | Resultado a verificar |
| --- | --- |
| Major estável compatível | Seleção fundamentada, migração quando necessária e validação completa |
| Major bloqueada por runtime incompatível | Exceção temporária, evidência e plano de atualização |
| Vulnerabilidade transitiva | Caminho identificado, correção compatível e ausência da ocorrência no artefato revalidado |
| Grupo de dependências acopladas | Versões alinhadas, integração conjunta e testes de consumidores |
| Lockfile inconsistente | Falha de resolução congelada; não aprovar build |
| Release recente em atualização rotineira | Aguarda idade mínima definida; versão elegível não depende apenas da cadência |
| Correção de segurança recém-publicada | Fluxo prioritário; verificar bloqueios do gerenciador e tratar exceções autorizadas |
| Timestamp ausente | Comportamento verificado conforme política; não presumir idade mínima comprovada |
| PR automática com teste falho | Bloqueio de integração, investigação e evidência preservada |
| Regressão após integração | Reversão ou correção autorizada, validação e avaliação de segurança |

Voltar ao [catálogo de checklists](README.md).
