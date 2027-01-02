# Checklist de observabilidade de software

Roteiro de implantação, revisão e auditoria do [padrão de observabilidade](../standards/observability.md).

**Registro:** serviço, versão, ambiente, commit/artefato, responsável, configuração, ferramentas/versões, política de acesso e evidências.

**Estados:** implementado (configuração e execução verificadas), parcial, ausente, não aplicável (justificar) ou não verificado. Registrar lacunas, risco, ação, responsável e prazo.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Jornadas e sinais | Operações críticas, perguntas de diagnóstico e sinais necessários | Todos |
| [ ] Contrato de instrumentação | Identidade, versão, ambiente, convenções, unidades e configuração | Telemetria |
| [ ] Logs | Estrutura, níveis, eventos úteis e ausência de dados sensíveis | Quando adotados |
| [ ] Métricas | Instrumentos, agregação, dimensões limitadas e resets | Quando adotadas |
| [ ] Traces | Spans, propagação, async e sampling verificados | Quando adotados |
| [ ] Correlação | Evidências correlacionáveis e limitações de amostragem/retenção | Múltiplos sinais |
| [ ] Pipeline | Exportação, limites, falhas, perdas, isolamento e saúde da coleta | Telemetria |
| [ ] SLIs/SLOs | População, fórmula, janela, objetivo, fonte e ausência de dados | Jornadas críticas |
| [ ] Alertas | Condição, janela, impacto, responsável, runbook e recuperação | Quando adotados |
| [ ] Privacidade | Campos permitidos, redação na origem, acesso e transporte | Todos |
| [ ] Retenção | Prazos aprovados por finalidade, preservação e descarte | Telemetria |
| [ ] Custo/cardinalidade | Volume, séries, orçamento, limites e efeito de sampling | Telemetria |
| [ ] Validação | Cenários sintéticos no destino, falhas de coleta e overhead | Instrumentação |
| [ ] Evolução | Responsáveis, revisão de alertas, cobertura, exceções e custos | Todos |

## Casos ilustrativos

| Caso | Resultado esperado |
| --- | --- |
| Operação bem-sucedida e timeout | Sinais com semântica correta, duração e resultado distinguíveis |
| Chamada entre serviços | Contexto propagado, relação verificável entre spans e logs |
| Processamento assíncrono | Relação causal preservada quando aplicável; retries não confundidos com sucesso final |
| Destino indisponível | Operação principal preservada conforme política, limites e perda observáveis |
| Atributo sensível sintético | Não exportado; evidência de filtragem sem expor o valor |
| Identificadores únicos em alta cardinalidade | Não utilizados como labels; limites de séries e descartes verificados |
| SLI sem denominador ou sem dados | Estado desconhecido/sem tráfego, sem falso 100% |
| Degradação simulada | Alerta recebido pelo responsável, runbook e recuperação verificados |
| Job esperado não executado | Ausência distinguida de sucesso e falha de coleta |
| Sampling e retenção | Limitações de correlação documentadas; indicadores não tratados como contagem integral de traces |

## Modelo de registro de indicador/alerta

Registrar serviço e jornada, nome do SLI, população elegível, fórmula, fonte, unidade, janela, objetivo, exclusões, tratamento de dados ausentes e responsável. Para alerta, acrescentar regra e versão, severidade, impacto, canal, runbook, agrupamento, recuperação, silêncios e última validação. Preservar apenas evidências autorizadas.

Voltar ao [catálogo de checklists](README.md).
