# Checklist de compliance de licenças e SBOM

Roteiro de adoção e auditoria do [padrão de compliance e SBOM](../standards/license-compliance.md) e da [política de licenças de terceiros](../policies/dependency-licenses.md).

**Registro:** projeto, modelo de uso/distribuição, módulo, variante, commit, artefato/digest, data, responsável, versão de ferramenta, schema, configuração, política e evidências.

**Estados:** implementado (configuração e execução comprovadas), parcial, ausente, não aplicável (justificar) ou não verificado. Registrar lacunas, risco, responsáveis e ações. Não afirmar conformidade jurídica com base apenas no checklist.

| Controle | Evidência esperada | Aplicabilidade |
| --- | --- | --- |
| [ ] Política contextual | Classificação aprovada por modelo de uso e distribuição | Todos |
| [ ] Inventário | Grafo direto/transitivo, configurações, versões e origens | Dependências |
| [ ] Assets e código incorporado | Inventário por arquivo, origem, termos e presença no artefato | Quando utilizados |
| [ ] SBOM | Formato, versão de schema, alvo, ferramenta, hash e validação | Quando adotado ou exigido |
| [ ] Cobertura | Confronto com grafo resolvido e artefato; lacunas e exclusões explícitas | Inventário automatizado |
| [ ] Identidades e relações | Componentes, versões, ocorrências e proveniência preservadas | Inventário consolidado |
| [ ] Expressões SPDX | Parser, AND/OR/WITH, alternativas registradas e testes | Expressões de licença |
| [ ] Metadados ausentes ou divergentes | Evidências, investigação e curadoria específica | Quando houver |
| [ ] Exceções | Escopo exato, justificativa, aprovador, responsável, validade | Quando houver |
| [ ] Avisos e atribuição | Textos e créditos correspondentes aos componentes entregues | Quando exigidos |
| [ ] Artefato final | Inspeção, avisos acessíveis e demais obrigações aplicáveis verificadas | Distribuição |
| [ ] CI e baseline | Execuções completas, comparação por identidade e política | Controles automatizados |
| [ ] Falha técnica | Evidência de que não aprova gate nem promove referência | Controles automatizados |
| [ ] Revisão competente | Decisões jurídicas ou contratuais necessárias registradas | Dúvidas e condições específicas |
| [ ] Retenção | Política aprovada por tipo de execução e ciclo de vida, armazenamento durável, preservação da baseline e evidências vinculadas | Todos |
| [ ] Entrega do SBOM | Critério de entrega, versão/digest, canal autorizado, integridade, acesso e revisões | Quando distribuído ou exigido |
| [ ] Segurança das evidências | Controle de acesso, revisão de dados sensíveis e descarte autorizado | Todos |

## Modelo de registro de componente

Preencher identidade, versão, origem, hash/digest quando disponível, escopo, ocorrências, consumidores, expressão declarada e detectada, conclusão técnica, evidências, obrigações, classificação, responsável e decisão. Para licença alternativa, registrar a escolha comprovada e seu fundamento; para exceção, vincular a regra, aprovação, expiração e condição de revisão. Não incluir credenciais ou dados privados em relatórios públicos.

## Casos de validação da política

Os exemplos são fictícios; o resultado concreto depende da política aprovada e dos termos demonstrados.

| Caso | Resultado a verificar |
| --- | --- |
| MIT OR Apache-2.0 | Escolha legítima compatível registrada; obrigações da alternativa selecionada verificadas |
| MIT AND BSD-3-Clause | Ambos os termos avaliados |
| GPL-2.0-only WITH Classpath-exception-2.0 | Exceção preservada e avaliada com a licença |
| Expressão inválida ou licença desconhecida | Revisão necessária, sem aprovação automática |
| Mesmo nome com versões ou origens distintas | Identidades preservadas |
| Exceção expirada | Regra vigente aplicada, sem renovação implícita |
| Aviso exigido ausente do pacote final | Controle de distribuição não aprovado |
| SBOM inválido ou resolução parcial | Falha técnica; referência anterior preservada |
| Artefato ainda suportado com prazo de CI expirado | Evidências duráveis preservadas conforme política de ciclo de vida |
| SBOM revisado por correção de metadado | Histórico e vínculo ao mesmo digest preservados; destinatário autorizado consegue acessar a revisão |

Voltar ao [catálogo de checklists](README.md).
