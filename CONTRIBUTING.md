# Contribuição

Este projeto recebe propostas de padrões, políticas, documentação, exemplos e automações genéricas. Antes de contribuir, leia [AGENTS.md](AGENTS.md) e a [política de confidencialidade](policies/confidentiality.md).

## Fluxo de contribuição

1. Verifique as [issues existentes](https://github.com/dvmarques/engineering-playbook/issues) e o catálogo para evitar duplicação.
2. Abra ou refine uma issue com objetivo, escopo, critérios de aceite, assignee e labels pertinentes.
3. Crie uma branch temporária a partir de main: `docs/`, `feature/`, `fix/`, `chore/` ou `ci/`, seguida de identificador da issue e descrição curta em inglês.
4. Implemente somente o escopo acordado. Atualize os índices e o changelog conforme necessário.
5. Valide a alteração e revise a confidencialidade antes de enviar a branch.
6. Abra uma PR vinculada à issue, preferencialmente uma PR por issue, com assignee e labels pertinentes. Informe o que mudou, como foi verificado e o que permanece pendente; registre evidências na PR e valide os checklists finais de aceite da issue e da PR na etapa de fechamento, após revisão e aprovação do mantenedor.
7. Integre somente após revisão e aprovação, preferindo squash merge. Publique uma versão apenas quando autorizada.

![Fluxo de contribuição: issue, branch, validação, PR, aprovação e merge](diagrams/contribution-flow.svg)

[Fonte Mermaid](diagrams/contribution-flow.mmd)

Por padrão, o assignee de issues e PRs é `dvmarques`, salvo orientação explícita em contrário. As labels devem refletir o domínio e a natureza da entrega; mantenha as já pertinentes e confira os metadados após a criação.

O repositório usa GitHub Flow: não há branch develop. O [padrão de governança Git](standards/git-workflow.md) descreve também GitFlow e critérios de escolha conforme as necessidades do projeto.

## Conteúdo de um padrão

Inclua título, objetivo, contexto de aplicação, nível de exigência, requisitos, alternativas, exceções, critérios de validação e referências públicas. Registre limitações e status de maturidade. Use Markdown, tabelas e diagramas Mermaid quando úteis. Consulte o [padrão de documentação](standards/documentation.md), o [modelo de padrão](templates/standard.md) e o [guia de geração e validação](tools/docs/README.md).

## Checklist de revisão

- [ ] Escopo e critérios de aceite da issue atendidos.
- [ ] Assignee e labels conferidos na issue e na PR; checklists atualizados.
- [ ] Nomes técnicos em inglês e conteúdo em português.
- [ ] Links relativos e índices consistentes.
- [ ] Exemplos originais ou com autorização adequada e atribuição quando necessária; escopo CC BY 4.0 e MIT respeitado.
- [ ] Nenhuma informação privada, credencial, identificador interno ou origem corporativa exposta.
- [ ] Testes ou verificações realizados e limitações descritas.
- [ ] Changelog atualizado quando aplicável.

## Direitos de publicação

Envie apenas material que você tenha autorização para publicar. Consultas autorizadas a fontes privadas podem orientar a síntese de conhecimento genérico, mas a organização, o projeto e a fonte consultada não podem ser citados ou identificados. Cite apenas referências públicas pertinentes, sem copiar material protegido de forma indevida. As contribuições originais devem poder ser disponibilizadas sob [CC BY 4.0](LICENSES/CC-BY-4.0.txt) para documentação e [MIT](LICENSES/MIT.txt) para código e automações, conforme o [escopo das licenças](LICENSE) e a [política de publicação](policies/publication-license.md). Identifique a licença dos materiais mistos quando necessário. Preserve os avisos e as licenças aplicáveis a materiais de terceiros; não envie conteúdo incompatível com essas condições.
