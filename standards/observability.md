# Observabilidade de software

**Nível:** recomendado para adoção da estratégia; obrigatório para controles definidos pelo projeto quando adotados.

**Aplicabilidade:** aplicações, serviços, bibliotecas, clientes web e móveis, workers, jobs agendados e componentes de infraestrutura relevantes à entrega. Adaptar à arquitetura, criticidade, privacidade e custo.

**Maturidade:** padrão documentado, exemplos fictícios e checklist; nenhuma instrumentação, coleta ou alerta implantado em projeto consumidor.

## Objetivo

Permitir compreender o comportamento de um sistema a partir de sinais observáveis, detectar degradações relevantes ao usuário e investigar causas com evidências correlacionáveis. Monitoramento verifica condições conhecidas; observabilidade também apoia perguntas não previstas, sem exigir coleta indiscriminada.

## Responsabilidades e seleção de sinais

O responsável técnico define jornadas críticas, contrato de telemetria, objetivos de serviço, limites de custo e responsáveis por resposta. A equipe que opera o serviço mantém dashboards, alertas e procedimentos de diagnóstico. A autoridade competente define requisitos de privacidade, retenção e acesso. O autor instrumenta mudanças relevantes; o revisor confere semântica, cobertura, segurança e custo.

| Sinal | Uso principal | Limitação |
| --- | --- | --- |
| Logs estruturados | Eventos discretos, erros, decisões técnicas e diagnóstico | Volume e dados sensíveis; não são automaticamente métricas confiáveis |
| Métricas | Tendências, taxas, distribuições e objetivos de serviço | Agregação perde detalhes; cardinalidade e amostragem afetam interpretação |
| Traces distribuídos | Caminhos, dependências e latências de operações | Cobertura e sampling limitam reconstrução; não representam todas as operações |
| Eventos de negócio operacionais | Resultado de jornadas e etapas relevantes | Definir semântica e evitar duplicidade; não substituir registros transacionais |
| Verificações sintéticas | Disponibilidade e comportamento visto de fora | Cobrem apenas alvos, horários e cenários definidos |

Começar pelas perguntas operacionais: o usuário consegue concluir a jornada? Qual componente degrada? A falha ocorreu após uma mudança? Qual capacidade está próxima do limite? Escolher sinais que permitam responder; não coletar todos os campos por padrão. Separar telemetria operacional de trilhas de auditoria, dados analíticos e registros de negócio que exigem garantias próprias.

## Instrumentação e contrato de telemetria

Preferir OpenTelemetry (OTel) quando houver suporte adequado, pela interoperabilidade de APIs, SDKs, convenções semânticas, propagação e protocolo OTLP. Não é obrigatório usar um backend específico; OpenTelemetry não é, por si só, um armazenamento ou sistema de alertas.

- Usar instrumentação automática para fronteiras suportadas (HTTP, RPC, banco, mensageria etc.) e manual para operações de domínio que não sejam representadas adequadamente. Conferir duplicidade antes de adicionar spans ou métricas manuais.
- Centralizar configuração de inicialização no ponto de composição da aplicação. Bibliotecas devem usar APIs apropriadas de instrumentação sem impor exportador, credenciais ou ciclo de vida do SDK ao consumidor. Evitar duas inicializações concorrentes ou instrumentação sobreposta.
- Definir serviço, versão, ambiente e identidade de instância quando necessária. Adotar atributos e unidades das convenções semânticas compatíveis com a versão utilizada; versionar contrato e planejar mudanças de nomes, unidades e dimensões.
- Registrar versões do SDK, agentes, integrações, convenções e coletores. Usar dependências estáveis compatíveis, BOM ou mecanismo equivalente conforme [gestão de dependências](dependency-management.md). Verificar maturidade e suporte de cada sinal por linguagem, framework e versão; não assumir paridade.
- Definir instrumentação proporcional ao risco e à plataforma. Em aplicações web/móveis, considerar consumo de rede, bateria, execução offline, consentimento e exposição de identificadores; não embutir credenciais privilegiadas no cliente.
- Telemetria não deve comprometer a operação principal. Configurar filas limitadas, timeouts, batching, política de descarte e encerramento controlado quando aplicável. Falhas de exportação devem ser observáveis sem recursão de logs nem espera indefinida. Registros de auditoria com requisitos de durabilidade exigem processo separado.

### Logs estruturados

Preferir estrutura consultável (por exemplo, JSON) e campos consistentes. Evitar construir mensagens por concatenação de dados livres; campos previsíveis facilitam filtros e correlação.

| Campo | Exemplo fictício |
| --- | --- |
| timestamp | 2027-01-01T12:00:00Z |
| severity | WARN |
| service.name | catalog-api |
| service.version | 2.1.0 |
| deployment.environment.name | test |
| event.name | catalog.lookup.timeout |
| trace_id / span_id | Identificadores gerados pelo contexto ativo, quando disponíveis |
| message | Consulta ao catálogo excedeu o prazo |
| error.type | timeout |

Usar representação e nomes adequados ao formato e SDK; campos de recurso, corpo do log e identificadores do modelo OTel podem ser exportados separadamente. Registrar horário com fuso ou UTC e sincronizar relógios quando aplicável. Classificar níveis conforme impacto e ação esperada: DEBUG para diagnóstico temporário, INFO para eventos úteis, WARN para condição degradada ou recuperável, ERROR para falha relevante. Não usar ERROR indiscriminadamente nem registrar a mesma exceção em todas as camadas. Distinguir falha esperada de negócio de erro técnico. Stack traces devem ser úteis e revisados quanto a dados sensíveis.

### Métricas

Escolher instrumentos segundo semântica, não apenas conveniência do dashboard.

| Instrumento | Exemplo |
| --- | --- |
| Counter | Total acumulado de operações concluídas ou erros |
| UpDownCounter | Número de trabalhos ativos quando aumentos e reduções são registrados |
| Gauge / instrumento observável adequado | Ocupação medida de uma fila ou recurso |
| Histogram | Distribuição da duração de operações e tamanho de respostas |

Documentar nome, unidade, descrição, atributos, agregação, temporality quando relevante e fonte. Para taxas, considerar intervalos, resets, reinícios e volume. Para latência, preferir distribuições adequadas a SLOs e percentis; não calcular percentil global pela média dos percentis de instâncias. Não confundir média com experiência de cauda.

Adotar RED (Rate, Errors, Duration) para operações orientadas a requisições e USE (Utilization, Saturation, Errors) para recursos quando úteis. Observar tráfego, erros, latência e saturação, sem impor todos os indicadores a todos os componentes. Usar dimensões limitadas, como rota normalizada, método, classe de resultado, serviço e ambiente. IDs de usuários, pedidos, requisições, traces, URLs completas e mensagens livres não devem ser labels de métricas por padrão. Limitar combinações de dimensões e tratar overflow e séries descartadas.

### Tracing distribuído e correlação

Propagar contexto de tracing pelos transportes suportados, preferindo W3C Trace Context em HTTP e mecanismos compatíveis em mensageria/RPC. Usar propagadores da biblioteca e extrair/injetar contexto nas fronteiras; não gerar novo trace a cada chamada interna se houver contexto válido. Validar entradas não confiáveis e aplicar política de fronteira entre organizações ou tenants. Baggage não é mecanismo de autenticação nem local para dados pessoais ou segredos.

- Nomear spans por operação estável, usando rota normalizada em vez de identificador de entidade. Registrar duração, tipo de operação, resultado, erros relevantes e atributos controlados. Fechar spans inclusive em falhas e preservar contexto em tarefas assíncronas.
- Em mensageria, tratar produção e consumo, retries, processamento em lote e relações causais conforme convenções aplicáveis. Usar links entre spans quando a relação não for adequadamente representada como pai/filho. Não presumir que uma fila preserve automaticamente contexto.
- Associar logs a trace/span ativos quando houver; usar identificador de correlação operacional independente quando necessário para processos longos ou contextos sem trace. Não usar identificador recebido como prova de identidade, autorização ou integridade.
- Quando backend e instrumentação suportarem, exemplars podem relacionar amostras de métricas a traces sem adicionar trace_id como dimensão de toda série. Nem todo log ou exemplar terá trace disponível, especialmente com sampling, expiração ou falha de exportação.
- Head sampling reduz custo antes de conhecer resultado final; tail sampling permite decisão após observar spans recebidos, mas exige capacidade, janela e roteamento coerente dos spans do mesmo trace. Registrar política, perdas e viés; não prometer captura integral de todos os erros. Não calcular SLI de disponibilidade usando somente traces amostrados de forma enviesada.

## Exemplo fictício de fluxo e correlação

A tabela representa um fluxo lógico de telemetria, não uma topologia obrigatória. Um cliente consulta um catálogo; a API chama um serviço de inventário. Ambos usam contexto propagado. Cada etapa produz sinais com identidade do serviço, versão e ambiente.

| Etapa | Telemetria | Correlação |
| --- | --- | --- |
| 1. Cliente → API de catálogo | Span servidor, contador de operações e histograma de duração | Contexto recebido válido ou novo trace |
| 2. API → serviço de inventário | Span cliente e span servidor remoto | Propagação de contexto; mesma identidade de trace quando apropriado |
| 3. Inventário responde com timeout | Span com resultado de falha, métrica de erro, log estruturado útil | Trace e span ativos; classe de erro sem dados pessoais |
| 4. Aplicações → SDK/exportador | Batching e envio de logs, métricas e spans suportados | Recursos, timestamps e identificadores preservados |
| 5. SDK → Collector opcional | Recepção, processamento, filtragem, batching, sampling conforme sinal e exportação | Redação e roteamento antes do destino; observar perdas |
| 6. Destinos de observabilidade | Séries, logs e traces consultáveis, dashboards e regras de alerta | Filtrar por serviço/ambiente/versão e correlacionar por trace quando disponível |

Um operador começa pelo SLI de erros do catálogo, delimita janela e versão, investiga traces lentos/amostrados e logs associados, identifica a dependência degradada e verifica se a alteração coincide com promoção recente. Uma correlação temporal não prova causalidade: validar hipóteses com evidência adicional.

O OpenTelemetry Collector é opcional: pode receber, processar e exportar sinais, inclusive em arquitetura agente/gateway. Definir capacidade, limites de memória, filas, retries, autenticação, transporte protegido e monitoramento do próprio pipeline. Nem todo receiver, processor ou exporter suporta todos os sinais; validar compatibilidade por versão. Projetos menores podem exportar diretamente a destino autorizado; evitar topologia adicional sem benefício. Não depender de armazenamento remoto para o funcionamento de uma requisição normal.

## SLIs, SLOs e alertas

SLI (Service Level Indicator) mede um aspecto do serviço; SLO (Service Level Objective) define alvo e janela; SLA é compromisso formal quando existente, com condições próprias. Escolher indicadores da experiência do usuário, não apenas da infraestrutura. Definir população elegível, numerador, denominador, exclusões, fonte, unidade, janela, agregação e responsável. Não classificar todo HTTP 4xx ou resultado de negócio como indisponibilidade sem considerar o contrato.

Exemplo ilustrativo: SLO de 99,9% de operações elegíveis bem-sucedidas em janela móvel de 30 dias. Se houver 100.000 operações elegíveis, o orçamento de erro correspondente é 100 falhas. Se houver 200 falhas, o SLI observado é 99,8%, consumindo 200% do orçamento dessa janela. Sem operações elegíveis ou com dados incompletos, não declarar 100% de sucesso; sinalizar estado desconhecido ou sem tráfego conforme política. O objetivo e janela são exemplos, não metas universais nem SLA.

Para latência, definir proporção de operações elegíveis concluídas abaixo de um limite ou outro indicador de distribuição adequado; usar limites, buckets e fontes consistentes. Para processamento assíncrono, observar idade de fila, atraso de ponta a ponta, sucesso final e backlog. Para jobs periódicos, observar execução esperada, início, término, sucesso, duração e atraso de atualização; ausência de execução não equivale a execução bem-sucedida.

### Alertas acionáveis

Definir alerta com condição, janela, severidade, serviço, impacto, responsável, canal, procedimento de diagnóstico (runbook), critérios de recuperação e tratamento de dados ausentes. Preferir alertar sintomas relevantes ao usuário e usar causas como apoio ao diagnóstico ou alertas preventivos comprovadamente acionáveis.

| Situação | Estratégia ilustrativa |
| --- | --- |
| Consumo acelerado de orçamento de erro | Alertas por burn rate em janelas curta/longa; calibrar com SLO e capacidade de resposta |
| Latência ou fila degradada | Limite sustentado com volume mínimo e contexto de impacto |
| Job esperado sem sucesso | Verificar agenda, tolerância, execução concluída e dependências; distinguir ausência de telemetria |
| Falha de coleta | Alertar perda de sinais, exporter/collector indisponível ou dados atrasados; não interpretar ausência como saúde |
| Capacidade próxima de saturação | Notificar com antecedência útil para ação e tendência |

Burn rate é a taxa de consumo do orçamento de erro relativa ao ritmo permitido pelo SLO; considerar janelas e volume para reduzir ruído. Não definir thresholds universais. Agrupar e deduplicar notificações, evitar cascatas de alertas, usar silêncios temporários com responsável e expiração. Manter regras versionadas, revisar falsos positivos, alertas sem ação, escalonamento e capacidade de resposta. Um alerta não autoriza automaticamente executar ações destrutivas ou deploy.

Dashboards devem responder a perguntas operacionais, mostrar unidades, janela, versão/ambiente e qualidade dos dados. Correlacionar eventos de deploy e mudanças de configuração conforme [CI/CD](ci-cd.md) e [gestão de releases](release-management.md). Não confundir disponibilidade do processo com saúde da jornada. Em incidentes, registrar hipótese, evidências, impacto conhecido, mitigação autorizada, verificação de recuperação e ações posteriores.

## Privacidade, retenção e custos

- Minimizar coleta na origem; usar listas de atributos permitidos e evitar corpos de requisição/resposta, headers de autorização, cookies, tokens, senhas, dados pessoais, parâmetros SQL e conteúdo livre por padrão. Redigir ou remover dados antes da exportação; filtros no Collector são defesa complementar, não justificativa para coleta indevida.
- Controlar acesso por finalidade, ambiente e tenant; proteger transporte e armazenamento, credenciais e destinos. Não confiar em campos de telemetria fornecidos pelo cliente para segregação de acesso. Avaliar transferência e requisitos de privacidade com autoridade competente; não enviar dados privados a serviços externos sem autorização.
- Pseudonimização ou hash não garantem anonimato; avaliar possibilidade de reidentificação e restringir coleta. Não incluir dados sensíveis em baggage, nomes de spans, labels, exemplars ou metadados de recursos. Tratar exposição como incidente conforme [segurança de software](software-security.md).
- Definir retenção por sinal, finalidade, necessidade de investigação, obrigações, acesso e custo. Por exemplo, logs diagnósticos por 14 dias, traces por 7 dias e métricas agregadas por 90 dias podem ser ponto inicial ilustrativo, sujeito a validação e aprovação. Dados brutos, agregados e trilhas de auditoria podem ter prazos distintos; preservar evidências necessárias a incidentes e obrigações em acesso restrito, sem retenção indiscriminada. Definir expiração e descarte autorizado.
- Estimar custo por volume ingerido, séries ativas, amostras, atributos, armazenamento, consultas, egress e infraestrutura. Aplicar limites de cardinalidade, sampling, níveis de log, batching, agregação e redução de dimensões; monitorar descartes e efeito sobre indicadores. Não reduzir custo removendo sinais críticos sem avaliação e evidência.

## Ferramentas e alternativas

| Papel | Exemplos não exaustivos |
| --- | --- |
| Instrumentação | OpenTelemetry SDKs, agentes e integrações de framework conforme linguagem |
| Recepção/processamento | OpenTelemetry Collector ou serviço compatível |
| Métricas | Prometheus ou backend gerenciado compatível |
| Logs | Loki, OpenSearch ou serviço gerenciado |
| Traces | Jaeger, Tempo ou backend compatível |
| Visualização e alertas | Grafana, Alertmanager ou serviço equivalente |

Escolher segundo suporte a protocolos, sinais, atributos, cardinalidade, consultas, retenção, segurança, disponibilidade, manutenção e custo. Não impor a combinação da tabela nem exigir todos os sinais em aplicações pequenas. Uma biblioteca pode fornecer instrumentação opcional sem operar backend; uma aplicação simples pode começar com logs e métricas de jornada, documentando lacunas de diagnóstico. Configurações executáveis, integrações específicas de linguagem e dimensionamento pertencem aos perfis tecnológicos e ao projeto.

## Validação e evolução

Usar o [checklist de observabilidade](../checklists/observability.md). Testar em ambiente isolado e autorizado, com dados sintéticos: sucesso, falha, timeout, concorrência, propagação assíncrona quando aplicável, exportação indisponível, ausência de dados, atributo sensível, cardinalidade excessiva e alerta/recuperação. Verificar sinais no destino, não apenas que o SDK inicializou. Comparar latência, CPU, memória e volume com critérios definidos; registrar versão, escopo, configuração, evidência, perdas e limitações. Usar [testes proporcionais ao risco](testing-strategy.md), sem gerar carga ou efeitos indevidos em produção.

Adotar incrementalmente: identidade e sinais mínimos de jornada, correlação, dashboards, alertas, objetivos de serviço e ajuste de custo. Revisar cobertura, qualidade e necessidade após mudanças relevantes; registrar exceções, responsáveis, prazo e reavaliação. A ausência de telemetria não prova ausência de falha.

## Referências públicas

- [OpenTelemetry: conceitos](https://opentelemetry.io/docs/concepts/) — sinais e componentes.
- [OpenTelemetry: convenções semânticas](https://opentelemetry.io/docs/specs/semconv/) — nomes, atributos e unidades.
- [OpenTelemetry: Collector](https://opentelemetry.io/docs/collector/) — recepção, processamento e exportação.
- [OpenTelemetry: sampling](https://opentelemetry.io/docs/concepts/sampling/) — estratégias de amostragem.
- [OpenTelemetry: tratamento de dados sensíveis](https://opentelemetry.io/docs/security/handling-sensitive-data/) — minimização e remoção de atributos.
- [W3C Trace Context](https://www.w3.org/TR/trace-context/) — propagação de contexto.
- [Prometheus: práticas de instrumentação](https://prometheus.io/docs/practices/instrumentation/) — métricas e cardinalidade.
- [Google SRE Workbook: implementação de SLOs](https://sre.google/workbook/implementing-slos/) — indicadores e objetivos.
- [Google SRE Workbook: alertas por SLO](https://sre.google/workbook/alerting-on-slos/) — burn rate e janelas.
- [Prometheus: Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/) — agrupamento e roteamento.

Voltar ao [catálogo de padrões](README.md).
