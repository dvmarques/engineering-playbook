# Ferramentas de documentação

A validação usa Python 3 (biblioteca padrão) e Mermaid CLI em container Docker. A imagem oficial do Mermaid CLI 12.0.1 (linux/amd64) está fixada por digest em `documentation.py`. Atualize o digest de forma deliberada e regenere os SVGs ao mudar de versão. O container não recebe credenciais e é executado sem rede durante a renderização.

A partir da raiz do repositório:

```bash
python3 tools/docs/documentation.py --generate
python3 tools/docs/documentation.py --check
```

O modo generate atualiza os SVGs a partir dos arquivos `.mmd`; revise o diff e versione fontes e imagens juntos. O modo check gera as imagens em diretório temporário, compara com os SVGs versionados e valida links locais e pares de arquivos. A geração exige acesso ao registro de imagens Docker na primeira execução. Utilize a mesma versão e arquitetura do renderizador adotado pela CI. Não altere arquivos gerados manualmente.

O [workflow](../../.github/workflows/documentation.yml) executa as verificações em PRs e pushes na main, com permissões de leitura. A verificação de links externos e a inspeção visual são atividades de revisão; não há garantia de renderização idêntica em todos os clientes Markdown.

Voltar ao [padrão de documentação](../../standards/documentation.md).
