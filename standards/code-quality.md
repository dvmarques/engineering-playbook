# Qualidade de código e detecção de código morto

**Nível:** recomendado para adoção; obrigatório para os controles definidos pelo projeto quando adotados.

**Aplicabilidade:** aplicações, serviços, bibliotecas, monorepos, scripts e automações. Selecionar controles conforme linguagem, distribuição, risco e capacidade de manutenção.

**Maturidade:** padrão documentado; exemplos de ferramentas ilustrativos, sem implantação ou validação em projetos consumidores.

## Objetivo

Manter código legível, verificável e sustentável, identificar defeitos e reduzir complexidade desnecessária sem remover comportamentos ou contratos em uso. A análise de qualidade auxilia decisões humanas; ausência de alertas não comprova ausência de defeitos.

## Controles e responsabilidades

| Controle | Finalidade | Evidência esperada |
| --- | --- | --- |
| Formatação | Estilo consistente e diffs previsíveis | Verificação sem modificar arquivos na CI |
| Lint | Regras de linguagem e práticas do projeto | Relatório por regra e arquivo |
| Tipagem e compilação | Contratos de tipos e integridade do build, quando aplicáveis | Resultado do compilador ou type checker |
| Análise estática de qualidade | Defeitos potenciais, duplicação, complexidade e manutenibilidade | Achados contextualizados por regra |
| Código morto | Candidatos a remoção de arquivos, símbolos, recursos e caminhos inalcançáveis | Inventário de entradas, referências e triagem |
| Dependências | Dependências declaradas e não utilizadas, utilizadas sem declaração direta ou com escopo inadequado | Inventário, análise de uso e revisão do manifesto |

O responsável técnico define regras, escopo, severidade, ferramentas e exceções. O autor valida a mudança; o revisor verifica evidências e contratos. Os resultados de qualidade não substituem testes, análise de segurança (SAST/SCA), verificação de segredos, licenças ou observabilidade. Os controles podem compartilhar infraestrutura, mas seus resultados e critérios de bloqueio devem ser distinguíveis.

Evitar sobreposição de ferramentas sem benefício, regras contraditórias e métricas usadas isoladamente como metas. Ajustar regras ruidosas mediante justificativa, não para liberar uma PR específica.

## Escolha de ferramentas

Avaliar cobertura da linguagem e do framework, reconhecimento de módulos e entradas, compatibilidade com build e CI, configuração versionável, formatos de relatório, severidade, códigos de saída, desempenho, manutenção, licença e possibilidade de reproduzir resultados. Preferir versões estáveis compatíveis e dependências fixadas ou resolvidas de forma reproduzível. A ferramenta é uma implementação do controle, não o próprio requisito.

| Ecossistema | Formatação e lint | Análise de qualidade e uso |
| --- | --- | --- |
| JavaScript / TypeScript | Prettier, ESLint, TypeScript | Knip para arquivos, exports e dependências; regras ESLint e type checker |
| Java / JVM | Spotless ou Checkstyle, compilador | PMD, SpotBugs; Maven Dependency Plugin (Maven) ou Dependency Analysis Gradle Plugin (Gradle) |
| Android / Kotlin | Android Lint, ktlint ou equivalente | Android Lint, detekt; Dependency Analysis Gradle Plugin quando compatível |
| Python | Ruff (lint e formatação), type checker quando aplicável | Ruff para imports e variáveis não utilizados; Vulture para candidatos a código morto; deptry para dependências |

A matriz é ilustrativa, não exaustiva: apresenta alternativas de entrada por ecossistema, sem garantir cobertura completa ou recomendar a instalação conjunta. As opções não são cumulativas nem obrigatórias. A adoção concreta pertence ao perfil tecnológico e à configuração do projeto. Não atribuir à ferramenta cobertura que ela não oferece; por exemplo, uma regra de variável não utilizada não substitui análise do grafo de módulos. Conferir a documentação da versão instalada antes de selecionar regras e interpretar códigos de saída.

Em projetos Gradle, conferir a compatibilidade do Dependency Analysis Gradle Plugin com a versão do Gradle, os plugins e as variantes analisadas. Recomendações de dependências exigem revisão de uso em runtime e contratos. Em Python, Vulture identifica candidatos com base em análise estática e pode não reconhecer chamadas dinâmicas; deptry compara imports e dependências declaradas, com limitações para plugins, ferramentas de desenvolvimento, dependências opcionais e imports dinâmicos. Configurar o escopo e verificar o uso real antes de remover qualquer elemento.

## Detectar código morto com segurança

Um candidato a código morto é um elemento sem uso identificado no escopo analisado, não necessariamente um elemento seguro para remoção. Diferenciar código realmente inalcançável, código não referenciado, recurso sem referência detectada, contrato publicado, código sazonal ou condicionado a uma configuração e dependência de build ou runtime.

### Delimitar a análise

1. Inventariar módulos, workspaces, variantes, perfis de build, pontos de entrada, APIs publicadas, scripts, testes e artefatos distribuídos.
2. Identificar referências dinâmicas e consumidores externos; configurar entradas, aliases e plugins antes de excluir achados.
3. Executar análise em ambiente controlado, usando a configuração do projeto e as versões registradas. Não instalar ou executar ferramentas com credenciais desnecessárias.
4. Classificar os resultados e revisar candidatos antes de propor alterações.

| Ponto cego frequente | Verificação complementar |
| --- | --- |
| Imports dinâmicos, rotas convencionadas e plugins | Conferir configuração, descoberta de módulos e execução do caminho |
| Reflexão, injeção de dependência, anotações e serialização | Conferir configuração, registro de componentes, testes de inicialização e integração |
| Entidades ORM, migrações e consultas declarativas | Verificar mapeamentos, histórico de migração e compatibilidade com dados existentes |
| Endpoints, mensagens e tarefas agendadas | Identificar consumidores, schemas, gatilhos e contratos; validar em ambiente autorizado |
| Recursos Android, variantes e nomes resolvidos dinamicamente | Conferir manifests, recursos, regras de preservação e variantes suportadas |
| Exports de bibliotecas e APIs públicas | Conferir manifestos de publicação, documentação, contratos, consumidores e compatibilidade |
| Dependências usadas apenas por testes, build ou runtime | Conferir escopos, plugins, scripts, classpath, empacotamento e execução |
| Código gerado, fixtures e cenários raros | Verificar processo de geração, cobertura e perfis antes de excluir do escopo |

A ausência de cobertura, tráfego observado ou referências em busca textual não demonstra ausência de uso. Não consultar ou coletar dados de produção sem autorização. Não remover migrações históricas, contratos públicos ou mecanismos de compatibilidade somente pelo resultado do analisador.

### Triagem

| Classificação | Tratamento |
| --- | --- |
| Uso ausente confirmado | Propor remoção pequena e rastreável |
| Uso legítimo não detectado | Corrigir entradas/configuração; se necessário, exceção específica |
| Falso positivo da regra | Registrar evidência e limitar supressão ao caso necessário |
| Uso possível, evidência insuficiente | Manter, investigar e atribuir responsável |
| Dívida técnica aceita temporariamente | Registrar risco, responsável, prazo e critério de revisão |

Não confundir falso positivo com dívida real aceita. Um achado sem investigação não é falso positivo. Uma exceção deve identificar ferramenta, regra, elemento ou dependência, escopo, justificativa, evidência, responsável, aprovação e prazo ou condição de reavaliação. Evitar exclusões amplas de arquivos e categorias. Remover exceções que perderam a finalidade.

### Remover e validar

- Criar alteração específica por conjunto coerente de candidatos; preservar contratos e mudanças não relacionadas.
- Não executar exclusão automática de símbolos, arquivos ou dependências com base somente no relatório, inclusive por agentes de IA.
- Para dependências, conferir uso direto e transitivo, escopo, plugins, carregamento em runtime e consumidores. Alterar manifesto e lockfile de forma consistente quando aplicável; não remover dependências necessárias apenas porque não aparecem em imports.
- Executar build, lint, tipagem, análise e testes pertinentes. Verificar inicialização, empacotamento, integração, compatibilidade e caminhos dinâmicos quando afetados.
- Rever diff, relatório antes/depois e impacto em contratos. Mudanças incompatíveis exigem decisão e estratégia de versionamento, comunicação ou migração.
- Se persistir dúvida, preservar o elemento e registrar pendência. A remoção deve ser reversível pelo histórico Git e pela estratégia de entrega do projeto.

## Adoção incremental e quality gates

| Etapa | Resultado esperado | Regra de integração |
| --- | --- | --- |
| Inventário | Escopo, versão, regras e entradas conhecidas | Sem afirmar cobertura inexistente |
| Advisory | Achados visíveis, triagem e responsáveis | Achados não bloqueiam por si; falhas técnicas impedem aprovação do controle |
| Baseline | Dívida existente identificada e aceita explicitamente | Comparação reproduzível com referência confiável |
| Gate incremental | Novos achados acionáveis ou regressões acima da política identificados | Bloquear regressões conforme regras acordadas |
| Enforce | Regras amadurecidas, exceções controladas e dívida em redução | Bloquear violações do critério vigente |

Começar pelo nível compatível com a maturidade do projeto. Projetos novos podem adotar enforce desde o início para regras confiáveis. A execução em modo advisory não significa ignorar erros técnicos.

### Baseline e comparação

Registrar uma referência de execução completa e bem-sucedida de um commit aprovado, normalmente da linha de integração, com versão da ferramenta, regras, configuração, escopo e identificadores dos achados. A referência não significa que toda dívida foi aprovada para sempre.

- Comparar achados por identidade suficientemente estável (regra, módulo, caminho, símbolo ou fingerprint normalizado); não usar somente a quantidade total nem número de linha isolado.
- Identificar novos, existentes, resolvidos, alterados e exceções. Uma remoção não compensa automaticamente um achado novo.
- Se a ferramenta ou a configuração mudar, reavaliar comparabilidade, executar análise equivalente e aprovar a transição de baseline. Não classificar variação de cobertura como melhoria.
- Não promover resultados incompletos, relatórios antigos ou falhas técnicas. Não substituir a baseline automaticamente pelo resultado da própria PR para esconder regressões.
- Preservar referência, evidências, histórico e responsável pela dívida; revisar exceções regularmente.

Exemplo fictício: baseline com três achados (A, B, C). A PR corrige A, preserva B e C e introduz D. A contagem continua três, mas D é uma regressão e deve ser avaliado conforme a regra do gate.

### Contrato de execução

| Resultado | Interpretação | Ação |
| --- | --- | --- |
| Sucesso, sem violação bloqueante | Execução completa e critério satisfeito | Prosseguir para os demais controles |
| Sucesso, achados advisory | Execução completa e achados conhecidos | Registrar e triar |
| Violação de gate | Execução completa com achado bloqueante | Corrigir ou obter exceção autorizada |
| Falha técnica ou execução incompleta | Timeout, erro de configuração, ferramenta indisponível, relatório inválido ou escopo incompleto | Falhar o controle; investigar e repetir |
| Não aplicável | Justificativa de escopo registrada | Não contabilizar como execução bem-sucedida |

Interpretar os códigos de saída conforme ferramenta e versão. Alguns códigos não zero representam achados, outros falha de execução; não usar um tratamento genérico que converta qualquer erro em sucesso. Validar a presença, integridade e cobertura do relatório antes de avaliar a política.

## Integração com CI e evidências

- Disponibilizar comandos locais equivalentes aos da CI; versionar configuração, dependências e parâmetros. Usar modo de verificação sem autofix na CI.
- Executar controles em PRs e, conforme custo e risco, na linha de integração e em análises completas periódicas. Uma análise por diff não substitui a análise do grafo completo quando a regra depende de referências globais.
- Associar resultado ao commit efetivamente analisado, módulos e variantes cobertos. Em monorepos, verificar dependentes afetados e executar o conjunto completo quando a delimitação não for confiável.
- Registrar versão, comando, configuração, escopo, status técnico, resultados por regra, exceções, baseline, regressões e referência aos relatórios. Preservar relatórios conforme política de retenção e acesso.
- Revisar gates antes de torná-los obrigatórios e não desabilitar controles para obter aprovação. Detalhes de orquestração e proteção de branches seguem o [padrão de governança Git](git-workflow.md) e o futuro padrão de CI/CD.
- Manter a análise de qualidade sem efeitos de deploy ou publicação. Não enviar código ou relatórios privados para serviços externos sem autorização.

## Alternativas e exceções

Projetos pequenos podem usar apenas compilador, formatter e linter inicialmente; justificar os controles não aplicáveis. Bibliotecas públicas exigem proteção de contratos mesmo quando não há consumidores no repositório. Sistemas legados podem começar com baseline e gates de regressão; registrar responsáveis e plano de evolução. Ferramentas sem suporte confiável ao framework exigem validação complementar ou substituição, não supressão indiscriminada.

## Validação

Utilizar o [checklist de adoção e auditoria](../checklists/code-quality.md). Para cada controle, registrar evidência efetiva, risco, limitações e estado observado; distinguir documentação, configuração e execução.

## Referências públicas

Fontes oficiais das ferramentas ilustradas, selecionadas para orientar configuração, interpretação de resultados e limites de cobertura. São pontos de partida, não uma lista de versões homologadas; consultar a documentação correspondente à versão escolhida no projeto.

- [Prettier: CLI](https://prettier.io/docs/cli) — formatação e verificação.
- [TypeScript: TSConfig](https://www.typescriptlang.org/tsconfig/) — configuração do compilador e da checagem de tipos.
- [ESLint: referência da CLI](https://eslint.org/docs/latest/use/command-line-interface) — execução e códigos de saída.
- [Knip: configuração de arquivos do projeto](https://knip.dev/guides/configuring-project-files) — entradas e escopo da análise.
- [Maven Dependency Plugin: dependency:analyze](https://maven.apache.org/plugins/maven-dependency-plugin/analyze-mojo.html) — análise de dependências e limites de bytecode.
- [Spotless](https://github.com/diffplug/spotless) — formatação automatizada.
- [Checkstyle](https://checkstyle.org/) — regras de estilo Java.
- [PMD](https://pmd.github.io/pmd/index.html) — análise de código-fonte e duplicação.
- [SpotBugs](https://spotbugs.readthedocs.io/en/stable/) — análise de bytecode Java.
- [Dependency Analysis Gradle Plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) — análise de uso e escopo de dependências JVM/Android.
- [Android Developers: lint](https://developer.android.com/studio/write/lint) — análise estática de código e recursos Android.
- [detekt](https://detekt.dev/docs/intro/) — análise de qualidade Kotlin.
- [Ruff](https://docs.astral.sh/ruff/) — lint e formatação Python.
- [Vulture](https://github.com/jendrikseipp/vulture) — candidatos a código morto Python e tratamento de falsos positivos.
- [deptry](https://deptry.com/usage/) — análise de dependências Python e configuração do escopo.

Voltar ao [catálogo de padrões](README.md).
