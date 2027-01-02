# Segurança de software: SAST, SCA e segredos

**Nível:** recomendado para adoção da estratégia; obrigatório para os controles definidos pelo projeto quando adotados. Requisitos legais, contratuais e de segurança aplicáveis prevalecem.

**Aplicabilidade:** código-fonte, dependências, scripts, configurações, imagens e artefatos de software, conforme tecnologia, distribuição e risco.

**Maturidade:** padrão documentado; ferramentas e políticas exemplificadas, sem implantação de scanners ou homologação em projetos consumidores.

## Objetivo

Detectar e tratar vulnerabilidades e exposições de credenciais ao longo do desenvolvimento, com resultados confiáveis, rastreáveis e proporcionais ao risco. A segurança deve acompanhar a evolução do software, inclusive quando não há novos commits.

## Requisitos e responsabilidades

| Controle | Finalidade | Limite principal |
| --- | --- | --- |
| SAST (Static Application Security Testing) | Identificar padrões inseguros, fluxos de dados e defeitos no código próprio | Cobertura depende de linguagem, regras, análise de fluxo e configuração |
| SCA (Software Composition Analysis) | Identificar componentes e vulnerabilidades conhecidas em dependências diretas e transitivas | Identificação e alcance podem ser incompletos; vulnerabilidades desconhecidas não são detectadas |
| Secrets scanning | Detectar possíveis credenciais e outros segredos no código, diffs e histórico | Padrões, entropia e validação não garantem detectar todo segredo |
| Análise de imagem e configuração (complementar) | Avaliar pacotes do sistema, artefatos distribuídos e configurações inseguras | Escopo varia por tipo de artefato e ferramenta |

Análise estática de qualidade e testes são complementares, conforme [qualidade de código](code-quality.md) e [estratégia de testes](testing-strategy.md). Segurança não se resume aos três scanners: avaliação de ameaças, revisão de autorização, configuração, testes dinâmicos autorizados, segurança do pipeline e resposta a incidentes são necessários conforme contexto. A análise de vulnerabilidades em componentes não substitui compliance de licenças nem inventário de distribuição; esses controles serão detalhados separadamente.

O responsável técnico define escopo, ferramentas, políticas e responsáveis pelos achados. O autor corrige e revalida; o revisor verifica evidências e impacto; o responsável autorizado pela segurança aceita exceções e coordena incidentes. Evitar que o próprio autor aprove sozinho exceções relevantes. A decisão de risco não cabe exclusivamente a um scanner ou agente de IA.

## Seleção de ferramentas

Avaliar suporte real a linguagens, frameworks, módulos, manifestos, lockfiles, artefatos, histórico Git, cobertura de regras e fontes de dados. Conferir licença, edição, requisitos de compilação, formatos de relatório, códigos de saída, manutenção, acesso a rede, tratamento de dados, custo, desempenho, capacidade de reprodução e atualização. Preferir versões estáveis compatíveis, fixadas ou resolvidas de forma reproduzível.

| Controle | Exemplos | Critério de aplicação |
| --- | --- | --- |
| SAST | Semgrep, CodeQL | Regras adequadas à linguagem; cobertura de análise conforme edição e modo de build |
| Análise estática Android (complementar) | MobSF; SAST de Java/Kotlin compatível | Inspeção do pacote APK, manifesto, recursos e código disponível; verificar variantes e limites de análise |
| SCA | OWASP Dependency-Check, OSV-Scanner, Trivy | Identificação de componentes e advisories conforme ecossistema e alvo |
| SCA por ecossistema | npm audit, pip-audit | Dependências resolvidas e fontes suportadas; verificar escopo e limitações |
| Segredos | Gitleaks, secret scanning da plataforma Git quando disponível | Regras, histórico alcançável, proteção no push e tratamento seguro dos resultados |
| Imagens | Trivy ou scanner equivalente | Analisar o artefato efetivamente distribuído, identificado por digest quando disponível |
| IaC (Infrastructure as Code) | Trivy misconfiguration | Configurações suportadas, como Terraform, Dockerfile, Kubernetes e Helm; verificar módulos e valores resolvidos |
| DAST (Dynamic Application Security Testing) | ZAP para aplicações web e APIs | Alvo em execução, escopo e autorização explícitos; avaliar autenticação, cobertura e efeitos |

A matriz é ilustrativa, não uma homologação de versões ou combinação obrigatória. Ferramentas podem cobrir vários controles; evitar duplicação sem ganho de cobertura e preservar a origem de cada achado. Configurar regras, entradas e escopos conforme documentação da versão adotada. Não executar scanners com credenciais ou acesso de escrita desnecessários. Avaliar a autorização antes de enviar código, dependências ou relatórios a um serviço externo.

### Controles especializados por contexto

- **Android e outras aplicações móveis:** combinar SAST compatível com as linguagens do projeto e inspeção do artefato distribuído. MobSF é uma opção de análise estática de APK; avaliar manifesto, permissões, armazenamento, configurações de rede, componentes exportados e bibliotecas. Registrar variante, versão e identidade do artefato. Regras de código-fonte e inspeção do pacote são complementares; nenhuma delas comprova o comportamento em runtime. Usar OWASP MAS/MASTG como referência para selecionar verificações específicas e testes dinâmicos autorizados.
- **IaC:** analisar definições e, quando pertinente e suportado, planos ou manifests renderizados antes da integração ou disponibilização. Verificar cobertura de módulos, parâmetros e políticas, incluindo valores não resolvidos. O relatório estático não representa necessariamente a configuração efetiva do ambiente implantado; avaliar divergências por controles apropriados e autorizados. Não executar apply ou alterar infraestrutura como efeito do scanner.
- **DAST:** avaliar interfaces e comportamento de uma aplicação em execução, em ambiente isolado e expressamente autorizado. Definir alvos permitidos, fluxos autenticados, limites de carga, dados sintéticos, exclusões, responsabilidade e critérios de interrupção. ZAP é uma alternativa para web e APIs; distinguir observação passiva de verificações ativas, que podem produzir efeitos. Não executar varreduras ativas em produção ou terceiros sem autorização específica e avaliação de impacto. Registrar versão do alvo, cobertura real e limitações; ausência de achados não demonstra cobertura de todos os caminhos nem substitui SAST, SCA ou revisão de regras de negócio.

A seleção acima é ilustrativa. SAST, SCA e segredos são o foco deste padrão; a configuração executável, regras especializadas de segurança móvel, planos de testes dinâmicos e políticas IaC específicas serão detalhados nos perfis tecnológicos ou padrões especializados conforme necessidade. Não declarar esses controles implantados apenas pela menção de uma ferramenta.

## Escopo e frequência de execução

| Momento | Estratégia |
| --- | --- |
| Desenvolvimento local | Verificações rápidas, inclusive prevenção de segredos antes do commit |
| PR | Detectar novos riscos, validar alterações de dependências e contratos; examinar grafo completo quando necessário |
| Linha de integração | Análise completa do commit integrado e registro de referência comparável |
| Periodicamente | Reavaliar todos os módulos e versões suportadas pertinentes, atualizar bases e identificar vulnerabilidades publicadas após a última alteração |
| Antes de release | Validar código, dependências resolvidas e artefatos candidatos conforme risco; associar evidência ao SHA e artefato |

A análise incremental não substitui a análise completa. Uma alteração pequena pode afetar o fluxo de dados ou a resolução de dependências em outros módulos. Secrets scanning deve considerar commits da alteração, não apenas o estado final dos arquivos; uma credencial adicionada e removida no mesmo conjunto de commits continua potencialmente exposta. Analisar histórico alcançável e referências relevantes na avaliação inicial e nas revisões periódicas conforme política; checkout raso não representa todo o histórico.

Distinguir revisão de fontes, dependências de build/teste, dependências de runtime e conteúdo realmente distribuído. Em monorepos, inventariar componentes e considerar consumidores afetados. Não declarar cobertura de módulos, variantes ou artefatos que não foram analisados.

## Atualização de bases e reprodutibilidade

Scanners de composição dependem de fontes de vulnerabilidades, como advisories de fornecedores, bases por ecossistema, OSV ou NVD, conforme ferramenta. Algumas ferramentas requerem atualização de banco local; outras consultam serviços durante a execução. Não presumir que todas usem a mesma base ou tenham o mesmo atraso de atualização.

- Definir frequência e tolerância de atualização segundo risco e disponibilidade da fonte. Registrar origem, versão ou identificador quando disponível, horário da atualização bem-sucedida, configuração e idade da base.
- Em análises distribuídas, reutilizar snapshot imutável e verificável quando a ferramenta permitir; separar atualização de leitura, evitar concorrência de escritores e proteger cache contra corrupção e conteúdo não confiável.
- Validar integridade e completude. Se a atualização falhar, registrar a falha; uma base anterior dentro da tolerância explícita pode servir para análise identificada como tal, mas não declarar atualização bem-sucedida. Fora da tolerância, ou sem dados suficientes, falhar o controle e repetir.
- Registrar versões de scanners e regras, inputs, escopo e bases. Não comparar resultados de regras ou fontes diferentes como se fossem equivalentes. Quando o serviço de consulta não oferecer snapshot reproduzível, registrar essa limitação e o momento da consulta.
- Não colocar chaves de API ou outros segredos em argumentos, logs ou arquivos publicados; seguir os mecanismos seguros da ferramenta e da CI.

## Detecção, triagem e remediação

![Fluxo de segurança: analisar, verificar completude, triar achados, corrigir e revalidar, documentar decisões e avaliar o gate](../diagrams/security-triage.svg)

[Fonte Mermaid do fluxograma](../diagrams/security-triage.mmd)

O fluxo começa pela validade técnica da análise. Se houver achados, confirmar aplicabilidade e prioridade, corrigir ou mitigar, documentar a não aplicabilidade com evidência ou obter aceite de risco com validade. Revalidar após correções e avaliar a política vigente; se o gate não for satisfeito, voltar à triagem. Concluir o controle não significa encerrar todos os achados advisory ou aceitos; manter acompanhamento até resolução ou revisão da exceção. Suspeitas de credenciais expostas exigem o tratamento imediato descrito adiante, sem aguardar o fluxo regular.

### Classificação de risco

Combinar severidade técnica e contexto de exposição. CVSS descreve características e severidade, não o risco completo do projeto. Registrar versão, vetor e fonte do score quando disponível; SAST pode ter severidade própria, sem CVSS. EPSS estima probabilidade de exploração de um CVE nos próximos 30 dias, não impacto nem probabilidade específica de um sistema ser comprometido. O catálogo CISA KEV informa vulnerabilidades com evidência de exploração conhecida; ausência no catálogo não comprova ausência de exploração.

Avaliar presença e identidade do componente, versão afetada, condições de exploração, alcance do caminho vulnerável, exposição a usuários não confiáveis, privilégios, impacto sobre dados e operações, controles compensatórios e disponibilidade de correção. Incerteza de alcance não é prova de não aplicabilidade. Um risco conhecido como explorado ou um segredo exposto pode exigir prioridade elevada independentemente de pontuação.

Exemplo de política inicial, ajustável e sujeita a aprovação do responsável de segurança:

| Prioridade contextual | Exemplo de critério | Prazo ilustrativo |
| --- | --- | --- |
| P0 — urgente | Segredo plausivelmente exposto ou exploração ativa com impacto relevante | Conter imediatamente; iniciar resposta e definir prazo de correção |
| P1 — alta | Vulnerabilidade crítica alcançável ou exposição relevante com impacto alto | Triar em 1 dia útil; corrigir ou mitigar em até 7 dias corridos |
| P2 — média | Vulnerabilidade aplicável com exposição ou impacto limitados | Triar em 5 dias úteis; tratar em até 30 dias corridos |
| P3 — baixa | Impacto e exposição reduzidos, justificados | Revisar e tratar em até 90 dias corridos |

Os prazos são exemplos de metas internas, não exigências universais ou prazos legais. Definir início da contagem, responsáveis, escalonamento, limite de exceções e critérios de contenção conforme risco. Uma vulnerabilidade de severidade desconhecida deve ser investigada, não automaticamente classificada como baixa. Quando não houver correção, mitigar exposição e acompanhar a fonte; se o risco residual não for aceitável, restringir ou substituir o componente.

### Triagem e falsos positivos

| Classificação | Tratamento |
| --- | --- |
| Confirmado e aplicável | Corrigir ou mitigar; registrar responsável, prioridade e prazo |
| Suspeito / informação insuficiente | Investigar; não suprimir como falso positivo |
| Falso positivo | Demonstrar erro de regra, identificação ou correlação; ajustar configuração ou supressão específica |
| Vulnerabilidade real não aplicável ao contexto | Registrar condições verificáveis, escopo e gatilho de revisão |
| Risco residual aceito | Formalizar exceção temporária e aprovada; manter visibilidade |
| Corrigido | Revalidar a alteração e confirmar resolução no escopo correto |

Para SAST, revisar localização, fluxo, regra, sanitização e contexto de execução, sem assumir que ausência de caminho detectado implica segurança. Para SCA, confirmar coordenadas, ecossistema, versão instalada/resolvida, origem e escopo. CPEs associados por heurística podem corresponder a outro produto; confrontar PURL (identidade de pacote), advisories do fornecedor e intervalos afetados. Não suprimir todo um pacote ou todas as vulnerabilidades de uma categoria por uma associação incorreta. Diferenciar erro de identificação de componente real não explorável no contexto. Considerar aliases de vulnerabilidades (CVE, GHSA, OSV) sem fundir ocorrências de componentes distintos.

Correções incluem atualizar para versão compatível e corrigida, modificar código ou configuração, substituir componente, remover funcionalidade sem uso comprovado ou aplicar controle compensatório. Verificar dependências transitivas, compatibilidade, testes, impacto de distribuição e novos achados. Reexecutar análise após a correção no commit/artefato apropriado. Não considerar somente a troca de versão ou o fechamento do ticket como prova de remediação.

### Segredos expostos

Tratar segredo plausivelmente válido como incidente potencial; não publicar seu valor em relatórios, tickets, comentários ou logs. Redigir evidências, restringir acesso e comunicar o responsável autorizado. Não tentar autenticar-se com a credencial descoberta sem autorização.

- Revogar ou rotacionar a credencial, conforme orientação do provedor e do responsável, e revisar seu escopo, consumidores, registros de uso e possíveis impactos.
- Remover a origem da exposição, migrar para mecanismo adequado de gestão de segredos, atualizar consumidores de forma controlada e verificar que a credencial anterior perdeu validade por procedimento autorizado.
- Avaliar histórico Git, artefatos, caches e cópias relevantes. Remover do commit mais recente não revoga a credencial; reescrita de histórico, quando necessária, requer autorização, coordenação e avaliação de cópias externas.
- Prevenir recorrência com verificações no fluxo de commit/push/PR e regras para fixtures sintéticas. Não incluir valores reais nem exemplos que possam ser confundidos com credenciais válidas.

## Baselines, gates e exceções

Aplicar progressivamente os princípios do [padrão de qualidade](code-quality.md): advisory para obter visibilidade, baseline válida para dívida existente, gate incremental para novos riscos acionáveis e enforcement conforme política madura. Credenciais plausivelmente expostas e riscos urgentes não devem aguardar a maturação do gate. Advisory não significa ignorar incidentes ou falhas técnicas.

| Resultado | Ação |
| --- | --- |
| Análise completa, política satisfeita | Aprovar o controle e registrar evidência |
| Análise completa, achados advisory | Registrar, triar e acompanhar conforme prazo |
| Análise completa, violação bloqueante | Reprovar o gate; corrigir ou obter decisão de risco autorizada quando admissível |
| Falha técnica ou execução incompleta | Reprovar o controle; investigar e repetir; não publicar baseline |
| Não aplicável | Justificar escopo; não contabilizar como execução aprovada |

O código de saída do scanner não é necessariamente igual ao resultado da política. Validar relatório, versão, cobertura e códigos documentados; distinguir execução concluída com achados de timeout, base inválida, build incompleto, erro de configuração ou relatório ausente. Não converter genericamente todo erro em sucesso. Uma análise que encontrou vulnerabilidades pode ser tecnicamente completa e ainda reprovar o gate.

Registrar baseline com commit ou artefato aprovado, inventário de escopo, versões, configuração, base de vulnerabilidades e resultados de todas as etapas obrigatórias. Identificar achados por identidade estável conforme controle: regra e localização normalizada (SAST), componente/versão/ocorrência e vulnerabilidade normalizada (SCA), regra e fingerprint redigido (segredos). Preservar ocorrências e fontes; não deduplicar apenas por contagem ou CVE.

- Comparar resultados equivalentes e distinguir novos, persistentes, resolvidos, alterados, suprimidos e desconhecidos. Uma correção não compensa automaticamente uma nova regressão.
- Alteração de base ou regras pode revelar vulnerabilidade antiga; triar descoberta nova mesmo sem alteração de código. Registrar a mudança de cobertura e executar referência comparável quando necessário.
- Não promover baseline de PR, resultado parcial, relatório antigo ou execução tecnicamente falha. Em consolidação de vários módulos, verificar inventário esperado, completude e consistência; promover referência somente por processo autorizado, preservando a anterior e evitando concorrência de publicações.
- Baseline não é lista permanente de riscos aceitos. Definir prazo, responsável e plano de redução da dívida. Restringir o uso de resultados históricos a comparações compatíveis.

### Registro de exceções

Toda supressão ou aceitação de risco deve ser específica e revisável. Registrar identificador, ferramenta/regra, vulnerabilidade ou fingerprint redigido, componente e versão quando aplicável, localização/escopo, classificação, evidência, risco residual, controles compensatórios, responsável, aprovador, data, validade e condição de reavaliação. Distinguir correção de falso positivo de aceitação de risco real.

Exemplo fictício: associação incorreta de um componente a um advisory de produto diferente. Restringir a supressão à identidade verificada e ao advisory pertinente, com evidência do fornecedor e prazo de revisão; não excluir todas as vulnerabilidades futuras desse componente. Expirar ou revisar automaticamente exceções quando possível, e reavaliar mudanças de versão, exposição, regra ou base. Risco urgente não deve ser aceito por conveniência de entrega; seguir política de escalonamento e resposta a incidentes.

## Integração com CI e evidências

- Versionar configurações e comandos; fixar versões compatíveis de scanners, imagens e dependências. Executar com permissões mínimas, isolamento e sem exposição de segredos a código não confiável. Separar jobs que precisam de credenciais daqueles que analisam contribuições não confiáveis.
- Separar detecção, avaliação de política e publicação de evidências. Usar formatos estruturados suportados (JSON, SARIF ou outros), preservar resultados necessários e não expor dados confidenciais. Relatórios públicos devem conter somente conteúdo autorizado.
- Registrar commit/artefato, ferramenta e versão, regras, fontes e atualização de bases, inventário esperado e analisado, estado técnico, achados por categoria, exceções, política aplicada, resultado do gate e evidências de correção.
- Manter falhas técnicas e violações de política observáveis. Validar completude antes de consolidar ou publicar referência. Ausência de relatório não equivale a ausência de vulnerabilidades.
- Manter scans sem efeitos de deploy ou publicação de software. Fluxos detalhados de CI/CD e controles de licenças e dependências serão definidos nos padrões respectivos.
- Acompanhar achados novos, vencidos, resolvidos, tempo de tratamento, idade da base, exceções expiradas e cobertura das execuções; não usar quantidade bruta de alertas como única medida de segurança.

## Alternativas e exceções

Projetos pequenos podem começar com scanners adequados ao ecossistema e prevenção de segredos, desde que registrem lacunas e controles compensatórios. Bibliotecas e imagens exigem avaliar o que é distribuído; aplicações implantadas exigem avaliar exposição real. Onde não houver ferramenta compatível, realizar revisão manual ou controle equivalente com responsável e evidência. Não presumir que um único scanner cubra todas as linguagens, dependências e segredos.

## Validação

Usar o [checklist de segurança de software](../checklists/software-security.md). Testar a configuração com exemplos sintéticos controlados, incluindo um achado esperado, uma execução limpa, violação de política e falha técnica; não introduzir segredos reais ou vulnerabilidades em ambiente de produção. Conferir escopo, relatórios redigidos, gates, tratamento de exceções e revalidação. A ausência de achados não comprova ausência de vulnerabilidades.

## Referências públicas

Fontes oficiais e conceituais para escolha, configuração e interpretação; consultar a documentação da versão adotada.

- [NIST: Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf) — práticas de desenvolvimento seguro e resposta a vulnerabilidades.
- [FIRST: CVSS](https://www.first.org/cvss/) — severidade e vetores.
- [FIRST: EPSS](https://www.first.org/epss/) — probabilidade estimada de exploração.
- [CISA: Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — evidência de exploração conhecida.
- [NVD](https://nvd.nist.gov/) — dados de vulnerabilidades.
- [OSV](https://osv.dev/) — advisories por ecossistema.
- [Semgrep](https://semgrep.dev/docs/) — análise estática, regras e modos de execução.
- [GitHub: code scanning](https://docs.github.com/en/code-security/concepts/code-scanning/code-scanning) — CodeQL e integração de resultados.
- [OWASP Dependency-Check](https://dependency-check.github.io/DependencyCheck/) — análise de dependências e atualização de dados.
- [OWASP Dependency-Check: supressões](https://dependency-check.github.io/DependencyCheck/general/suppression.html) — identificação incorreta e supressões específicas.
- [OSV-Scanner](https://google.github.io/osv-scanner/) — análise de dependências e artefatos suportados.
- [Trivy](https://trivy.dev/docs/latest/) — análise de vulnerabilidades, segredos e configurações conforme alvo.
- [npm audit](https://docs.npmjs.com/cli/commands/npm-audit) — advisories de dependências npm.
- [pip-audit](https://pypi.org/project/pip-audit/) — análise de dependências Python.
- [Gitleaks](https://github.com/gitleaks/gitleaks) — detecção de segredos.
- [GitHub: remoção de dados sensíveis de um repositório](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — limites do histórico Git e resposta a exposição.
- [OWASP MASTG: análise estática automatizada](https://mas.owasp.org/MASTG-TECH-0025/) — escopo e limitações da análise móvel.
- [OWASP MASTG: MobSF (Android)](https://mas.owasp.org/MASTG/tools/android/MASTG-TOOL-0002/) — inspeção estática de artefatos Android.
- [ZAP: Automation Framework](https://www.zaproxy.org/docs/automate/automation-framework/) — definição de ambiente e automação de verificações dinâmicas.
- [Trivy: análise de configuração Terraform](https://trivy.dev/docs/latest/tutorials/misconfiguration/terraform/) — análise de IaC e planos suportados.

Voltar ao [catálogo de padrões](README.md).
