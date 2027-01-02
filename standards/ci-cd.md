# Padrões de CI/CD e quality gates

**Nível:** recomendado para adoção da estratégia; obrigatório para controles e permissões definidos pelo projeto quando adotados.

**Aplicabilidade:** projetos de software com automação de build, validação, entrega, distribuição ou implantação. Adaptar à arquitetura, criticidade, modelo de distribuição e infraestrutura.

**Maturidade:** padrão documentado, fluxos conceituais e checklist; não representa implantação de pipelines ou homologação de plataformas em projetos consumidores.

## Objetivo

Obter feedback rápido e confiável, produzir artefatos rastreáveis e promover mudanças de maneira controlada, separando validação, decisão de política e operações com efeitos externos.

## Conceitos e responsabilidades

| Conceito | Responsabilidade |
| --- | --- |
| CI (Continuous Integration) | Integrar alterações pequenas e frequentes com verificações reproduzíveis do código e de seus contratos |
| Continuous Delivery | Manter uma versão validada e apta à entrega; a disponibilização pode exigir aprovação |
| Continuous Deployment | Implantar automaticamente alterações elegíveis conforme política e autorizações predefinidas |
| Orquestrador | Determinar gatilhos, dependências, parâmetros, concorrência, resultados e fluxo de aprovação |
| Executor | Realizar build, testes, análises ou operações autorizadas em ambiente adequado |
| Registro de artefatos | Armazenar versões identificáveis e evidências, com integridade e controle de acesso |
| Quality gate | Decidir, a partir de evidências e política versionada, se o controle permite prosseguir |

O responsável técnico define estágios, contratos de execução, controles e critérios de aprovação. O autor valida a mudança; o revisor confere evidências; responsáveis por segurança, produto e operação aprovam decisões pertinentes conforme governança. Permissão de escrever código não equivale à autorização para publicar ou implantar. A automação executa decisões previamente autorizadas; não inventa aprovações.

A escolha de ferramentas e infraestrutura deve ser proporcional ao projeto. Separar responsabilidades mesmo quando uma plataforma realiza orquestração, execução e armazenamento.

## Gatilhos e escopo

| Gatilho | Finalidade | Efeito permitido |
| --- | --- | --- |
| PR / merge request | Verificar o candidato à integração e seus dependentes afetados | Validação e evidências; sem deploy em produção ou publicação de versão |
| Integração em branch protegida | Validar o commit integrado, construir candidato e atualizar referências elegíveis | Artefato intermediário e baseline autorizada; sem assumir autorização de release |
| Release / tag autorizada | Preparar e validar a versão identificada e materiais de distribuição | Publicação ou promoção conforme política |
| Periódico | Revalidar código, dependências, bases, contratos e dívida mesmo sem commits novos | Análises e evidências; não aciona deploy por padrão |
| Manual / recuperação | Reexecutar escopo identificado ou realizar operação aprovada | Somente efeito e ambiente explicitamente autorizados |

Declarar eventos, branches, filtros, entradas, dependências, permissões, responsáveis, tempo limite e critérios de cancelamento. Distinguir validação de documentação ou mudanças sem impacto de build de alterações que exigem análise completa. Em monorepos, usar mapa de dependências confiável; se o impacto não for determinável, ampliar escopo. Não permitir que filtros, jobs ignorados ou regras de concorrência deixem um gate obrigatório sem resultado.

Uma política de integração pode exigir validação da combinação com a branch de destino (por exemplo, merge queue ou equivalente). Associar os resultados ao SHA efetivamente analisado e revalidar quando o candidato mudar de forma relevante. CI verde em um commit anterior não aprova automaticamente o próximo.

## Fluxo de CI

![Fluxo CI: preparação, resolução, build, testes, análises, consolidação e gates](../diagrams/ci-validation.svg)

[Fonte Mermaid](../diagrams/ci-validation.mmd)

O fluxo representa build/testes e análises potencialmente paralelos, seguidos por consolidação e avaliação. Na implementação, respeitar dependências reais: uma análise pode exigir código compilado, dependências resolvidas ou artefato pronto. Falha técnica ou violação de política impede aprovação do controle; correções exigem nova execução do escopo pertinente.

### Preparação e execução

1. Identificar código, revisão, módulos, configurações, runtime, ferramenta de build, versão do pipeline e política aplicável. Resolver dependências de modo reproduzível segundo o [padrão de gestão de dependências](dependency-management.md).
2. Preparar executor isolado, com recursos, rede e permissões necessários. Conferir integridade das ferramentas, imagens e dependências externas.
3. Executar formatação, lint, build, tipagem e testes conforme arquitetura. Gerar relatórios legíveis por máquina quando possível.
4. Executar análise de qualidade, segurança, licenças e inventário nos alvos pertinentes. Produzir evidências mesmo quando houver achados bloqueantes, sem mascarar falhas.
5. Consolidar resultados e avaliar política. Vincular aprovação ao candidato analisado; publicar evidências com acesso e retenção adequados.

Preferir comandos locais equivalentes aos da CI. Usar modo de verificação em vez de autofix no pipeline. Não usar resultados do cache como evidência de execução atual sem comprovar equivalência de entradas e validade do resultado.

### Quality gates

| Controle | Critério a definir no projeto | Padrão complementar |
| --- | --- | --- |
| Build e qualidade | Compilação/tipagem, regras aplicáveis, regressões e falhas técnicas | [Qualidade de código](code-quality.md) |
| Testes | Suítes obrigatórias, cenários críticos, cobertura contextual, estabilidade | [Estratégia de testes](testing-strategy.md) |
| Segurança | Risco, novos achados, incidentes, bases e exceções vigentes | [Segurança de software](software-security.md) |
| Licenças e inventário | Direitos de uso/distribuição, cobertura e avisos | [Compliance de licenças e SBOM](license-compliance.md) |
| Dependências | Grafo resolvido, integridade, compatibilidade e atualização | [Gestão de dependências](dependency-management.md) |
| Documentação | Links, diagramas, contratos e instruções aplicáveis | [Documentação técnica](documentation.md) |

A tabela indica controles possíveis, não obriga a usar todos em qualquer mudança. Para cada gate, versionar escopo, entradas, regra, condição de aplicação, resultado esperado, responsável, exceções, prazo e evidência. Revisar critérios antes de torná-los obrigatórios. Não impor percentual universal de cobertura ou bloquear apenas pela quantidade bruta de achados.

### Contrato de resultados

| Estado | Significado | Decisão |
| --- | --- | --- |
| Aprovado | Execução completa e política atendida | Prosseguir para os demais controles |
| Advisory | Execução completa, achados não bloqueantes conforme política | Registrar, priorizar e acompanhar |
| Violação de política | Execução completa com critério bloqueante não atendido | Bloquear; corrigir ou avaliar exceção admissível e autorizada |
| Falha técnica | Timeout, erro de build/configuração, relatório ausente/inválido, dados ou escopo incompletos | Falhar o controle; investigar e reexecutar |
| Cancelado / não executado | Não há evidência completa da execução esperada | Não aprovar gate obrigatório |
| Não aplicável | Condição de escopo comprovada, prevista em política | Registrar justificativa; não contabilizar como execução aprovada |

Interpretar códigos de saída conforme ferramenta, versão e contrato. Não converter todo código não zero em sucesso, nem confundir achados com falha do executor. Erros em controles advisory também devem ficar visíveis; advisory muda a política para achados, não a exigência de evidência válida. Evitar `continue-on-error`, `allow_failure` ou tratamento equivalente sem uma etapa que preserve e interprete o resultado técnico e de política.

### Consolidação e baselines

- Definir inventário esperado de módulos, variantes, controles e artefatos; atribuir identificadores estáveis de execução, etapa e tentativa. Conferir presença, unicidade, integridade, validade e vínculo dos relatórios ao candidato.
- Quando houver paralelismo, fan-out/fan-in ou execução distribuída, propagar parâmetros e resultados de forma explícita. O consolidador deve distinguir execução vazia, parcial, duplicada, antiga ou de configuração incompatível; não aprovar por simples existência de um relatório.
- Calcular resultados por controle, sem compensar uma violação com sucesso de outra etapa. Preservar evidências de falhas e tentativas, inclusive quando um job for interrompido.
- Baseline é referência aprovada para comparação de resultados, não aceitação automática de dívida. Promover somente referência elegível de linha/artefato aprovado, com escopo completo, execução tecnicamente válida, política e configuração identificadas. Não usar resultados da própria PR para esconder regressões.
- Se ferramentas, regras, inventário ou bases mudarem, verificar comparabilidade e aprovar a transição conforme os padrões pertinentes. Preservar baseline anterior em caso de falha. Proteger publicação contra concorrência (escritor único, atualização condicional com versão esperada ou mecanismo equivalente); impedir que execução antiga sobrescreva referência mais recente.
- Manter análises de segurança, licenças, qualidade e testes distinguíveis, mesmo com executor, inventário ou armazenamento compartilhados. Não exigir ausência de todo achado para registrar execução tecnicamente completa, mas respeitar política de elegibilidade da baseline.

Exemplo fictício: uma análise de quatro módulos recebe três relatórios válidos e um timeout. A consolidação é incompleta, ainda que os três relatórios não contenham achados; registrar falha e preservar a referência anterior. Após correção, executar novamente o conjunto necessário com a mesma identidade de escopo, sem reutilizar resultado incompatível.

## Fluxo de CD

![Fluxo CD: candidato, identidade, autorização, promoção, verificação e recuperação](../diagrams/cd-promotion.svg)

[Fonte Mermaid](../diagrams/cd-promotion.mmd)

A promoção deve operar sobre um artefato identificado e validado. A aprovação é vinculada ao candidato, ambiente e política. Se o ambiente exigir um artefato diferente, a nova construção deve ter identidade própria e passar por validação correspondente; não presumir equivalência.

### Artefatos e ambientes

- Preferir construir uma vez e promover o mesmo artefato imutável entre ambientes, quando tecnicamente adequado. Separar configuração de ambiente do código/artefato, manter versões e validar configurações. Não recompilar silenciosamente a cada promoção.
- Identificar artefatos por versão e digest/hash; registrar código de origem, versão do build, dependências, plataforma, configurações relevantes e resultados de validação. Usar atestação ou assinatura quando exigida; verificar origem confiável e vínculo ao artefato antes de consumo.
- Distinguir cache descartável, artefato intermediário, candidato de release e artefato efetivamente distribuído/implantado. Tags mutáveis não substituem identidade imutável. Não sobrescrever versão publicada com conteúdo diferente.
- Definir ambientes conforme necessidade: teste isolado, integração, pré-produção e produção são exemplos, não topologia obrigatória. Documentar diferenças de configuração e limitações de fidelidade. Usar dados sintéticos e restringir efeitos conforme o [padrão de testes](testing-strategy.md).
- Publicar ou implantar somente quando gates aplicáveis estiverem válidos e autorização de ambiente estiver registrada. Separar identidade que constrói da identidade que promove, conforme risco. Em distribuição de bibliotecas ou aplicativos, verificar pacote e avisos antes da disponibilização; publicação pode ser irreversível para consumidores.
- Não acionar deploy por varredura periódica, geração de relatório, atualização de baseline ou simples criação de PR. Ambientes efêmeros de preview podem ser provisionados por política própria, com isolamento, recursos limitados e descarte.

### Promoção, verificação e recuperação

Escolher estratégia proporcional: substituição direta em ambientes de baixo risco, rolling update, canary ou blue-green quando arquitetura, observabilidade e capacidade de reversão justificarem. Não impor orquestrador de containers nem número de ambientes.

Antes de promover, verificar identidade e integridade, configuração, compatibilidade de contratos e dados, capacidade, dependências, autorização e plano de recuperação. Serializar promoções concorrentes ao mesmo alvo ou adotar controle equivalente; não permitir que uma execução antiga sobrescreva versão mais recente sem decisão explícita. Registrar início, ambiente, versão anterior, versão nova, responsável e resultado.

Após promover, verificar saúde, readiness quando aplicável, smoke autorizado, métricas e jornadas críticas em janela definida. Não confundir processo iniciado com entrega bem-sucedida. Se critérios falharem, interromper avanço e avaliar recuperação; rollback automático só quando previamente autorizado, seguro e testado.

- Preservar artefato e configuração anteriores, verificar compatibilidade de banco, contratos e estado persistido. Reverter binário não reverte dados nem efeitos externos.
- Em migrações incompatíveis, planejar etapas compatíveis, recuperação de dados e, quando rollback não for seguro, correção adiante. Backups, restaurações e operações destrutivas exigem autorização apropriada.
- Revalidar após recuperação, registrar incidente e evidências, comunicar responsáveis e definir nova tentativa. Não reintroduzir vulnerabilidade ou versão sem direitos de distribuição sem decisão competente.
- Para artefatos já distribuídos, avaliar substituição por nova versão, retirada quando possível e comunicação aos consumidores; não presumir recuperação de todas as cópias externas.

## Segurança da automação

- Princípio de menor privilégio por job e ambiente; preferir identidade federada ou credenciais de curta duração quando suportadas. Separar leitura, publicação e deploy. Não colocar segredos no código, parâmetros públicos, logs, imagens ou relatórios.
- Tratar código de PR, especialmente de forks, como não confiável. Não executar conteúdo controlado pelo contribuinte em contexto privilegiado que disponibilize segredos, escrita no repositório ou credenciais de infraestrutura. Em GitHub Actions, distinguir pull_request e pull_request_target; não fazer checkout e execução de código não confiável no contexto privilegiado do segundo.
- Isolar executores, limpar ambiente entre execuções e restringir rede, volumes e acesso ao host. Avaliar risco de runners persistentes e de builds com privilégios elevados. Não reutilizar cache produzido por origem não confiável em job privilegiado sem controles adequados.
- Fixar versões de ações, plugins, imagens e ferramentas de terceiros (SHA/digest quando disponível); conferir origem e integridade. Atualizar conforme política de dependências. Revisar alterações de pipeline como código, com responsáveis e aprovações proporcionais ao risco.
- Validar entradas e parâmetros; evitar interpolar texto de PR ou dados não confiáveis diretamente em comandos. Redigir relatórios e controlar permissões de download. Revisar permissões e identidades periodicamente.
- Não permitir que aprovação de gate seja produzida por código não confiável sem validação independente do mecanismo de controle. Proteger definição de checks obrigatórios, políticas, configurações e capacidade de publicação contra alterações não autorizadas.

## Arquiteturas de pipeline

| Contexto | Arquitetura possível | Critério de escolha |
| --- | --- | --- |
| Projeto pequeno, uma unidade de build | CI hospedada com jobs de build, teste e gate; publicação separada | Menor custo operacional, feedback rápido e recursos suficientes |
| Monorepo ou vários módulos | Orquestração por grafo, jobs paralelos e consolidação | Inventário confiável, dependentes afetados, controle de concorrência |
| Builds especializados ou de longa duração | Orquestrador central e executores especializados/efêmeros | Necessidades de hardware, isolamento, rede, custo ou escala |
| Vários ambientes e entregas coordenadas | Pipeline de promoção separado, registro de artefatos e gates por ambiente | Rastreabilidade, segregação de permissões e impacto operacional |

Exemplos de ferramentas, não requisitos: GitHub Actions ou GitLab CI/CD para workflows integrados; Jenkins para orquestração e execução configuráveis; Cloud Build ou outros serviços de build gerenciado como executores ou pipelines independentes. Uma plataforma pode acumular papéis; não é obrigatório combinar produtos. Avaliar suporte, manutenção, custo, credenciais, isolamento, filas, timeouts, observabilidade, capacidade de repetição e retenção.

Em arquitetura distribuída, definir contrato entre orquestrador e executor (identidade da execução, revisão, escopo, parâmetros permitidos, prazo, status terminal, referência do relatório e versão/digest do artefato). Tratar cancelamento, timeout e perda de conexão; não declarar sucesso pelo simples disparo de outro job. Propagar a identidade do candidato, não baixar automaticamente o último artefato disponível. Os exemplos executáveis pertencem aos [workflows](../workflows/README.md) e perfis específicos; este padrão não instala infraestrutura.

## Evidências e retenção

Registrar, conforme aplicabilidade: identificador da execução/tentativa, gatilho, commit e branch, escopo esperado/executado, versão da configuração e política, ferramentas, bases de dados, entradas, ambiente, início/fim, estado técnico, resultado dos gates, relatórios, exceções, aprovadores e artefatos/digests. Para entrega, registrar ambiente, autorização, versão anterior/nova, verificações posteriores e eventual recuperação.

- Preservar resultados originais, inclusive falhas, e relacionar retries. Não usar uma nova execução para apagar evidências relevantes.
- Armazenar artefatos e evidências com controle de acesso, integridade e identificação estável. Definir retenção por finalidade e ciclo de vida; prazos de logs de CI podem ser menores que os de release, auditoria e recuperação. Aplicar também critérios do [padrão de compliance e SBOM](license-compliance.md).
- Preservar artefatos ainda suportados, referências vigentes, evidências de auditoria e incidentes conforme política e obrigações aplicáveis. Testar recuperação; não depender exclusivamente de links temporários da CI.
- Observar tempo de fila e execução, falhas técnicas, instabilidade, regressões, sucesso das entregas e tempo de recuperação. Usar métricas para melhorar o processo, sem substituir investigação ou incentivar aprovação artificial.

## Alternativas e exceções

Projetos sem deploy podem ter CI e publicação manual aprovada. Projetos pequenos podem manter pipeline único com estágios e permissões segregadas, sem plataforma de orquestração adicional. Sistemas críticos podem exigir aprovação independente, validações adicionais e promoção progressiva. Adotar controles conforme risco; registrar lacunas e responsáveis, não confundir simplificação com ausência de controles essenciais.

Exceções devem ser específicas, autorizadas, versionadas, com evidência, risco residual, validade e revisão. Não contornar falha técnica, ausência de evidência ou credenciais e direitos insuficientes por conveniência. Emergências exigem fluxo autorizado, controles mínimos e revalidação posterior. Nenhum padrão concede autorização automática para alterar ambientes reais.

## Validação

Usar o [checklist de CI/CD](../checklists/ci-cd.md). Validar pipeline inicialmente em contexto isolado, incluindo execução bem-sucedida, violação de gate, timeout, relatório ausente, job obrigatório ignorado, execução concorrente, candidato incorreto, autorização ausente e recuperação simulada. Validar controles de permissão sem usar credenciais reais de produção em fixtures. A configuração executável e o teste de recuperação dependem do projeto.

## Referências públicas

- [Martin Fowler: Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) — integração frequente e feedback.
- [Continuous Delivery](https://continuousdelivery.com/) — princípios de entrega contínua.
- [GitHub Actions: segurança](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) — permissões, conteúdo não confiável e ações de terceiros.
- [GitHub Actions: ambientes de deployment](https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment) — gates e permissões por ambiente.
- [GitLab: CI/CD pipelines](https://docs.gitlab.com/ci/pipelines/) — arquitetura de pipeline.
- [Jenkins: Pipeline](https://www.jenkins.io/doc/book/pipeline/) — orquestração como código.
- [Cloud Build: visão geral](https://cloud.google.com/build/docs/overview) — execução gerenciada de builds.
- [SLSA](https://slsa.dev/spec/) — proveniência e integridade de supply chain.
- [NIST: Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf) — práticas de desenvolvimento e proteção de artefatos.

Voltar ao [catálogo de padrões](README.md).
