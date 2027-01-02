# Política de licenças de terceiros

**Nível:** recomendada como modelo de política; obrigatória no escopo em que for aprovada pelo responsável do projeto.

**Status:** modelo genérico documentado, não uma lista universal de licenças autorizadas nem parecer jurídico.

**Aplicabilidade:** dependências de software, código incorporado, ferramentas, recursos visuais e demais materiais de terceiros utilizados ou distribuídos.

## Objetivo

Selecionar e manter componentes cujos termos permitam o uso pretendido e cujas obrigações possam ser cumpridas. A licença do conteúdo original do projeto é uma decisão distinta; a [política de publicação deste repositório](publication-license.md) não autoriza automaticamente dependências.

## Contexto de avaliação

Antes de aprovar um componente, identificar a versão, procedência, texto aplicável, alterações realizadas, forma de integração e destinatários. Avaliar separadamente desenvolvimento e testes, execução interna, serviço hospedado, distribuição de fontes, binários, imagens, bibliotecas, aplicações web e móveis, SDKs e outros materiais entregues a terceiros.

Não inferir permissões somente pela família de licença ou pelo escopo declarado no gerenciador de pacotes. Um componente usado no build pode incorporar código ou recursos ao artefato final; código servido ao navegador pode ser distribuído mesmo quando o backend é hospedado. Transferências entre organizações, serviços em rede, contratos comerciais e modificações podem alterar as obrigações. Consultar o texto efetivo e encaminhar dúvidas ao responsável jurídico.

## Classificação de política

Classificar por expressão de licença, componente, versão, uso e modelo de distribuição, considerando as obrigações e a capacidade de cumpri-las.

| Estado | Significado | Condição para prosseguir |
| --- | --- | --- |
| Permitido | Termos e uso aprovados para o contexto | Cumprir e verificar as obrigações aplicáveis |
| Condicional | Permissão depende de condições específicas | Comprovar condições e registrar decisão |
| Revisão necessária | Informação insuficiente, conflito, licença desconhecida ou interpretação pendente | Esclarecer e obter decisão autorizada |
| Não permitido | Uso incompatível com a política aprovada ou direitos não demonstrados | Substituir, obter autorização válida ou alterar o uso mediante aprovação |

Exemplos de triagem, não regras jurídicas automáticas:

| Família ou situação | Ponto de atenção |
| --- | --- |
| MIT, BSD e outras permissivas | Avisos, atribuição, texto da licença e condições específicas |
| Apache-2.0 | Avisos, alterações e disposições de patentes conforme o texto aplicável |
| LGPL, MPL e outros copylefts de escopo limitado | Escopo das obrigações, forma de integração, modificações e distribuição |
| GPL, AGPL e outros copylefts | Compatibilidade com o modelo de uso e distribuição, obrigações de disponibilização de código e, quando aplicável, interação em rede |
| Licenças de assets (OFL, Creative Commons e similares) | Atribuição, adaptações, redistribuição, restrições comerciais, de nomes ou de formato, conforme licença específica |
| Termos comerciais, source-available, licenças customizadas ou ausência de licença | Direitos concedidos, restrições, contratos e prova de autorização; revisão obrigatória |

Uma licença identificada como open source não é automaticamente compatível com qualquer produto ou combinação de componentes. Uma classificação permissiva também não dispensa atribuição ou demais condições. A ausência de licença não concede autorização presumida de uso ou distribuição.

## Expressões SPDX

Usar identificadores oficiais da SPDX License List e interpretar a expressão segundo a versão da especificação adotada. Preservar a expressão original, a normalização, a fonte, a evidência e a eventual alternativa escolhida.

| Expressão ilustrativa | Avaliação |
| --- | --- |
| MIT AND Apache-2.0 | Avaliar cumulativamente os termos aplicáveis aos dois operandos |
| MIT OR GPL-3.0-only | Alternativas: confirmar a escolha efetivamente concedida para aquele material, registrar uma alternativa compatível e cumprir seus termos |
| GPL-2.0-only WITH Classpath-exception-2.0 | Avaliar a licença e a exceção em conjunto; não remover o operador WITH |
| GPL-2.0-or-later | Preservar a opção de versão posterior e avaliar a versão efetivamente escolhida, quando aplicável |
| (MIT OR Apache-2.0) AND BSD-3-Clause | Avaliar uma alternativa legítima do primeiro grupo e a obrigação cumulativa do segundo |
| LicenseRef-Custom | Obter o texto associado e avaliar; não classificar automaticamente como permissiva |

Usar parser compatível com a versão SPDX escolhida, respeitando agrupamento, precedência e identificadores de exceção. Não dividir expressões por espaço ou por substring, escolher arbitrariamente a licença menos restritiva, descartar sufixos de versão ou assumir que uma lista de licenças detectadas representa OR. Licenças em arquivos distintos podem coexistir sem que haja opção de relicenciar o pacote inteiro.

Expressões inválidas, termos ausentes, referências não resolvidas, NOASSERTION e NONE (quando usados pelo formato em campos apropriados) exigem interpretação do campo e investigação. Esses estados não são uma licença permissiva. Se houver uma alternativa OR comprovada e aprovada, não é necessário cumprir alternativas não selecionadas; se nenhuma alternativa autorizada foi comprovada, manter revisão pendente. Em AND, todos os termos aplicáveis devem ser avaliados. Uma exceção SPDX é parte dos termos da licença, não a mesma coisa que uma exceção interna de política.

## Exceções e decisões

A exceção interna autoriza apenas desvio de uma regra organizacional quando os direitos de uso já estiverem demonstrados; não cria direito autoral, não substitui licença ou contrato e não dispensa obrigações legais.

Registrar, em meio versionado com acesso apropriado:

- Identificador, componente e ecossistema, versão exata ou conjunto explicitamente aprovado, identidade/proveniência, escopo, caminho ou ocorrência, expressão e regra afetada.
- Contexto de uso e distribuição, justificativa, evidências, obrigações, risco residual e controles compensatórios.
- Responsável pela regularização, aprovador autorizado, data de aprovação, expiração e condição de revisão.

Preferir exceções específicas. Reavaliar mudança de versão, origem, termos, artefato, modelo de distribuição ou política. Não estender automaticamente exceção de uma versão a todas as futuras; não suprimir pacote, família inteira ou ocorrências não verificadas. Após expiração, aplicar a política vigente e encaminhar regularização.

O responsável técnico pode identificar e coletar evidências, mas dúvidas de compatibilidade, interpretação, direitos ou obrigações exigem decisão jurídica ou do responsável competente conforme governança. Não apresentar a classificação automática como parecer jurídico.

## Referências públicas

- [SPDX License List](https://spdx.org/licenses/) — identificadores e textos de referência.
- [SPDX: expressões de licença, versão 2.3](https://spdx.github.io/spdx-spec/v2.3/SPDX-license-expressions/) — semântica das expressões.
- [SPDX: exceções de licença](https://spdx.org/licenses/exceptions-index.html) — exceções padronizadas.
- [REUSE Specification](https://reuse.software/spec/) — identificação de licenças e copyright por arquivo.

O [padrão de compliance e SBOM](../standards/license-compliance.md) define o processo técnico de inventário, validação e evidências. Voltar ao [catálogo de políticas](README.md).
