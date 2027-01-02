# Engineering Playbook

Padrões, políticas, processos e automações reutilizáveis de engenharia de software.

O objetivo é reunir conhecimento técnico aplicável a diferentes projetos, sem impor uma única linguagem, ferramenta, arquitetura ou infraestrutura. O conteúdo é escrito em português, com nomes técnicos e caminhos em inglês.

## Como usar

1. Identifique o contexto, os riscos, a tecnologia e a forma de distribuição do projeto.
2. Consulte os padrões e as políticas aplicáveis.
3. Selecione o perfil tecnológico e avalie os controles existentes.
4. Adote os modelos, automações e checklists compatíveis, quando disponíveis.
5. Registre a versão adotada, as decisões, as exceções e as evidências de validação no projeto consumidor.

A adoção deve ser incremental e proporcional ao risco. O playbook não altera automaticamente outros projetos.

## Organização

| Diretório | Finalidade |
| --- | --- |
| [standards/](standards/README.md) | Requisitos e práticas de engenharia |
| [policies/](policies/README.md) | Políticas e critérios de decisão |
| [profiles/](profiles/README.md) | Aplicação por tecnologia e contexto |
| [templates/](templates/README.md) | Modelos de arquivos e configurações |
| [workflows/](workflows/README.md) | Exemplos de automação e pipelines |
| [skills/](skills/README.md) | Instruções reutilizáveis para agentes de IA |
| [checklists/](checklists/README.md) | Roteiros de implantação, revisão e auditoria |
| [references/](references/README.md) | Referências públicas e decisões genéricas |
| [diagrams/](diagrams/README.md) | Fontes editáveis e imagens geradas dos diagramas |
| [tools/](tools/README.md) | Ferramentas de geração e validação do repositório |

## Níveis de aplicação

- **Obrigatório:** requisito a cumprir quando o padrão se aplica; desvios exigem justificativa, avaliação de risco e aprovação explícita.
- **Recomendado:** prática preferencial; alternativas justificadas podem ser adotadas.
- **Opcional:** prática útil em determinados contextos, adotada conforme benefício e custo.

O nível de aplicação não substitui a análise de aplicabilidade. Um controle pode ser não aplicável mediante justificativa. Requisitos legais, contratuais ou de segurança do projeto não são substituídos por este guia.

## Estado do projeto

Em construção. A estrutura inicial não significa que os padrões, perfis e automações planejados já estejam implementados. Consulte as [issues](https://github.com/dvmarques/engineering-playbook/issues) para acompanhar o roadmap e o [changelog](CHANGELOG.md) para acompanhar as entregas.

## Contribuição e publicação

Leia [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md) e a [política de confidencialidade](policies/confidentiality.md). Este repositório é público; contribuições devem ser adequadas à publicação desde o primeiro commit.

## Licenças

- **[CC BY 4.0](LICENSES/CC-BY-4.0.txt):** documentação, padrões, políticas, diagramas, checklists e conteúdo textual das skills.
- **[MIT](LICENSES/MIT.txt):** código, scripts, workflows, configurações executáveis e exemplos de código, inclusive os incorporados em documentos.

Consulte o [escopo das licenças](LICENSE) e a [política de publicação](policies/publication-license.md) para orientações de atribuição e arquivos mistos. Materiais de terceiros permanecem sujeitos aos seus próprios termos.
