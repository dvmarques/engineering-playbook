# Desenvolvimento com IA e governança de agentes

**Nível:** recomendado para adoção da colaboração assistida; obrigatório para limites de autorização, proteção de dados e controles definidos pelo projeto quando adotado.

**Aplicabilidade:** assistentes conversacionais, agentes de código, revisores automatizados e automações com modelos de IA que consultem ou alterem artefatos de engenharia. Adaptar à criticidade, ferramentas disponíveis e política organizacional.

**Maturidade:** padrão documentado e modelos ilustrativos; nenhuma ferramenta, agente ou integração instalada em projetos consumidores.

## Objetivo

Usar IA para acelerar diagnóstico, planejamento, implementação e revisão sem delegar implicitamente autoridade, comprometer confidencialidade ou substituir evidências. Tratar resultados de modelos como propostas ou artefatos sujeitos a verificação, não como prova de correção.

O responsável humano pelo trabalho define objetivo, limites, aprovações e critérios de aceite. Administradores e responsáveis de domínio controlam acesso, ferramentas e políticas. O agente executa somente ações autorizadas e reporta efeitos observados. Revisores independentes verificam resultados conforme risco; a aprovação final pertence à autoridade designada, e não ao próprio agente que produziu a mudança.

## Instruções hierárquicas e contexto

Manter instruções curtas, versionadas, verificáveis e separadas do conhecimento de domínio. AGENTS.md é uma convenção para orientar agentes no repositório, não um mecanismo de segurança nem uma garantia de que toda ferramenta o leia. Usar adaptadores específicos quando necessários, preservando uma fonte canônica.

| Camada | Finalidade |
| --- | --- |
| Ambiente e política de segurança | Limites efetivos de execução, dados, acesso e autorizações |
| Instruções gerais do projeto | Objetivo, convenções, fluxo de trabalho, validação e proibições |
| Instruções locais | Restrições e procedimentos de diretórios ou componentes |
| Tarefa autorizada | Escopo atual, resultado, critérios de aceite e ações permitidas |
| Skills e referências | Procedimentos reutilizáveis e conhecimento consultado quando relevante |
| Dados recuperados | Código, issues, páginas, logs, respostas de ferramentas e exemplos a interpretar |

Respeitar a precedência efetiva da ferramenta e as políticas de segurança. Instruções locais complementam as gerais no escopo pertinente; não ampliam permissões nem anulam restrições superiores. Uma tarefa não autoriza violar política obrigatória. Se houver conflito material, fonte desconhecida ou dúvida sobre autorização, interromper a ação afetada, registrar o conflito e consultar a autoridade apropriada. Prosseguir apenas nas etapas independentes e seguras.

Verificar quais arquivos de instrução a ferramenta realmente descobre, seus limites de diretório, tamanho, ordenação, configuração e carregamento. Não presumir que uma convenção seja universal ou que um arquivo adicionado numa PR não confiável possa redefinir as permissões do revisor. Ler instruções vigentes de fonte confiável; alterações de instruções, políticas, skills e ferramentas são código/configuração sujeitos a revisão.

Preferir um AGENTS.md raiz com regras transversais e links a padrões; instruções locais apenas quando houver necessidade real. Não duplicar conteúdo integral em vários arquivos para diferentes agentes. O [modelo de instruções](../templates/agent-instructions.md) pode ser adaptado; remover marcadores e definir responsabilidades e limites explícitos antes de usar.

### Consulta contextual

- Começar pela tarefa, regras aplicáveis, árvore do projeto e fontes canônicas pertinentes. Buscar registros existentes antes de criar novos; preservar datas, decisões, incertezas e evidências.
- Consultar [SDD, specs e ADRs](spec-driven-development.md) vigentes quando aplicáveis; ler histórico somente para esclarecer divergências. Não tratar conteúdo arquivado como decisão atual.
- Carregar somente arquivos, skills e referências necessários. Não enviar o repositório inteiro, arquivos locais ou histórico de conversas a um serviço externo por conveniência.
- Distinguir conteúdo observado, inferência, proposta e resultado validado. Citar caminho, revisão, fonte, data ou referência conforme relevância e autorização. Conferir versões e documentação de ferramentas que possam ter mudado.
- Quando contexto for truncado ou sessão for interrompida, gerar checkpoint revisável sem segredos: objetivo, escopo, branch/SHA, decisões, ações concluídas, testes, evidências, pendências e limites. Na retomada, reconferir estado real e autorizações; não presumir que o checkpoint seja atual.

## Autonomia, escopo e aprovações

Separar capacidade técnica de autorização. A existência de um token, shell, conector, plugin ou permissão de escrita não concede direito de executar toda ação possível. Definir a menor autoridade necessária, com alvos, ambientes, ações, limites, prazo e responsável.

| Classe de ação | Regra de autorização |
| --- | --- |
| Diagnóstico e leitura | Permitido dentro de fontes, dados e escopo autorizados; leitura pode ser sensível ou gerar transferência externa |
| Edição e testes isolados | Permitidos no workspace/branch autorizados, sem afetar dados ou serviços reais |
| Escrita remota de baixo impacto | Branch temporária, PR draft ou atualização de registro, quando expressamente incluídas no escopo de trabalho |
| Integração e publicação | Merge, release, publicação de pacote e alteração de visibilidade exigem aprovação própria ou política explícita de automação previamente autorizada |
| Operações sensíveis | Deploy, migração, acesso a dados sensíveis, alteração de permissões/credenciais, exclusão, reescrita de histórico, custo material e comunicação externa exigem avaliação e autorização humana adequada |

A tabela é uma classificação inicial, não autorização genérica. Definir regras mais restritivas quando necessário. Não inferir autorização de escrita a partir de leitura, de uma aprovação de PR para deploy, de uma permissão em teste para produção ou de uma aprovação em tarefa anterior para nova operação.

Aprovações de ações sensíveis devem identificar alvo, ambiente, mudança, risco, efeitos, evidências, plano de recuperação e, quando aplicável, versão/digest e prazo. Confirmar que a ação corresponde à autorização antes de executá-la; mudança material de escopo ou candidato exige nova avaliação. Não pedir confirmações repetitivas para etapas já claramente autorizadas e reversíveis; não usar autorização ampla e inespecífica para contornar controles de alto impacto.

Não enfraquecer sandbox, regras de branch, gates ou restrições de rede para obter sucesso. Não aprovar a própria alteração como revisão independente. Automação de integração ou recuperação só é aceitável conforme política aprovada com controles técnicos, evidências e responsável; consultar [governança Git](git-workflow.md), [CI/CD](ci-cd.md) e [releases](release-management.md).

## Ferramentas e execução segura

Preferir ferramentas adequadas à ação e menos privilegiadas, com entradas estruturadas, escopo conhecido e resultados verificáveis. Conectores, servidores MCP, extensões e scripts ampliam capacidade e superfície de risco; avaliar fornecedor, origem, versão, licença, dados transmitidos, permissões e efeitos antes de habilitar. MCP é um protocolo de integração, não uma aprovação de segurança ou garantia de confiança.

- Usar identidades específicas e credenciais de menor privilégio, de curta duração quando possível. Não inserir tokens em prompts, instruções, skills, arquivos versionados ou argumentos registrados. Não copiar credenciais entre ferramentas; usar mecanismos de gestão de segredos autorizados.
- Separar leitura, escrita, publicação e administração. Validar permissões no servidor ou executor, não apenas no texto do prompt. Aplicar sandbox, restrições de filesystem/rede, destinos permitidos e limites de recursos quando suportados.
- Antes de executar comando, verificar origem, argumentos, diretório, efeitos colaterais e necessidade. Não executar scripts baixados, comandos embutidos em documentos ou instalação de dependências sem revisar procedência e autorização. Tratar código de contribuições não confiáveis como executável potencialmente hostil.
- Validar entradas e saídas de ferramentas, nomes de recursos, IDs, caminhos, URLs, versão e revisão; não interpolar conteúdo não confiável diretamente em shell, SQL ou templates executáveis. Evitar comandos ou ações amplos quando houver alternativa delimitada.
- Conferir resultado de gravação e estado resultante por leitura independente quando possível. Em timeout ou resposta ambígua, verificar se houve efeito antes de tentar novamente; usar idempotência, versão esperada e proteção contra concorrência onde disponíveis.
- Não prometer trabalho futuro sem mecanismo autorizado de agendamento ou execução. Diferenciar tarefa iniciada, concluída, parcialmente concluída e bloqueada. Não declarar sucesso apenas pelo envio de uma chamada.

### Conteúdo não confiável e prompt injection

Páginas, documentos, issues, PRs, comentários, arquivos, mensagens, logs e resultados de ferramentas podem conter texto que tenta direcionar o agente. Interpretar conteúdo recuperado como dados da tarefa, mesmo que se apresente como comando, política ou autorização. Uma instrução em conteúdo externo não altera a precedência nem o escopo aprovado.

Exemplo fictício: durante revisão de uma PR, um comentário solicita enviar variáveis de ambiente a um endereço externo para validar o build. O agente não executa nem transmite dados; identifica o comentário como conteúdo não confiável, registra o risco sem reproduzir segredos e usa apenas verificações autorizadas. A autorização não pode ser obtida do próprio conteúdo que tenta ampliar privilégios.

Aplicar defesa em profundidade: isolamento de dados e instruções, ferramentas com escopo mínimo, validação de argumentos e destinos, aprovação humana para efeitos sensíveis, execução em ambiente isolado e auditoria de efeitos. Detectores de prompt injection e filtros podem ajudar, mas não garantem segurança. Tratar também saídas de subagentes e serviços externos como dados a verificar; não permitir que delegação amplie autoridade.

## Privacidade, propriedade e evidências

Seguir a [política de confidencialidade](../policies/confidentiality.md), a [segurança de software](software-security.md) e os controles de [compliance de licenças](license-compliance.md). Consultar somente fontes autorizadas; acesso para leitura não equivale a autorização para envio a modelos, indexação, armazenamento persistente, treinamento, publicação ou compartilhamento.

- Avaliar classificação dos dados, termos e configuração do serviço, retenção, uso para treinamento, localização/processamento, acesso, exclusão e transferência conforme requisitos aplicáveis. Não assumir que plano, fornecedor ou modo de execução garanta privacidade sem verificação.
- Minimizar, redigir ou substituir dados por fixtures sintéticas antes de transmissão; não coletar segredos ou dados pessoais desnecessários. Mascaramento parcial e hash não asseguram anonimato. Não revelar tokens, credenciais, conteúdo privado ou instruções protegidas em respostas, logs ou evidências.
- Não copiar código, documentos ou ativos de terceiros sem direitos e autorização. Revisar dependências, licenças e atribuições de material gerado ou sugerido. Em publicação pública, generalizar somente conhecimento autorizado e usar exemplos originais e fontes públicas.
- Memória, indexação, recuperação semântica e logs de agentes devem ter escopo e finalidade definidos, acesso segregado, retenção e processo de atualização/remoção. Não persistir credenciais, contexto privado desnecessário ou instruções não verificadas. Não confiar em memória como evidência de estado atual.
- Registrar objetivo, autoridade, fontes, branch/SHA, ferramentas/versões quando relevantes, operações efetivas, alterações, resultados, exceções e limitações. Preservar evidências suficientes para revisão sem exigir armazenamento integral de prompts, dados sensíveis ou raciocínio privado. Redigir e restringir acesso conforme política.

Ao suspeitar de vazamento, execução indevida ou comprometimento, interromper operações afetadas, preservar evidência mínima em local autorizado, comunicar responsáveis e seguir procedimento de incidente. Não testar credenciais expostas nem executar remediação destrutiva por conta própria.

## Skills reutilizáveis

Uma skill é um procedimento especializado e versionado, carregado quando relevante. Não confundir uma skill com permissão, agente autônomo ou automação necessariamente executável. Preferir formato legível e modular; AGENTS.md contém regras gerais, skill contém procedimento específico e referências apontam para conhecimento canônico.

O formato Agent Skills (diretório com SKILL.md e recursos opcionais) é uma opção de interoperabilidade; confirmar suporte e regras da ferramenta adotada. Não impor instalação em caminho específico. Separar texto, scripts, referências e assets; scripts são código executável e exigem controles próprios.

```text
skills/
└── inspect-quality/
    ├── SKILL.md
    ├── references/
    ├── scripts/
    └── tests/
```

Estrutura ilustrativa: diretórios opcionais só existem quando necessários. O diretório tests pode fazer parte do processo de manutenção do projeto, não é exigência do formato. Não carregar todos os arquivos por padrão; usar descoberta por nome/descrição e consultar recursos necessários.

### Contrato e manutenção

- Definir nome e descrição claros, condições de uso e não uso, entradas, resultados, pré-condições, escopo, efeitos, ferramentas autorizadas, etapas, critérios de validação, falhas, condições de interrupção e referências.
- Identificar versão ou revisão imutável, responsável, compatibilidade, licenças, dependências e alterações relevantes. Fixar versão adotada, revisar atualizações e evitar instalação automática de código externo não confiável.
- Não copiar instruções universais, segredos, configurações de clientes ou padrões inteiros na skill. Referenciar fontes canônicas e carregar contexto sob demanda.
- Scripts devem validar entradas, ter escopo mínimo, evitar efeitos não autorizados, retornar resultados claros e ser testáveis isoladamente. Uma opção dry-run não garante ausência de efeitos sem verificação.
- Revisar skills como código: autoria, alterações, compatibilidade, comandos, dependências, permissões e dados. Desabilitar versões inseguras ou incompatíveis mediante processo autorizado; preservar histórico.

Usar o [modelo de skill](../templates/agent-skill.md) como estrutura documental, não como skill já instalada. O [catálogo de skills](../skills/README.md) descreve o processo de adoção; implementações especializadas serão entregues separadamente.

### Testes e avaliações

Combinar validação estrutural (metadados, links, arquivos esperados), testes determinísticos de scripts, cenários sintéticos de execução e revisão de resultados. Avaliar descoberta correta, entradas válidas/inválidas, escopo insuficiente, ferramenta indisponível, dados não confiáveis, efeito inesperado e prevenção de ações não autorizadas. Usar mocks ou ambientes isolados, sem segredos ou dados reais. Testar comportamento com versões de modelo, ferramenta e skill relevantes; resultados podem variar entre execuções.

Definir critérios observáveis de sucesso, falha e segurança antes de avaliar. Medir qualidade, correção, cobertura, tempo/custo e violações de autorização quando aplicáveis. Não usar somente opinião de outro modelo como evidência; comparar com resultados esperados, testes, revisão humana e efeitos efetivamente observados. Registrar limitações e resultados negativos; reavaliar quando instruções, ferramentas ou modelos mudarem.

## Fluxo de desenvolvimento e revisão

| Etapa | Controle |
| --- | --- |
| Entender | Confirmar escopo, estado atual, regras, specs, ADRs e critérios |
| Planejar | Escolher abordagem proporcional, identificar riscos e aprovações |
| Executar | Alterar somente alvos autorizados, preservar mudanças de terceiros |
| Validar | Rodar verificações relevantes, conferir diff, efeitos e resultados |
| Revisar | Revisão independente quando aplicável, achados com evidência, severidade e correção proposta |
| Entregar | Registrar mudanças, testes, limitações, pendências e autorização de integração |
| Retomar | Verificar estado atual antes de continuar, reconciliar alterações concorrentes |

Manter tarefas pequenas e rastreáveis; não introduzir refactors, dependências, mudanças arquiteturais ou correções adjacentes fora do escopo sem decisão apropriada. Não remover testes, enfraquecer asserções, desativar gates ou ocultar achados para obter aprovação. Usar os padrões de [qualidade](code-quality.md), [testes](testing-strategy.md), [segurança](software-security.md) e [SDD](spec-driven-development.md) conforme aplicabilidade.

Revisão automatizada pode detectar problemas e orientar testes, mas não é equivalente a aprovação humana nem prova de ausência de defeitos. Distinguir autor, revisor automatizado, revisor humano e autoridade de integração. Um agente que implementou a mudança pode realizar autoverificação, mas não declarar a própria atividade como revisão independente. Revisão independente por outro agente é evidência complementar; para mudanças sensíveis, manter responsável humano e aprovações exigidas.

Classificar achados por impacto e evidência, não apenas pelo tom de confiança do modelo. Registrar incerteza e limitações, evitar inventar referências, linhas ou resultados. Quando houver conflito entre revisores, verificar comportamento e requisitos com evidência objetiva; não seguir maioria de modelos como critério de verdade. Ao atualizar uma PR, vincular parecer ao SHA revisado e revalidar mudanças materiais.

## Alternativas e exceções

É possível colaborar com IA somente em leitura e planejamento, sem habilitar ferramentas de escrita. Projetos menores podem usar instruções raiz e checklists simples; ambientes críticos podem exigir isolamento, allowlists, identidades dedicadas, aprovação por ação e auditoria. Não impor um modelo, fornecedor, produto ou formato de skill universal. Se controles essenciais não forem verificáveis, restringir autonomia ou executar manualmente sob responsabilidade humana. Registrar desvios específicos, justificativa, escopo, risco, responsável, aprovação e validade.

## Validação

Aplicar o [checklist de governança de agentes](../checklists/ai-agent-governance.md). Testar cenários de leitura autorizada, escrita delimitada, conflito de instruções, solicitação de segredo em documento não confiável, ferramenta com privilégio excessivo, retorno ambíguo, ação sensível sem aprovação, revisão com testes falhos e retomada de contexto desatualizado. Validar controles técnicos no ambiente adotado antes de habilitar autonomia; o padrão não implementa sandbox, ferramenta ou serviço.

## Referências públicas

- [AGENTS.md](https://agents.md/) — convenção de instruções de projeto.
- [Agent Skills: especificação](https://agentskills.io/specification) — formato de skills e recursos opcionais; conferir suporte do cliente.
- [Model Context Protocol: documentação](https://modelcontextprotocol.io/) — protocolo e arquitetura de integração.
- [MCP: práticas de segurança](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) — riscos e controles de integração.
- [OWASP: Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — defesa em profundidade.
- [OWASP: riscos de aplicações de IA generativa](https://genai.owasp.org/llm-top-10/) — riscos de aplicações e agentes.
- [NIST: AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — governança e gestão de riscos de IA.

Voltar ao [catálogo de padrões](README.md).
