# Ferramentas de documentação

A validação usa Python 3 (biblioteca padrão) e Mermaid CLI em container Docker. A imagem oficial do Mermaid CLI 12.0.1 (linux/amd64) está fixada por digest em `documentation.py`. Atualize o digest de forma deliberada e regenere os SVGs ao mudar de versão. O container não recebe credenciais e é executado sem rede durante a renderização.

A partir da raiz do repositório:

```bash
python3 -m unittest discover -s tools/docs -p 'test_*.py'
python3 tools/docs/documentation.py --generate
python3 tools/docs/documentation.py --check
```

O modo generate atualiza os SVGs a partir dos arquivos `.mmd`; revise o diff e versione fontes e imagens juntos. O modo check gera as imagens em diretório temporário, compara com os SVGs versionados e valida links locais e pares de arquivos. A geração exige acesso ao registro de imagens Docker na primeira execução. Utilize a mesma versão e arquitetura do renderizador adotado pela CI. Não altere arquivos gerados manualmente.

O [workflow](../../.github/workflows/documentation.yml) executa os testes e as verificações em PRs e pushes na main, com permissões de leitura. A alteração de arquivos em `.github/workflows/` por aplicativos, agentes ou tokens pode exigir permissão específica de escrita de workflows; a permissão de conteúdo não a substitui. Se a integração não possuir essa autorização, registre a limitação e encaminhe a alteração por um meio autorizado, sem ampliar permissões por conta própria.

## Cobertura e limites

- O checker confere a existência de destinos locais de links Markdown inline e imagens fora de blocos cercados. Não verifica âncoras (`#secao`), links em estilo referência ou toda a gramática Markdown; pode interpretar exemplos em código inline como links reais. Esses casos e links externos exigem revisão manual. Não trate a contagem como prova de todos os links possíveis.
- O validador SVG verifica XML, `viewBox`, elementos ativos e referências não locais em `href`/`src`, CSS em `<style>`, estilo inline e atributos de apresentação selecionados; rejeita `@import`, escapes CSS e URLs que não sejam fragmentos locais nesses contextos. É uma defesa complementar para a saída esperada do Mermaid, não um sanitizador geral para SVG arbitrário. Os testes exercitam referências locais válidas e casos negativos.
- Os SVGs usam fundo branco fixo para preservar contraste entre diferentes clientes. O fundo permanece branco em tema escuro, por opção de portabilidade; não é requisito adaptar o fundo automaticamente ao tema. A inspeção visual e a revisão dos direitos de uso permanecem necessárias.

Voltar ao [padrão de documentação](../../standards/documentation.md).
