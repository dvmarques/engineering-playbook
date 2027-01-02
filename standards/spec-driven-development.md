# Desenvolvimento orientado por especificações (SDD) e decisões arquiteturais

**Nível:** recomendado para adoção do método; obrigatório para controles definidos pelo projeto quando adotados.

**Aplicabilidade:** mudanças de software, contratos, requisitos funcionais e não funcionais, arquitetura e evolução de capacidades. Adaptar profundidade à criticidade, complexidade e custo de reversão.

**Maturidade:** padrão documentado, exemplos fictícios e modelos reutilizáveis; nenhuma ferramenta de SDD instalada nem fluxo imposto a projetos consumidores.

## Objetivo

Alinhar o comportamento esperado antes da implementação, reduzir ambiguidades, orientar execução e revisão, preservar conhecimento vigente e tornar mudanças rastreáveis. Spec-Driven Development (SDD) é uma abordagem de trabalho, não um produto ou uma obrigação de gerar muitos arquivos. Pode ser adotada com Markdown, ferramentas especializadas e processos existentes, com ou sem agentes de IA.

A especificação explicita o que deve ser verdadeiro; o design descreve como a mudança pretende atingir esse resultado; tarefas organizam a implementação; testes produzem evidência; ADRs preservam razões de decisões arquiteturais significativas. Cada artefato tem finalidade distinta.

## Aplicabilidade proporcional

| Contexto | Registro preferencial |
| --- | --- |
| Correção simples, documentação ou ajuste isolado sem alteração relevante de contrato | Issue com objetivo, escopo, critérios de aceite e evidências |
| Novo comportamento, mudança de contrato ou fluxo com múltiplos cenários | Especificação verificável e proposta de mudança; design conforme necessidade |
| Mudança complexa, crítica, transversal ou de difícil reversão | SDD formal, análise de alternativas/riscos, design, cenários, plano de tarefas e validação |
| Escolha arquitetural com consequências duradouras | ADR seletivo, vinculado ao design e às especificações quando existentes |

A classificação considera impacto, segurança, privacidade, compatibilidade, dados, dependentes, complexidade, incerteza e reversibilidade; não apenas quantidade de arquivos. Um ajuste pequeno de autorização pode exigir especificação formal. Um refactor grande sem mudança de contrato pode exigir design, plano de migração e testes, sem inventar requisitos funcionais novos. Uma decisão arquitetural pode existir antes de qualquer change de implementação; ADR não substitui a especificação do comportamento nem autoriza executar a mudança.

O responsável técnico define critérios proporcionais de adoção e aprova exceções. O autor identifica escopo e riscos; responsáveis pelos contratos e consumidores relevantes revisam requisitos; revisores técnicos avaliam design, implementação e evidências. Alterações críticas exigem as aprovações de domínio apropriadas. Agentes de IA podem auxiliar, mas não presumem autorização ou simulam revisão independente.

## Artefatos e fonte canônica

| Artefato | Conteúdo canônico |
| --- | --- |
| Issue | Objetivo operacional, escopo, responsável, classificação, aceite e links |
| Proposta | Motivação, mudança pretendida, limites, capacidades afetadas e riscos iniciais |
| Especificação vigente | Comportamento acordado por capacidade, requisitos, cenários e restrições verificáveis |
| Delta de especificação | Requisitos adicionados, modificados, removidos ou renomeados pela mudança |
| Design | Abordagem técnica, alternativas, componentes afetados, migração, riscos, decisões locais e questões abertas |
| Tarefas | Trabalho verificável, dependências, testes e documentação necessários |
| ADR | Decisão arquitetural duradoura, razões, alternativas e consequências |
| PR e CI | Código e documentação alterados, revisão, resultados e limitações da validação |

Manter uma fonte canônica para cada informação. A issue pode resumir a finalidade e apontar para a change; não copiar toda a especificação. Um ADR deve ser compreensível isoladamente, mas referenciar design e requisitos em vez de reproduzi-los. Testes vinculam-se a requisitos/cenários por identificadores estáveis ou outra convenção rastreável; não duplicar todos os casos em várias ferramentas.

Distinguir especificação vigente (comportamento aprovado da versão de referência), mudança em proposta, mudança aprovada mas ainda não integrada e implementação efetivamente disponibilizada. A aprovação de uma spec não comprova implementação nem publicação. Em produtos com várias linhas suportadas, vincular a especificação à branch, tag, versão ou outra referência durável aplicável.

## Ciclo de vida de SDD

| Etapa | Resultado verificável |
| --- | --- |
| 1. Explorar e classificar | Contexto atual, problema, contratos, dependentes, risco e abordagem proporcional |
| 2. Propor | Escopo, objetivos, não objetivos, capacidades afetadas e responsável |
| 3. Especificar e desenhar | Requisitos/cenários, diferenças sobre comportamento vigente, alternativas, riscos e decisões necessárias |
| 4. Planejar e revisar | Tarefas com dependências e evidências esperadas; questões impeditivas resolvidas e aprovação de escopo |
| 5. Implementar | Código, testes e documentação coerentes com requisitos e design aprovados |
| 6. Verificar | Revisão independente quando aplicável, critérios de aceite, testes, gates e diferenças justificadas |
| 7. Consolidar e encerrar | Especificações atualizadas na linha apropriada, histórico preservado, vínculos e estado real registrados |

O ciclo permite iteração: descobertas podem exigir revisão de proposta, requisitos, design ou tarefas. Não tratar a ordem como cascata rígida nem usar implementação unilateral para alterar o contrato aprovado. Quando escopo ou comportamento mudar materialmente, registrar motivo e impacto, obter revisão apropriada e atualizar artefatos relacionados antes de concluir. Questões abertas devem ser classificadas como impeditivas ou não, com responsável e condição de resolução.

### Requisitos e cenários

Escrever requisitos observáveis, com identificadores ou títulos estáveis, condições e resultados esperados. Usar linguagem normativa consistente, por exemplo DEVE para obrigação e PODE para opção. Definir entradas, estados, saídas, erros, limites e invariantes relevantes; requisitos não funcionais devem indicar critério mensurável quando possível.

Cenários podem usar Dado/Quando/Então (Given/When/Then). Descrever comportamento verificável, inclusive falhas, concorrência, autorização, compatibilidade e estados de borda conforme risco. Não confundir cenário de aceite com detalhe de implementação ou nome de teste. Requisitos de segurança, licenças, observabilidade e operação podem ser referenciados a padrões existentes com aplicabilidade explícita.

### Design e tarefas

O design define abordagem, interfaces, fronteiras, dados, compatibilidade, migração e recuperação conforme aplicabilidade. Registrar alternativas rejeitadas relevantes, trade-offs e pontos incertos. Decisões estritamente locais à mudança podem permanecer no design. Se houver escolha de impacto arquitetural duradouro, referenciar ADR próprio.

Quebrar tarefas em entregas coerentes que incluam testes e documentação correspondentes. Definir precedências, critérios de conclusão e verificações necessárias. Uma caixa marcada exige evidência da tarefa realizada, não apenas intenção ou código escrito. A conclusão das tarefas não substitui aprovação final dos critérios de aceite da issue.

### Verificação e consolidação

- Conferir implementação versus requisitos, cenários, design e ADRs aplicáveis; preservar asserções e regressões relevantes conforme [estratégia de testes](testing-strategy.md).
- Aplicar controles de [qualidade](code-quality.md), [segurança](software-security.md), [CI/CD](ci-cd.md) e demais padrões pertinentes. Validação de formato de spec não comprova comportamento do software.
- Comparar deltas com especificações vigentes da linha de destino; resolver conflitos entre changes que alteram o mesmo requisito, evitando substituir comportamento não relacionado.
- Consolidar apenas o escopo validado e aprovado, preferencialmente na mesma integração da implementação quando o processo permitir. Se a consolidação ocorrer depois, rastrear pendência e impedir encerramento enquanto não houver consistência. Não confundir consolidação em branch candidata com comportamento já em produção.
- Preservar proposta, design, tarefas, deltas, histórico Git e referência da PR. Changes abandonadas devem ter estado e motivo registrados, sem aplicar seus deltas como comportamento vigente. Não reescrever histórico aceito para ocultar decisões anteriores.

## OpenSpec como implementação de referência

OpenSpec é uma opção para operacionalizar SDD com artefatos versionados. Os nomes e comandos abaixo refletem o fluxo spec-driven documentado publicamente; schemas, perfis, recursos e comandos podem variar com a versão instalada. Fixar versão compatível, conferir documentação e ajuda local antes de executar. Nenhum comando é obrigatório para adoção de SDD em si.

Exemplo de organização simplificada (não representa projeto real):

```text
openspec/
├── config.yaml
├── specs/
│   └── catalog/
│       └── spec.md
└── changes/
    ├── add-catalog-pagination/
    │   ├── proposal.md
    │   ├── design.md
    │   ├── specs/
    │   │   └── catalog/
    │   │       └── spec.md
    │   └── tasks.md
    └── archive/
docs/
└── adr/
    ├── README.md
    └── 0001-use-cursor-pagination.md
```

O diretório de specs consolidadas representa o comportamento acordado; a change contém os deltas e o contexto de implementação. A ferramenta pode gerar metadados adicionais. No schema spec-driven, a proposta antecede specs e design conforme as dependências do schema; tarefas dependem dos artefatos pertinentes. Não fixar uma sequência artificial quando o schema permite iteração.

| Ação | Exemplo de recurso OpenSpec |
| --- | --- |
| Inicializar em projeto autorizado | `openspec init` |
| Explorar e preparar proposta | `/opsx:explore`, `/opsx:propose` quando disponíveis |
| Inspecionar changes e progresso | `openspec list`, `openspec status --change add-catalog-pagination` |
| Validar change | `openspec validate add-catalog-pagination`; verificar opções na versão adotada |
| Implementar tarefas | `/opsx:apply` ou processo equivalente |
| Verificar implementação | Revisão de requisitos, testes e, quando habilitado, `/opsx:verify` |
| Consolidar e arquivar | `/opsx:archive` ou mecanismo de arquivamento da versão adotada, com revisão das specs resultantes |

Os comandos `/opsx:*` são recursos de integração com agentes, não comandos de shell. Perfis expandidos podem incluir criação e geração incremental de artefatos. Consultar a documentação do perfil e do schema; não presumir disponibilidade universal. O arquivamento pode emitir avisos sem impedir todas as inconsistências. Exigir por política a verificação de tarefas, requisitos, testes, aprovação e deltas antes de consolidar. Não ignorar falhas de validação para arquivar. Não arquivar mudanças apenas porque a ferramenta permite, nem consolidar mudanças abandonadas.

Exemplo de delta ilustrativo no formato OpenSpec:

```markdown
## ADDED Requirements

### Requirement: Catalog pagination
O serviço MUST retornar no máximo o limite solicitado de itens elegíveis,
em ordem determinística, com indicação de continuação quando houver mais itens.

#### Scenario: First page with remaining items
- **WHEN** a consulta solicita 20 itens e existem 35 itens elegíveis
- **THEN** o serviço retorna 20 itens e uma indicação de continuação

#### Scenario: Invalid limit
- **WHEN** o limite solicitado excede o máximo documentado
- **THEN** o serviço rejeita a consulta com erro de validação
```

Em deltas MODIFIED, preservar a definição completa do requisito alterado e seus cenários vigentes, conforme regras da ferramenta; usar REMOVED e RENAMED conforme suporte e instruções do schema. Não colocar deltas em arquivos que não serão consolidados. Validar o documento e conferir o resultado da consolidação, inclusive requisitos não alterados. O fragmento é ilustrativo, não foi executado pelo validador OpenSpec.

## ADR — decisões arquiteturais seletivas

ADR (Architecture Decision Record) documenta uma decisão significativa e sua justificativa no contexto em que foi tomada. Não é uma lista de todas as escolhas feitas durante desenvolvimento. Preferir um registro por decisão coerente, com título descritivo, identificador, status, data, responsáveis, contexto, alternativas, decisão, consequências e referências.

### Quando criar

- Decisão com impacto duradouro em fronteiras de domínio, contratos públicos, dependências entre componentes, persistência, consistência, segurança, operação ou interoperabilidade.
- Escolha transversal que deve orientar outras mudanças ou equipes, especialmente quando alternativas plausíveis têm consequências distintas.
- Decisão de difícil reversão, custo relevante, risco material ou necessidade recorrente de explicar por que uma alternativa foi escolhida.

Não exigir ADR para todo bug, mudança de versão, detalhe de função, ajuste visual ou refactor local. Se a escolha é facilmente reversível, já está definida por política vigente ou só interessa àquela change, registrar no design/issue quando útil. Um novo ADR pode ser necessário se uma exceção altera a arquitetura de forma duradoura. Não converter retrospectivamente todo design arquivado em ADR; priorizar decisões ainda vigentes e relevantes, registrando incertezas e data real de reconstrução.

### Escopo, organização e status

Manter índice pesquisável no diretório de decisões adotado, por exemplo `docs/adr/README.md`, com ID, título, status, escopo e link. Usar identificadores únicos e estáveis no escopo definido, como ADR-0001 e arquivo `0001-use-cursor-pagination.md`. Evitar IDs conflitantes quando mudanças concorrentes forem integradas. Para decisões transversais, manter registro canônico no catálogo compartilhado autorizado; projetos consumidores referenciam ID, escopo e versão/commit pertinente, sem copiar o texto. Decisões específicas de um componente permanecem no escopo local. Não centralizar indiscriminadamente.

| Status | Significado |
| --- | --- |
| Proposed | Em discussão, sem efeito normativo de decisão aceita |
| Accepted | Decisão aprovada no escopo definido; implementação pode estar pendente |
| Rejected | Alternativa ou proposta não aceita, com motivo preservado |
| Deprecated | Não recomendada para novas adoções, com situação de transição explícita |
| Superseded | Substituída por outra decisão identificada |

Separar data de proposta, decisão e mudança de status quando relevantes. Uma decisão aceita não implica rollout concluído. Ao substituir, criar novo registro com contexto atualizado, ligar os dois em ambas as direções e alterar status/índice do anterior após aprovação; preservar texto histórico da decisão original. Correções editoriais e links podem ser atualizados com rastreabilidade, sem reescrever a justificativa como se fosse contemporânea. Se houver exceção temporária, registrar escopo, responsável, validade e retorno à política vigente.

## Exemplo integrado fictício

Uma API de catálogo precisa limitar o volume de respostas sem perder a capacidade de navegar pelos resultados.

| Artefato | Exemplo |
| --- | --- |
| Issue | Introduzir paginação; preservar ordenação e limites; aceitar após testes de contrato |
| Proposta | Reduzir tamanho das respostas; não alterar critérios de elegibilidade dos itens |
| Spec/delta | Limite máximo, ordenação determinística, continuação, entrada inválida e compatibilidade |
| Design | Comparar offset e cursor, definir ordenação, formato, compatibilidade com consumidores e migração |
| ADR-0001 | Adotar cursor como contrato duradouro para coleções de grande volume; alternativas, trade-offs e consequências |
| Tarefas | Implementar contrato, testes de borda/concorrência, documentação e validação de consumidores |
| PR e verificação | Vincular issue, change, ADR e resultados; verificar contrato e regressão |
| Consolidação | Aplicar somente deltas aprovados à spec vigente; preservar change arquivada e ADR no índice |

O ADR não repete a regra de limite nem todos os cenários; remete à especificação. O design registra detalhes de implementação da paginação, e a decisão duradoura permanece consultável sem ler todas as changes históricas. Se o projeto futuramente substituir cursor por outra estratégia incompatível, revisar requisitos/compatibilidade, propor novo ADR e preservar a decisão anterior como substituída.

## Rastreabilidade, manutenção e agentes de IA

- Ligar issue, change, requisitos, ADRs, PRs, testes, CI e documentação vigente por referências estáveis. Usar o [fluxo Git](git-workflow.md) e registrar a versão efetivamente integrada. Não marcar fechamento ou aceite final antes da aprovação apropriada.
- Manter índices curtos de capacidades e ADRs, com escopo/status e links às fontes canônicas. Em projetos maiores, usar catálogo por domínio e referências transversais; não carregar toda a documentação a cada tarefa.
- Para agentes, iniciar pelas instruções e escopo autorizado, consultar specs vigentes e decisões aceitas pertinentes ao componente e contrato. Ler change ativa quando existente; consultar arquivo histórico apenas quando esclarecer uma decisão ou mudança. Não tratar propostas rejeitadas, ADRs substituídos ou exemplos como instruções vigentes.
- Quando spec, implementação e decisão aceita divergirem, registrar evidência e impacto; não escolher silenciosamente a fonte mais conveniente. Solicitar decisão ao responsável quando material, revisar o registro apropriado e manter vínculo histórico. Não expor informações privadas em prompts, commits ou exemplos.
- Validar alterações em IDs, links, status, relações entre deltas e specs, critérios de aceite e testes conforme risco. Ferramentas podem verificar estrutura; não substituem revisão de semântica, autorização e evidência. Rever decisões quando premissas mudarem, não por calendário indiscriminado.

## Alternativas e exceções

Markdown simples, documentos versionados ou ferramentas como OpenSpec e Spec Kit podem suportar SDD. Usar método leve quando suficiente; não impor ferramenta, quantidade fixa de artefatos, aprovação de arquitetura para toda change ou uma única estrutura global. Documentar exceções, riscos, responsável, decisão e validação. Em emergências, admitir fluxo acelerado autorizado com registro mínimo do comportamento, risco, testes e recuperação; consolidar documentos e decisões pertinentes após a estabilização. Nenhum método autoriza deploy ou alteração de outros projetos automaticamente.

## Validação

Utilizar o [checklist de SDD e ADR](../checklists/spec-driven-development.md), o [modelo de especificação](../templates/specification.md) e o [modelo de ADR](../templates/architecture-decision-record.md). Verificar exemplo de mudança simples, requisitos modificados, conflito de changes, divergência de implementação, decisão substituída, change abandonada e consulta por agente. Validar ferramentas específicas em projeto isolado autorizado antes de implantação; este padrão não executa OpenSpec nem altera esquemas existentes.

## Referências públicas

- [OpenSpec: introdução e fluxo](https://github.com/Fission-AI/OpenSpec/blob/main/docs/getting-started.md) — organização e perfis.
- [OpenSpec: conceitos](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md) — specs, deltas, schemas e archive.
- [OpenSpec: workflows](https://github.com/Fission-AI/OpenSpec/blob/main/docs/workflows.md) — iteração, verificação e consolidação.
- [OpenSpec: CLI](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md) — comandos e validação; confirmar versão instalada.
- [GitHub Spec Kit](https://github.com/github/spec-kit) — alternativa de implementação de SDD.
- [Michael Nygard: Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — registro leve de decisões arquiteturais.
- [ADR Templates](https://adr.github.io/adr-templates/) — alternativas de estrutura e status.
- [MADR](https://adr.github.io/madr/) — registro de alternativas, decisão e justificativa.

Voltar ao [catálogo de padrões](README.md).
