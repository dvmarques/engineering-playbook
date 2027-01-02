# Governança Git e fluxo de branches

**Nível:** recomendado para escolha do modelo; obrigatório para os controles comuns definidos neste padrão quando adotado.

**Aplicabilidade:** projetos versionados em Git, independentemente da linguagem, hospedagem ou infraestrutura.

**Maturidade:** padrão documentado; os exemplos são ilustrativos, não evidência de configuração de um ambiente real.

## Objetivo

Manter mudanças rastreáveis, reduzir o risco de integração e preservar a relação entre código revisado, versões publicadas e correções. A estratégia de branches deve ser proporcional ao ciclo de entrega, não à quantidade de ferramentas ou de pessoas.

## Escolha do modelo

| Critério | GitHub Flow | GitFlow |
| --- | --- | --- |
| Branches permanentes | main | main e develop |
| Integração cotidiana | main | develop |
| Entrega contínua ou documentação | Preferencial | Geralmente desnecessário |
| Ciclo de estabilização separado | Possível por tags ou branches temporárias | Previsto no modelo |
| Correções urgentes em produção enquanto há mudanças não publicadas | Partir da versão afetada, quando necessário | hotfix a partir da linha estável |
| Custo de manutenção | Menor | Maior: sincronização entre linhas |

```mermaid
flowchart TD
    A["Avaliar ciclo de entrega"] --> B{"É necessário manter desenvolvimento e versão estável em linhas distintas?"}
    B -->|Não| C["GitHub Flow"]
    B -->|Sim| D["GitFlow"]
    C --> E["Registrar modelo e controles"]
    D --> E
```

GitFlow não é obrigatório para projetos com releases versionadas: uma biblioteca ou ferramenta pode publicar versões por tags usando GitHub Flow. A existência de ambientes de teste e produção, isoladamente, também não exige develop. Para múltiplas versões suportadas, podem ser necessárias branches de manutenção adicionais, documentadas como extensão do modelo.

## Controles comuns

- Registrar o modelo adotado, a branch padrão, a linha estável, os prefixos, as estratégias de merge e as exceções.
- Preferir `main` em novos projetos. Aceitar `master` como nome equivalente da linha estável em projetos existentes; não manter ambas sem uma razão explícita.
- Vincular alterações a issues ou registros equivalentes. Definir objetivo, escopo, responsável, classificação e critérios de aceite; manter PRs e evidências rastreáveis.
- Criar branches temporárias com nomes em inglês, por exemplo `feature/42-search-filter`, `fix/43-null-value`, `docs/44-user-guide`, `chore/45-update-tools` e `ci/46-build-check`. Adotar convenção consistente.
- Integrar por pull request (PR) ou mecanismo equivalente, com revisão e verificações compatíveis com o risco. Não aprovar a própria alteração como se fosse revisão independente.
- Proteger branches permanentes contra exclusão, force push e integração sem os controles acordados. Configurar permissões mínimas, revisão e verificações obrigatórias quando suportadas pela plataforma.
- Exigir resolução de conflitos e revalidação após alterações relevantes na base ou no conteúdo revisado. Não enfraquecer um gate para obter aprovação.
- Manter histórico de versões por tags imutáveis por convenção e, quando aplicável, artefatos vinculados ao commit publicado. Usar SemVer quando o projeto expõe contrato de compatibilidade.
- Não publicar nem implantar automaticamente apenas porque uma branch foi integrada, salvo política de entrega explicitamente aprovada.
- Excluir branches temporárias após confirmar que seus commits necessários estão preservados em uma linha permanente ou referência durável e que a propagação pendente pode ser feita a partir dela. Se houver destinos que dependam diretamente da branch temporária, mantê-la até concluir a integração em todos eles; não habilitar exclusão automática incompatível com esse fluxo. Preservar tags, commits e evidências.

## Modelo A — GitHub Flow

A branch main é a linha de integração e deve permanecer em condição de publicação. Uma versão já publicada é identificada pela tag e pelos artefatos correspondentes, não necessariamente pelo HEAD atual de main.

```mermaid
gitGraph
    commit id: "Base" tag: "v1.0.0"
    branch docs/42
    checkout docs/42
    commit id: "Alteracao revisada"
    checkout main
    merge docs/42 type: NORMAL
    commit id: "Validacao da versao" tag: "v1.1.0"
    branch fix/43
    checkout fix/43
    commit id: "Correcao"
    checkout main
    merge fix/43 type: NORMAL tag: "v1.1.1"
```

O diagrama representa o fluxo lógico de integração; o símbolo de merge do Mermaid não prescreve a topologia real de um squash merge. As tags ilustram versões aprovadas, não uma publicação automática a cada PR.

| Branch | Origem | Destino | Integração preferencial |
| --- | --- | --- | --- |
| main | Permanente | Linha de integração | PR validada |
| feature/* | main | main | Squash merge |
| fix/* | main | main | Squash merge |
| docs/*, chore/*, ci/* | main | main | Squash merge |

Se main contém mudanças ainda não entregues e uma correção precisa atingir exclusivamente uma versão antiga, criar branch de manutenção a partir da tag afetada. Validar e publicar o patch nessa linha conforme a política do projeto; propagar a correção por PR para main e demais versões afetadas. Não levar inadvertidamente alterações não publicadas para produção.

## Modelo B — GitFlow

A branch main (ou master) representa a linha estável; develop concentra a evolução destinada ao próximo ciclo de entrega. Novas funcionalidades e correções ordinárias partem de develop. Correções urgentes partem da linha estável afetada.

### Desenvolvimento e release

```mermaid
gitGraph
    commit id: "Base estavel" tag: "v1.0.0"
    branch develop
    checkout develop
    commit id: "Preparacao"
    branch feature/42
    checkout feature/42
    commit id: "Funcionalidade"
    checkout develop
    merge feature/42
    branch release/1.1.0
    checkout release/1.1.0
    commit id: "Estabilizacao"
    checkout main
    merge release/1.1.0 tag: "v1.1.0"
    checkout develop
    merge main
```

Diagrama lógico; PRs comuns podem ser integradas por squash merge, enquanto a promoção de release e a sincronização devem preservar a ancestralidade.

### Hotfix de versão estável

```mermaid
gitGraph
    commit id: "Versao publicada" tag: "v1.1.0"
    branch develop
    checkout develop
    commit id: "Mudancas futuras"
    checkout main
    branch hotfix/43
    checkout hotfix/43
    commit id: "Correcao urgente"
    checkout main
    merge hotfix/43 tag: "v1.1.1"
    checkout develop
    merge main
```

| Branch | Origem | Destino | Integração preferencial |
| --- | --- | --- | --- |
| main (ou master) | Permanente | Linha estável | Merge commit de promoção |
| develop | Linha estável inicial | Desenvolvimento | PR validada |
| feature/*, fix/* | develop | develop | Squash merge |
| docs/*, chore/*, ci/* | develop | develop | Squash merge |
| release/* | develop | main; depois sincronizar main em develop | Merge commit |
| hotfix/* | main ou linha estável afetada | Linha estável; depois sincronizar em develop | Merge commit |

A branch release é opcional se não houver estabilização paralela: promover develop por PR quando todo seu conteúdo estiver aprovado para a versão. Não integrar alterações de develop ainda não aprovadas em uma release em estabilização.

### Exclusão de branches e propagação

No GitFlow descrito aqui, a promoção de release ou hotfix integra a branch temporária na linha estável por merge commit. A sincronização posterior parte da linha estável, ou de uma branch de sincronização criada a partir do commit estável correspondente. Assim, a exclusão automática da branch temporária após a primeira integração é aceitável quando todos os commits necessários estão preservados e os destinos restantes não dependem da branch original. A conclusão da atividade continua condicionada à propagação e à validação de todos os destinos aplicáveis.

Se o projeto utiliza PRs diretas da branch temporária para múltiplos destinos, deve mantê-la até a última integração ou desabilitar a exclusão automática incompatível com esse fluxo. Não excluir branches permanentes ou de manutenção ainda suportadas.

### Procedimento de release

1. Definir escopo e versão; selecionar o commit de develop aprovado para estabilização.
2. Quando necessário, criar release a partir desse commit; limitar mudanças a estabilização, ajustes de versão, documentação e correções necessárias à entrega.
3. Validar a versão candidata, incluindo testes e gates aplicáveis; obter aprovação.
4. Integrar a candidata na linha estável preservando ancestralidade. Validar o commit efetivamente integrado e garantir que corresponde ao conteúdo aprovado antes de gerar tag e artefatos.
5. Publicar somente mediante autorização ou política de entrega aprovada.
6. Sincronizar a linha estável em develop por PR com merge commit, preservando correções de release. Resolver conflitos e validar novamente; não sobrescrever desenvolvimento posterior.
7. Encerrar a release apenas após confirmar a sincronização e registrar evidências.

### Procedimento de hotfix

1. Identificar a versão afetada e confirmar que a base da correção representa essa versão. Se main não coincide com a versão afetada, partir da tag ou branch de manutenção apropriada.
2. Criar hotfix com escopo mínimo, teste de regressão e verificações de segurança e qualidade aplicáveis.
3. Revisar e integrar na linha estável apropriada; validar e publicar a versão de correção conforme a política.
4. Propagar a correção para develop e para releases em estabilização ou linhas suportadas afetadas. Usar merge commit quando a ancestralidade puder ser preservada sem incorporar mudanças incompatíveis; em linhas divergentes, aplicar a correção seletivamente por PR e registrar a relação com o commit original.
5. Confirmar a presença do fix em todos os destinos aplicáveis e revalidar. Não mesclar develop inteiro na linha estável para resolver um hotfix.

## Estratégias de integração e critérios

| Tipo de PR | Verificações mínimas | Estratégia |
| --- | --- | --- |
| Alteração comum | Escopo, revisão, testes aplicáveis, gates e documentação | Squash merge preferencial |
| Promoção de release | Conteúdo candidato, compatibilidade, versão, testes e aprovação de publicação | Merge commit no GitFlow |
| Hotfix | Reprodução ou evidência do defeito, regressão, risco, aprovação e propagação | Merge commit no GitFlow |
| Sincronização de linhas | Ancestralidade, conflitos, preservação de mudanças, testes e rastreabilidade | Merge commit; aplicação seletiva justificada quando necessária |

Squash é preferencial, não obrigatório: histórico relevante, autoria ou integração entre linhas podem justificar merge commit. Rebase pode ser usado em branches temporárias sob política acordada, mas não para reescrever branches permanentes compartilhadas. Não usar squash para sincronizar linhas permanentes no GitFlow, pois perde a relação de ancestralidade e pode repetir conflitos.

## Exceções

Projetos individuais, protótipos e repositórios somente documentais podem ajustar a revisão independente à disponibilidade de revisores, sem fingir aprovação independente. Registrar a exceção, o risco, o responsável e a validação alternativa; manter revisão humana quando exigida. Projetos com entrega contínua podem adotar um fluxo baseado em trunk e mudanças pequenas sem develop. Requisitos legais e contratuais prevalecem.

## Aplicação no Engineering Playbook

Este repositório adota GitHub Flow: main como única branch permanente, branches temporárias por issue e squash merge preferencial. O fluxo local é detalhado em [CONTRIBUTING.md](../CONTRIBUTING.md).

Configuração recomendada no GitHub, a ser aplicada somente com autorização administrativa:

1. Conferir main como branch padrão; não criar develop para este repositório.
2. Configurar ruleset ou proteção para main, restringindo force push e exclusão, exigindo PR e resolução de conversas.
3. Definir revisores e aprovação conforme disponibilidade real; não ativar exigência que torne impossível a integração legítima sem prever exceção explícita.
4. Habilitar squash merge; manter outros métodos apenas se necessários ao modelo escolhido. Preferir exclusão de branches integradas conforme política autorizada.
5. Configurar verificações obrigatórias somente após os workflows existirem e produzirem checks confiáveis. Validar o comportamento com uma PR de teste.
6. Registrar a configuração efetivamente adotada e quaisquer limitações. Não confundir regra documentada com proteção ativa.

### Estado observado em 01/01/2027 (horário de Brasília)

| Configuração | Estado observado |
| --- | --- |
| Branch padrão | main |
| Squash merge | Habilitado |
| Exclusão automática de branches integradas | Habilitada |
| Proteção da main | Não configurada |
| CI e checks obrigatórios | Não configurados nesta etapa |

A configuração administrativa e a implementação de CI não fazem parte desta entrega documental. O estado observado não equivale à implementação de todos os controles recomendados.

## Validação de adoção

- [ ] Modelo, branch padrão e linhas permanentes definidos e justificados.
- [ ] Origem, destino e método de merge documentados por tipo de alteração.
- [ ] Proteções, revisores e verificações configurados conforme aplicabilidade ou exceção registrada.
- [ ] PR vinculada a issue, responsável, classificação, critérios de aceite e evidências.
- [ ] Release e hotfix simulados ou validados em ambiente autorizado, quando aplicáveis.
- [ ] Correções propagadas para todas as linhas afetadas, sem incluir mudanças futuras indevidamente.
- [ ] Versão publicada rastreável ao commit, tag e artefatos; estratégia de recuperação e rollback definida conforme a política de releases. O procedimento detalhado de rollback será tratado na [issue #10 — Gestão de releases e versionamento](https://github.com/dvmarques/engineering-playbook/issues/10); este padrão não define sua execução.

## Referências públicas

- [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [GitHub: métodos de merge](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github)
- [GitHub: proteção de branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [A successful Git branching model — Vincent Driessen](https://nvie.com/posts/a-successful-git-branching-model/)
- [Semantic Versioning](https://semver.org/)
- [Mermaid: Git graph](https://mermaid.js.org/syntax/gitgraph.html)

Voltar ao [catálogo de padrões](README.md).
