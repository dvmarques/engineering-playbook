# Checklist de release e versionamento

Roteiro de preparação, publicação, hotfix e auditoria do [padrão de release](../standards/release-management.md).

**Registro:** versão, linha, SHA, tag, artefatos/digests, canal, data, responsável, autorização e evidências.

**Estados:** implementado (evidência verificada), parcial, ausente, não aplicável (justificar) ou não verificado. Marcar somente após verificação; registrar pendências, risco, responsável e prazo.

## Preparação e publicação

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Escopo e versão | Mudanças rastreáveis, incremento justificado e contrato definido | Todas |
| [ ] Compatibilidade | APIs, comportamento, dependências, plataformas, consumidores e migrações | Conforme contrato |
| [ ] Changelog e notas | Versão, escopo, instruções e revisão de confidencialidade | Todas |
| [ ] Linha de origem | Candidato, versão afetada e fluxo Git apropriado | Todas |
| [ ] Integração | PR aprovada, SHA final identificado, ancestralidade quando exigida | Quando houver |
| [ ] Gates | Build, testes e análises completas vinculadas ao candidato final | Todas |
| [ ] Artefatos | Versões, digests, proveniência, SBOM e avisos conforme aplicabilidade | Distribuição |
| [ ] Recuperação | Referência anterior, impactos em dados/contratos e plano autorizado | Conforme risco |
| [ ] Identidade de publicação | Tag, versão e destino livres de colisões ou retomada idempotente comprovada | Todas |
| [ ] Autorização | Aprovador, versão, SHA, artefatos e canal registrados | Todas |
| [ ] Publicação verificada | Tag correta, artefatos e notas acessíveis, resultado por destino | Todas |
| [ ] Deploy | Autorização própria, promoção e verificação posterior | Quando aplicável |
| [ ] Propagação | PRs/commits, conflitos resolvidos e validação das linhas afetadas | Quando aplicável |
| [ ] Encerramento | Evidências duráveis, estado real, pendências e comunicação | Todas |

## Casos de validação

| Caso | Resultado esperado |
| --- | --- |
| Mudança incompatível em contrato estável | Incremento major e instrução de migração |
| Gate de commit anterior | Não aprova candidato diferente |
| Tag existente com SHA divergente | Bloquear; não mover tag |
| Artefato de digest divergente | Bloquear publicação/promoção |
| Publicação sem autorização | Não executar |
| Publicação parcial | Registrar estado por canal, retomar apenas conteúdo idêntico autorizado ou definir recuperação |
| Hotfix de versão anterior | Base afetada, patch compatível e propagação seletiva |
| Rollback com schema incompatível | Avaliar recuperação de dados e correção adiante |
| Linha de destino sem correção | Manter atividade pendente e concluir propagação |
| Informação privada nas notas | Bloquear divulgação e corrigir antes de publicar |

Voltar ao [catálogo de checklists](README.md).
