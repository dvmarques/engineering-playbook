# Modelo de skill

Modelo documental para preparar uma skill conforme o [padrão de governança de agentes](../standards/ai-agent-governance.md). Não é uma skill instalada ou executável. Substituir campos, remover instruções do modelo e validar a estrutura exigida pelo cliente antes de publicar.

Exemplo de metadados para um arquivo SKILL.md compatível com o formato Agent Skills:

```yaml
---
name: inspect-quality
description: Avalia controles de qualidade de um projeto quando solicitado, sem alterar arquivos ou executar operações remotas.
---
```

O nome deve corresponder ao diretório conforme a especificação adotada; a descrição deve identificar finalidade e condições de uso. Confirmar campos obrigatórios/opcionais, limites e compatibilidade na versão do cliente. Manter responsável e versão no mecanismo de metadados ou catálogo adotado.

## Objetivo e quando usar

[Resultado esperado, gatilhos de uso e situações fora de escopo.]

## Entradas e pré-condições

[Projeto e revisão, autorização, ferramentas, dados necessários, ambiente e limites.]

## Permissões e efeitos

[Leitura, escrita ou execução admitida pela tarefa e política; ações proibidas; aprovações adicionais e condição de interrupção. A skill não concede autoridade.]

## Procedimento

1. [Consultar fonte canônica pertinente.]
2. [Validar entradas e estado atual.]
3. [Executar etapas delimitadas e verificar resultados.]
4. [Tratar falhas e efeitos ambíguos; não presumir sucesso.]
5. [Produzir saída com evidências, limitações e próximos passos.]

## Resultados e validação

[Formato da saída, critérios verificáveis, erros, dados ausentes e evidências esperadas.]

## Testes e manutenção

[Cenários sintéticos positivos, negativos e de segurança; testes de scripts; revisão, responsável, versão, dependências e limitações.]

## Referências

[Links a padrões, recursos e fontes públicas/autorizadas, sem duplicar documentação canônica ou expor segredos.]

Voltar ao [catálogo de modelos](README.md).
