# Padrão de documentação técnica

**Nível:** recomendado para adoção do modelo; obrigatório para os requisitos de publicação, manutenção e acessibilidade quando adotado.

**Aplicabilidade:** documentação técnica versionada, incluindo padrões, políticas, guias, decisões, exemplos e instruções a agentes.

**Maturidade:** padrão documentado, com exemplos e ferramentas de validação neste repositório. A compatibilidade de clientes móveis depende do aplicativo utilizado.

## Objetivo

Produzir documentação editável, verificável, navegável e proporcional à complexidade do projeto. O conteúdo deve continuar compreensível mesmo sem recursos de renderização avançados.

## Convenções

- Preferir Markdown em UTF-8, com quebra de linha LF, títulos hierárquicos, um título principal por documento e parágrafos curtos.
- Neste repositório, escrever explicações e instruções em português; preservar termos técnicos e utilizar nomes de arquivos, diretórios e identificadores em inglês, com hífens quando necessário.
- Usar tabelas para comparações curtas, listas para procedimentos, blocos de código com linguagem identificada e árvores em blocos `text` para estruturas de diretórios.
- Evitar tabelas excessivamente largas; fornecer explicações em texto quando a leitura móvel puder ser prejudicada.
- Usar links relativos para arquivos do mesmo repositório e referências públicas pertinentes para fontes externas. Preferir links descritivos, documentação oficial e versões específicas quando relevantes.
- Registrar data, versão ou contexto quando a informação depender do tempo. Utilizar datas ISO 8601 (AAAA-MM-DD), informar o status e distinguir proposta, padrão documentado, exemplo validado e implementação efetiva.
- Manter decisões, limites e evidências atualizados, sem duplicar a fonte canônica. Não publicar credenciais, dados privados ou ativos sem autorização. Aplicar a [política de confidencialidade](../policies/confidentiality.md) e a [política de publicação](../policies/publication-license.md).

## Estrutura de um padrão

Utilizar o [modelo de padrão](../templates/standard.md) como ponto de partida. Explicitar objetivo, aplicabilidade, nível de exigência, maturidade, requisitos, alternativas, exceções, critérios de validação e fontes públicas. Quando pertinente, acrescentar procedimento, exemplos e responsabilidades. Evitar introduzir requisitos sem critério de verificação.

## Diagramas e acessibilidade

Mermaid é a fonte preferencial para fluxogramas, sequências, estados, relacionamentos e grafos de branches. Blocos Mermaid diretamente no Markdown dependem do renderizador do cliente: alguns aplicativos podem mostrar apenas o código. Para diagramas essenciais do Engineering Playbook, manter a fonte em `.mmd` e a imagem SVG gerada e versionada no mesmo diretório. Incorporar a imagem com caminho relativo e disponibilizar um link à fonte editável.

![Fluxo de atualização e revisão de diagramas](../diagrams/documentation-flow.svg)

[Fonte Mermaid do fluxograma](../diagrams/documentation-flow.mmd)

O fluxo é: editar a fonte, gerar a imagem, validar os links e a renderização e solicitar revisão. Se a validação falhar, corrigir antes de integrar.

![Sequência de revisão de documentação entre autor, CI e revisor](../diagrams/documentation-sequence.svg)

[Fonte Mermaid do diagrama de sequência](../diagrams/documentation-sequence.mmd)

O autor envia a fonte e a imagem; a CI informa o resultado e o revisor devolve seu parecer.

### Regras de publicação visual

- A fonte `.mmd` é a referência de edição. Não editar o SVG gerado manualmente. Gerar novamente quando a fonte, a configuração ou a versão do renderizador mudar.
- Usar texto alternativo significativo, legenda ou explicação textual adjacente quando necessário. Não depender exclusivamente de cor para comunicar estados.
- Preferir SVG com contraste legível em temas claro e escuro, sem recursos remotos; evitar HTML incorporado quando possível. Um fundo branco fixo é aceitável quando preserva legibilidade e portabilidade; adaptação automática ao tema é opcional. Validar visualmente em tela estreita. Se algum cliente não suportar SVG, fornecer alternativa PNG quando necessário ou indicar a visualização web; a descrição textual continua disponível.
- Manter o material original e a representação visual no mesmo commit. Não gerar imagens por serviços que enviem material privado a terceiros.
- Usar imagens externas apenas quando necessárias, com fonte, autorização e licença adequadas. Não reproduzir diagramas de terceiros sem direitos de publicação.

Exemplo de organização:

```text
diagrams/
├── documentation-flow.mmd
├── documentation-flow.svg
├── documentation-sequence.mmd
└── documentation-sequence.svg
```

## Validação e automação

O [guia das ferramentas de documentação](../tools/docs/README.md) explica como gerar e verificar os diagramas. O workflow de documentação do próprio projeto valida links relativos, pares de fontes e imagens e a regeneração dos SVGs com o renderizador configurado. Uma falha de geração ou uma imagem desatualizada deve ser corrigida, não ignorada. A validação automatizada não substitui revisão visual, semântica, direitos de uso, confidencialidade ou revisão periódica dos links externos.

## Exceções

Documentos curtos e simples não precisam de diagramas. Diagramas Mermaid inline são aceitáveis em projetos cujo renderizador seja conhecido, mas devem ter descrição textual e alternativa estática quando a compatibilidade for requisito. Outros formatos editáveis são aceitáveis quando Mermaid não atender; documentar fonte, renderização e processo de validação.

## Checklist

- [ ] Objetivo, aplicabilidade, nível, maturidade e requisitos explícitos.
- [ ] Nomes e idioma consistentes; links locais resolvidos e fontes externas verificadas.
- [ ] Diagramas necessários acompanhados de fonte, representação visual e descrição acessível.
- [ ] Exemplos revisados e limitações registradas.
- [ ] Direitos de publicação e confidencialidade verificados.
- [ ] Evidências de validação atualizadas na PR.

## Referências públicas

- [GitHub: formatação básica de escrita](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [GitHub: criação de diagramas](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- [Mermaid](https://mermaid.js.org/)
- [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli)
- [W3C: imagens informativas](https://www.w3.org/WAI/tutorials/images/informative/)

Voltar ao [catálogo de padrões](README.md).
