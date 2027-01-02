# Estratégia de testes e cobertura

**Nível:** recomendado para adoção da estratégia; obrigatório para controles e critérios de aceite definidos pelo projeto quando adotados.

**Aplicabilidade:** aplicações, serviços, bibliotecas, interfaces, integrações, processamento assíncrono, scripts e automações. Adaptar à arquitetura, aos contratos, ao custo de execução e ao risco de falha.

**Maturidade:** padrão documentado e exemplos ilustrativos. Não representa implantação, medição de cobertura ou execução de suítes em projetos consumidores.

## Objetivo

Fornecer confiança de que mudanças preservam comportamentos esperados, contratos e jornadas críticas. Detectar regressões cedo, localizar falhas com precisão e manter o custo de manutenção dos testes proporcional ao benefício.

## Requisitos e responsabilidades

- Derivar cenários dos requisitos, critérios de aceite, contratos, invariantes e riscos. Para cada comportamento relevante alterado, identificar o nível de teste mais adequado e a evidência esperada.
- Preferir testes automatizados, determinísticos, independentes e repetíveis; manter testes exploratórios e verificações manuais quando a automação não for suficiente ou viável.
- Validar comportamento observável e efeitos relevantes, não apenas linhas executadas ou detalhes internos de implementação.
- Reproduzir defeitos com um teste de regressão antes da correção sempre que viável. Se não for possível, registrar motivo e evidência alternativa. Em refatorações, caracterizar o comportamento existente e preservar os contratos.
- O autor da mudança prepara e executa os testes pertinentes; o responsável técnico define escopo, riscos, suítes e gates; o revisor confere cenários, qualidade das asserções e evidências. Responsáveis por produto ou domínio validam regras e jornadas quando necessário.
- Não declarar testes aprovados sem execução comprovada. Não reduzir asserções, excluir cenários, alterar expectativas ou mascarar erros apenas para obter CI verde.
- Separar testes de comportamento dos controles de análise estática, segurança e licenças; aplicar também o [padrão de qualidade de código](code-quality.md).

## Níveis de teste

A pirâmide de testes é uma heurística: buscar feedback rápido com muitos testes de escopo pequeno e reservar testes de escopo amplo para integrações e jornadas cujo risco os justifique. Não impor uma proporção numérica fixa. Bibliotecas puras podem concentrar testes unitários; sistemas integrados podem precisar de mais testes de integração e contrato; interfaces podem privilegiar testes de componentes e jornadas.

| Tipo | O que validar | Responsabilidade principal | Frequência recomendada |
| --- | --- | --- | --- |
| Unitário | Regra, função ou unidade isolada, incluindo limites e erros | Autor e mantenedor do módulo | Local e PR |
| Componente | Comportamento público de componente ou módulo, isolando fronteiras externas | Autor e mantenedor do componente | Local e PR |
| Integração | Persistência, serialização, mensageria, rede ou colaboração real entre componentes | Mantenedor da integração | PR quando pertinente; integração e suíte completa conforme risco |
| Contrato | Compatibilidade entre consumidor e provedor de API, evento ou biblioteca | Consumidor e provedor | PR que altera contrato ou consumo; antes de disponibilizar versão |
| E2E (ponta a ponta) | Jornada representativa através das fronteiras reais do sistema sob teste | Equipe da jornada, com responsáveis pelos serviços envolvidos | Smoke em PR quando viável; conjunto crítico na integração e antes de release |
| Exploratório e aceitação | Usabilidade, lacunas de cenários, comportamento de negócio e aspectos não automatizados | Responsável pelo domínio e equipe de qualidade | Conforme risco e critérios de aceite |

Regressão é uma finalidade transversal, não um nível: um defeito pode ser protegido por teste unitário, integração, contrato ou E2E. Smoke é uma seleção pequena de verificações essenciais, não substituto para a suíte completa. Testes de acessibilidade, desempenho, concorrência, resiliência e segurança complementam a estratégia conforme risco; critérios especializados devem ser definidos no contexto do projeto.

## Procedimento de planejamento

1. Mapear capacidades e jornadas, fronteiras técnicas, dependências, tipos de falha e impacto. Priorizar regras de alto impacto, caminhos com dados persistentes, mudanças irreversíveis, contratos públicos e integrações.
2. Associar requisitos e riscos a cenários positivos, negativos e de limite, indicando o nível responsável pela proteção. Cobrir o mesmo comportamento em mais de um nível apenas quando cada teste fornecer evidência distinta.
3. Definir suítes, ambientes, dados, recursos, responsáveis e critérios objetivos de aprovação. Registrar quais cenários são críticos, quando devem executar e quais são bloqueantes.
4. Implementar testes junto da mudança. Para regressões, verificar que o cenário detecta o defeito antes da correção, quando viável. Revisar testes existentes antes de alterações estruturais ou refatorações.
5. Executar os controles aplicáveis e registrar resultados, limitações e exceções. Reavaliar cenários e cobertura após mudanças de arquitetura, incidentes, contratos e novas funcionalidades.

### Cenários críticos

Selecionar os casos pertinentes ao contexto, sem transformar a lista em obrigação para funcionalidades inexistentes.

| Risco | Cenários candidatos |
| --- | --- |
| Regras de negócio | Caminho válido, entrada inválida, limites, estados proibidos e invariantes |
| Persistência e transações | Commit, rollback, restrições, concorrência, migração e compatibilidade de dados |
| Autorização e privacidade | Acesso permitido e negado, isolamento entre usuários ou locatários, ausência de exposição indevida |
| APIs e eventos | Validação de entrada, erros, compatibilidade, contratos de schema, duplicidade e ordenação quando relevante |
| Resiliência | Timeout, indisponibilidade, retry limitado, idempotência e recuperação quando aplicáveis |
| Interface | Navegação, estados vazio/erro/carregamento, interação por teclado, responsividade e acessibilidade conforme requisitos |
| Publicação de biblioteca | API pública, instalação, consumo do artefato e compatibilidade suportada |
| Operações críticas | Efeito esperado, ausência de efeitos duplicados e possibilidade de recuperação |

Exemplo fictício: uma aplicação de reservas deve impedir duas reservas para o mesmo recurso no mesmo intervalo. Um teste unitário verifica sobreposição de intervalos; um teste de integração verifica a restrição com duas operações concorrentes; um teste de contrato confere o erro previsto pela API; um E2E confirma que a interface comunica o conflito sem criar reserva duplicada. Cada nível protege um risco diferente. A configuração concreta depende da implementação.

## Desempenho e carga

Adotar testes de desempenho quando latência, vazão, capacidade, consumo de recursos ou estabilidade sob carga forem relevantes ao risco e aos requisitos não funcionais. Um benchmark de função isolada não substitui um teste de carga do sistema.

- Definir cenário, perfil de carga representativo, volume de dados sintéticos, concorrência ou taxa de chegada, duração, aquecimento, ambiente, recursos e dependências. Distinguir carga esperada, pico, estresse até o limite e resistência prolongada conforme necessidade.
- Estabelecer critérios mensuráveis antes da execução, como latência p95/p99, vazão, taxa de erros e saturação de recursos. Comparar somente resultados de condições equivalentes; registrar variação entre execuções e limitações do ambiente.
- Começar com baseline e limites proporcionais aos objetivos do sistema. Executar verificações leves de regressão em PRs quando viável; reservar cargas representativas e testes prolongados para ambiente isolado, execução periódica ou pré-release conforme criticidade.
- Usar ferramentas como k6, Apache JMeter ou Locust para simulação de carga; para benchmarks específicos, selecionar ferramenta compatível com o runtime. Não impor um gerador ou limiar universal.
- Registrar parâmetros, versão, commit, métricas, erros, saturação, resultado e critérios de interrupção. Limitar carga e efeitos ao ambiente autorizado, monitorar durante a execução e limpar dados e recursos. Não realizar testes de carga em produção.

Exemplo fictício, não uma meta universal: para uma API de catálogo com objetivo de latência definido pelo projeto, medir percentis, taxa de erros e vazão sob o perfil de tráfego acordado; reprovar se violar os limites ou se o gerador não conseguir sustentar o perfil previsto. Os valores, dimensionamento e configurações detalhadas pertencem ao projeto e aos perfis especializados.

## Design dos testes

- Nomear casos pelo comportamento, situação e resultado esperado. Usar organização clara, como Arrange–Act–Assert ou Given–When–Then, sem impor uma sintaxe a todas as ferramentas.
- Preferir asserções sobre resultados públicos, estado e efeitos relevantes. Verificar erros esperados explicitamente. Evitar testes que passam sem asserção útil ou apenas repetem o código testado.
- Isolar cada caso; controlar relógio, aleatoriedade, locale, timezone e ordem de execução quando afetam resultados. Registrar seed para cenários aleatórios reproduzíveis.
- Usar doubles (stub, fake, mock) em fronteiras quando ajudam a isolar comportamento. Não substituir por mocks aquilo que o teste pretende integrar ou verificar como contrato. Preferir dependências reais isoladas nos testes de integração quando viáveis.
- Manter fixtures pequenas e explícitas, builders e helpers simples. Evitar snapshots extensos como única evidência; revisar mudanças de snapshots semanticamente, em vez de aceitá-las automaticamente.
- Medir tempo, paralelismo e estabilidade da suíte. Usar espera por condição observável, com timeout, em vez de sleeps arbitrários. Garantir limpeza dos recursos inclusive após falha.
- Em monorepos, considerar módulos dependentes e contratos compartilhados; executar a suíte completa quando o impacto não puder ser delimitado com confiança.

## Dados e ambientes de teste

Usar dados sintéticos e identidades fictícias. Não copiar dados reais, credenciais, tokens ou informações pessoais para fixtures, relatórios ou logs. Ambientes de teste devem ter isolamento de dados e efeitos, recursos identificáveis e limpeza verificável. Proteger segredos de execução por mecanismos apropriados de CI e limitar permissões.

- Preferir ambientes efêmeros, bancos isolados, emuladores, containers ou sandboxes autorizados, conforme fidelidade necessária. Definir versões, configuração, migrações, inicialização e descarte.
- Evitar dependência desnecessária de serviços compartilhados e de terceiros. Quando for indispensável, utilizar ambientes de teste autorizados, limites de uso e isolamento entre execuções.
- Impedir envio acidental de mensagens, cobranças, notificações ou alterações reais. Validar destino e ambiente antes de executar cenários com efeitos externos.
- Não executar testes destrutivos ou de carga em produção. Validações sintéticas de produção, quando justificadas, exigem autorização específica, avaliação de impacto, identidade e dados de teste, efeitos controlados, limpeza ou compensação, monitoramento e plano de interrupção. Uma suíte aprovada em ambiente de teste não autoriza executá-la em produção.

## Cobertura e critérios de qualidade

Cobertura indica quais elementos instrumentados foram executados, não se o comportamento foi corretamente verificado. Diferenciar:

| Métrica | Uso e limite |
| --- | --- |
| Linhas ou statements | Identificar trechos não executados; não prova decisões ou asserções |
| Branches | Identificar alternativas de controle de fluxo; não garante todas as combinações |
| Funções ou métodos | Identificar unidades não exercitadas; não mede qualidade das verificações |
| Requisitos, contratos e cenários | Avaliar proteção de comportamentos relevantes; requer rastreabilidade e revisão |
| Mutation testing (opcional) | Avaliar se testes detectam mudanças artificiais; custo, mutantes equivalentes e escopo limitam a interpretação |

Não há percentual universal de cobertura. Definir limiares, se adotados, com base no risco, arquitetura, baseline, ferramenta e qualidade dos testes. Uma cobertura elevada com asserções fracas não equivale a alta confiança.

### Baseline e gates

- Registrar commit, versão do instrumento, configuração, métricas, escopo, exclusões e relatórios completos. Comparar métricas equivalentes; não tratar mudanças de instrumentação como melhoria real.
- Estabelecer política para código alterado e módulos críticos, além da evolução da cobertura global quando pertinente. Evitar que uma média global esconda lacunas relevantes.
- Em código legado, adotar metas incrementais proporcionais. Em código novo, exigir testes dos comportamentos e riscos introduzidos; aplicar limiares específicos quando definidos pelo projeto.
- Excluir código gerado, artefatos externos ou outros elementos somente com justificativa verificável e configuração versionada. Não excluir código relevante para melhorar números.
- Se houver redução de cobertura ou cenário crítico sem proteção, avaliar o impacto e aplicar a política vigente. Exceções devem ter escopo, justificativa, risco, responsável, evidência, aprovação e prazo ou condição de revisão.
- Relatório ausente, incompleto ou incompatível não significa cobertura zero nem sucesso: registrar falha técnica e corrigir a execução.

Exemplo fictício: um módulo de conversão pode ter todas as linhas exercitadas, mas a regra de arredondamento para valores de fronteira ainda não estar testada. Acrescentar os cenários e asserções relevantes é mais útil que perseguir uma meta global isolada.

### Mutation testing (opcional)

Introduzir alterações artificiais controladas no código para verificar se a suíte detecta a mudança de comportamento. Um mutante sobrevivente é um candidato a lacuna de teste, não prova automática de defeito: pode ser equivalente ao comportamento original, estar fora do escopo relevante ou exigir investigação.

Priorizar regras de negócio críticas, cálculos, invariantes e código com cobertura aparentemente alta, mas baixa confiança nas asserções. Adotar quando a suíte já for razoavelmente estável, rápida e reproduzível, e o benefício superar o custo de execução e triagem.

- Começar em escopo pequeno, em modo advisory; analisar mutantes sobreviventes, sem cobertura, equivalentes e erros de execução conforme categorias da ferramenta. Não confundir timeout ou falha técnica com teste que detectou o mutante.
- Registrar versão, operadores de mutação, escopo, critérios e resultados; evoluir para gate incremental apenas quando as medições forem estáveis e as exceções justificadas. Não impor índice universal de mutação nem alterar testes apenas para elevar a métrica.
- Executar mutações em ambiente isolado e descartar alterações artificiais; nunca integrar ou publicar mutantes. Reservar execuções completas de maior custo para a frequência adequada ao risco.
- Exemplos de ferramentas: StrykerJS (JavaScript/TypeScript), PIT (Java/JVM; verificar suporte a linguagens, compilador e plugins), mutmut (Python). Em Android/Kotlin, avaliar compatibilidade com a variante e o runner antes de adotar uma ferramenta JVM; não presumir cobertura de testes instrumentados.

## Testes instáveis (flaky tests)

Um teste instável alterna entre aprovação e falha sem mudança pertinente no código ou nas condições pretendidas. Investigar causas no teste, aplicação, dados, concorrência, dependências, ambiente ou infraestrutura; não presumir que o defeito está no teste.

1. Preservar o primeiro resultado, logs, commit, seed, ambiente e tentativa de reprodução.
2. Reexecutar de forma controlada apenas para diagnóstico, com política limitada e registrada. Uma nova aprovação não apaga a falha inicial; não repetir até passar nem tratar falha funcional como falha de infraestrutura sem evidência.
3. Corrigir causa, verificar repetibilidade e reintegrar o teste à suíte normal.
4. Se a quarentena temporária for necessária, exigir issue, responsável, justificativa, prazo, execução separada e visibilidade dos resultados. Não desativar silenciosamente testes; cenários críticos precisam de proteção equivalente aprovada ou devem impedir a aprovação do gate correspondente.
5. Acompanhar reincidência, tempo em quarentena e impacto na confiança. Remover a exceção após validação.

## Execução em CI e evidências

| Momento | Estratégia |
| --- | --- |
| Desenvolvimento local | Feedback rápido e reprodução dos cenários alterados |
| PR | Suíte unitária e controles pertinentes; integração, contrato e smoke conforme impacto |
| Linha de integração | Verificação dos módulos e dependentes, suítes ampliadas e regressão |
| Execução periódica | Suítes de maior custo, variantes, combinações de ambiente e análise de instabilidade |
| Antes de release | Verificar artefato/commit candidato, contratos e jornadas críticas, com evidência rastreável |

A frequência deve ser escolhida pelo risco, não apenas pela duração. Não adiar uma verificação crítica para depois da integração ou release. Separar estágios rápidos e caros para obter feedback antecipado sem ocultar etapas obrigatórias.

- Versionar comandos, configuração, ferramentas, ambientes suportados e dependências. Fixar ou resolver versões de forma reproduzível. Registrar a relação entre execução, commit e artefato.
- Definir o conjunto esperado de testes, módulos e variantes; conferir descobertos, executados, aprovados, falhos, ignorados e em quarentena. Uma suíte vazia ou execução parcial inesperada não é sucesso.
- Distinguir aprovação completa, falha funcional, falha técnica, execução parcial, não executado e não aplicável. Retries não podem mascarar falhas. Exigir resultados completos dos controles bloqueantes antes da integração, conforme o [padrão de qualidade](code-quality.md).
- Guardar relatórios de testes e cobertura, logs necessários e evidências de falhas conforme política de retenção e acesso. Não publicar material privado ou dados sensíveis em artefatos.
- Exigir revisão humana dos resultados e dos casos relevantes. Agentes de IA devem preservar asserções e evidências e declarar com precisão o que não conseguiram executar.

## Ferramentas por ecossistema

Exemplos ilustrativos, não exaustivos nem obrigatórios. Escolher versões compatíveis com a tecnologia, modelo de execução, relatórios, cobertura e custo; validar em cada projeto.

| Ecossistema | Unitário / componente | Integração / E2E e cobertura |
| --- | --- | --- |
| JavaScript / TypeScript | Vitest ou Jest; Testing Library quando pertinente | Playwright para jornadas web; cobertura do runner compatível |
| Java / JVM | JUnit; doubles quando necessários | Testcontainers para dependências isoladas; JaCoCo para cobertura JVM |
| Android / Kotlin | Testes locais JUnit e testes de componentes conforme stack | Testes instrumentados em dispositivo/emulador; Espresso ou Compose UI Test conforme stack; JaCoCo via Android Gradle Plugin conforme suporte da variante |
| Python | pytest ou unittest | pytest com fixtures e dependências isoladas; Playwright para Python em E2E web, quando aplicável; coverage.py para cobertura |

No Android, distinguir cobertura de testes locais JVM e instrumentados em dispositivo; configurar a variante e a coleta conforme versão do Android Gradle Plugin. Não presumir que um relatório local inclua testes instrumentados, nem somar percentuais sem verificar a compatibilidade dos dados. Em Python, Playwright é uma opção para jornadas web; para CLI ou serviços sem navegador, executar o artefato ou serviço pelas fronteiras públicas adequadas. A matriz não pretende enumerar todas as opções de E2E, cobertura ou combinações de plataforma.

Para contratos entre serviços, considerar Pact ou verificação de schema e compatibilidade apropriada ao protocolo. As ferramentas não substituem a definição de cenários nem são equivalentes em cobertura. Perfis tecnológicos detalharão configuração e validação de versões.

## Alternativas e exceções

Projetos pequenos podem começar com uma suíte enxuta e checklist de cenários críticos. Bibliotecas sem interface não exigem E2E de navegador; serviços sem consumidores independentes podem validar contratos por outros mecanismos. Validações manuais podem complementar automação, desde que haja procedimento, resultado, responsável e rastreabilidade. Quando um controle não se aplica, justificar; quando não puder ser executado, registrar lacuna, risco e decisão de aceite, sem simular sucesso.

## Validação

Usar o [checklist de estratégia de testes](../checklists/testing-strategy.md). Avaliar evidências do comportamento, execução, cobertura, estabilidade, segurança de dados e controles de CI. Revisar periodicamente a estratégia e após alterações relevantes.

## Referências públicas

Documentação oficial das ferramentas exemplificadas e referências conceituais; consultar a versão efetivamente adotada.

- [Martin Fowler: Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — níveis de teste e equilíbrio por contexto.
- [Vitest](https://vitest.dev/guide/) — execução de testes JavaScript e TypeScript.
- [Jest](https://jestjs.io/docs/getting-started) — testes JavaScript.
- [Testing Library](https://testing-library.com/docs/) — testes orientados ao uso dos componentes.
- [Playwright: boas práticas](https://playwright.dev/docs/best-practices) — isolamento, locators e estabilidade.
- [JUnit](https://docs.junit.org/current/user-guide/) — testes JVM.
- [Testcontainers](https://testcontainers.com/) — dependências reais isoladas.
- [JaCoCo: contadores de cobertura](https://www.jacoco.org/jacoco/trunk/doc/counters.html) — interpretação de métricas JVM.
- [Android Developers: fundamentos de testes](https://developer.android.com/training/testing/fundamentals) — níveis e ambientes Android.
- [pytest](https://docs.pytest.org/en/stable/) — testes Python.
- [Python: unittest](https://docs.python.org/3/library/unittest.html) — biblioteca padrão de testes.
- [coverage.py](https://coverage.readthedocs.io/en/latest/) — cobertura Python.
- [Pact](https://docs.pact.io/) — testes de contrato.
- [Grafana k6](https://grafana.com/docs/k6/latest/) — testes de carga e thresholds.
- [Apache JMeter](https://jmeter.apache.org/) — testes de desempenho e carga.
- [Locust](https://docs.locust.io/en/stable/) — simulação de carga em Python.
- [StrykerJS](https://stryker-mutator.io/docs/stryker-js/introduction/) — mutation testing JavaScript/TypeScript.
- [PIT](https://pitest.org/) — mutation testing JVM.
- [mutmut](https://mutmut.readthedocs.io/en/latest/) — mutation testing Python.
- [Android: relatórios de cobertura](https://developer.android.com/studio/test/coverage-report) — coleta de cobertura de testes Android conforme suporte do plugin.
- [Android: Espresso](https://developer.android.com/training/testing/espresso) — testes de UI baseados em Views.
- [Android: testes no Compose](https://developer.android.com/develop/ui/compose/testing) — testes de UI Compose.
- [Playwright para Python](https://playwright.dev/python/docs/intro) — automação de jornadas web em Python.

Voltar ao [catálogo de padrões](README.md).
