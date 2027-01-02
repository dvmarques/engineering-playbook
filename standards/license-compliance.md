# Compliance de licenças e SBOM

**Nível:** recomendado para adoção do processo; obrigatório para os controles definidos pelo projeto quando adotados. Obrigações legais e contratuais aplicáveis prevalecem.

**Aplicabilidade:** software, dependências, ferramentas de desenvolvimento, código incorporado, recursos e artefatos próprios que utilizem material de terceiros.

**Maturidade:** padrão e modelo de política documentados; ferramentas e casos ilustrativos, sem homologação em projetos consumidores.

## Objetivo

Conhecer os componentes utilizados e distribuídos, identificar os termos aplicáveis, comprovar o cumprimento das obrigações e manter evidência rastreável à versão do software. O inventário pode servir também à análise de vulnerabilidades, mas as decisões de licença e segurança são independentes.

Aplicar a [política de licenças de terceiros](../policies/dependency-licenses.md) para classificação contextual, interpretação de expressões SPDX e exceções. Este padrão não é parecer jurídico nem certificação de conformidade.

## Requisitos e responsabilidades

- O responsável técnico define escopo, ferramentas, formatos, política aplicável e controles de CI; o autor identifica impactos de mudanças de componentes, verifica evidências e atualiza avisos; o revisor confere escopo, decisão e conteúdo efetivamente distribuído.
- O responsável autorizado decide a aceitação de exceções internas; dúvidas jurídicas e contratuais devem ser encaminhadas ao responsável competente. Não liberar distribuição sem direitos e condições de uso demonstrados.
- Inventariar componentes diretos e transitivos, recursos e código incorporado, com identificação de versão e origem. Não limitar a análise aos manifestos nem ao resultado de um scanner.
- Gerar SBOM (Software Bill of Materials) em formato estruturado, verificar cobertura e associar ao commit e artefato efetivos. Manter relatórios de licença, decisões e avisos como evidências complementares.
- Separar avaliação técnica, interpretação jurídica e autorização de publicação. Não enviar código ou inventário privado a terceiros sem autorização.

## Inventário e escopos

| Escopo | Evidências e pontos de atenção |
| --- | --- |
| Dependências declaradas e resolvidas | Manifestos, lockfiles, grafo direto/transitivo, versões efetivas, origem, variantes e configurações |
| Desenvolvimento, teste e build | Compiladores, plugins, geradores, fixtures, ferramentas e dependências que podem incorporar conteúdo ao artefato |
| Runtime | Componentes carregados, dependências opcionais selecionadas, serviços ou plugins quando pertinentes |
| Artefato distribuído | Bibliotecas empacotadas, bundles, código minificado, JAR/AAR/APK, arquivos binários, imagens de container e pacotes do sistema |
| Assets e material incorporado | Fontes, ícones, imagens, áudio, modelos, snippets, código vendorizado, recursos nativos e licenças por arquivo |

Registrar o escopo declarado e o uso observado, inclusive quando diferirem. O lockfile é evidência importante de resolução, mas não demonstra sozinho a presença ou ausência de material no artefato. Usar os manifestos, grafo resolvido e inspeção do conteúdo distribuído em conjunto. Uma dependência de desenvolvimento pode incluir código gerado no produto; um pacote transitivo pode fornecer recursos não identificados no manifesto.

Em monorepos, identificar módulos, configurações, variantes e artefatos de cada entrega. Evitar que uma agregação esconda dependências distintas de um módulo. Pacotes do sistema e imagens-base também precisam ser considerados quando fazem parte do que é distribuído.

### Identidade e proveniência

Para cada componente, registrar conforme disponibilidade: nome, fornecedor/namespace, ecossistema, versão resolvida, PURL (Package URL) ou identidade equivalente, origem (registro, repositório ou fonte autorizada), hash ou digest, tipo, escopos, relações e ocorrências. Registrar licenças declaradas, detectadas e concluídas separadamente, referências a textos/avisos e classificação de política. Preservar a origem de cada evidência.

Não confundir componentes homônimos de ecossistemas diferentes. Versões distintas permanecem distintas. A mesma versão obtida de origens diferentes, com conteúdo ou licenças divergentes, exige investigação. Ao deduplicar, preservar a identidade, as ocorrências, as relações com componentes consumidores e as diferenças de proveniência; não deduplicar somente por nome ou por expressão de licença.

## Geração e validação de SBOM

Usar formatos interoperáveis, como CycloneDX ou SPDX, com versão de especificação explicitamente registrada e compatível com produtores e consumidores. Escolher representação estruturada suportada pela ferramenta e preservar os dados relevantes na conversão. Um SBOM é inventário com escopo e evidências, não prova isolada de completude, segurança ou conformidade jurídica.

1. Identificar alvo: fonte, grafo resolvido, ambiente ou artefato, commit, versão, plataforma e variante. Definir o inventário esperado e as exclusões justificadas.
2. Gerar documentos por módulo ou artefato e, quando útil, consolidar mantendo relações e identificadores únicos no documento. Registrar ferramenta, versão, configuração, data e origem.
3. Validar sintaxe e schema da versão utilizada; verificar referências entre componentes e dependências, identificadores duplicados, campos essenciais e consistência de versões e hashes quando disponíveis.
4. Confrontar a cobertura com manifestos, lockfiles, grafo resolvido, inventário manual de assets e inspeção do artefato. Verificar componentes, relações, ocorrências e alvos faltantes; registrar lacunas e limitações.
5. Associar SBOM, relatório de licença e avisos ao commit e, quando houver distribuição, ao artefato efetivo (digest/hash). Proteger integridade, acesso e retenção das evidências. Assinar ou atestar a associação quando exigido pela política de supply chain.
6. Se houver geração parcial, resolução de dependências incompleta ou erro de validação, falhar o controle; não publicar como SBOM completo nem substituir referência válida.

Quando o formato permitir declarar completude, refletir o estado observado. Não preencher campos desconhecidos com valores inventados. A ausência de dependências em uma saída pode significar falta de cobertura do analisador; comparar com inventário esperado antes de interpretar como lista vazia. A validação de schema verifica estrutura, não a veracidade do inventário.

### Ferramentas

Exemplos não exaustivos. Escolher conforme ecossistema, cobertura de dependências, licenças por arquivo, resolução de versões, formatos, custo, licença da ferramenta, execução isolada e requisitos do projeto.

| Contexto | Exemplos |
| --- | --- |
| Node.js/npm | CycloneDX para npm e grafo do gerenciador |
| Java/Maven | CycloneDX Maven Plugin e grafo resolvido |
| Gradle/Android | CycloneDX Gradle Plugin, configurações/variantes resolvidas e inspeção do APK/AAR |
| Python | cyclonedx-python (cyclonedx-bom), ambiente ou lockfile conforme suporte |
| .NET/NuGet | CycloneDX .NET; conferir projetos referenciados, frameworks-alvo e dependências restauradas |
| Go | cyclonedx-gomod; distinguir inventário de módulo e de aplicação/binário, tags e plataforma |
| Rust/Cargo | cargo-cyclonedx; conferir features, alvo e dependências resolvidas |
| Ruby/Bundler | Syft com catalogadores Ruby; confrontar Gemfile.lock, gems instaladas e grupos utilizados |
| PHP/Composer | CycloneDX PHP Composer; verificar lockfile, escopos de desenvolvimento e conteúdo de vendor |
| Containers e filesystem | Syft, com escopo e catalogadores adequados ao alvo |
| Geração SPDX | Syft (saída SPDX JSON ou tag-value); Microsoft SBOM Tool para inventário de arquivos do artefato e componentes do build, conforme versão e suporte |
| Análise de licenças e copyright por arquivo | ScanCode Toolkit; REUSE para identificação de termos do conteúdo próprio |
| Orquestração e avaliação de política | OSS Review Toolkit (ORT), conforme ecossistema e configuração |

A matriz é uma seleção ilustrativa, não exaustiva nem uma homologação de ferramentas. A escolha concreta, inclusive versões, manutenção, configurações, fontes de evidência e testes de cobertura, pertence aos perfis tecnológicos e ao projeto. Syft oferece tanto SPDX quanto CycloneDX; não inferir que a cobertura ou os campos sejam idênticos entre formatos. Para Microsoft SBOM Tool, avaliar compatibilidade do schema, cobertura dos detectores, manutenção e suporte antes de adotar. Conservar a evidência original e validar relações, licenças e informações perdidas em eventual conversão.

Geradores de SBOM podem fornecer somente metadados de licença; ferramentas de detecção por arquivo ajudam a verificar textos, avisos e recursos incorporados. ORT pode combinar resolução, scanners, avaliação de política e relatórios. Nenhum deles garante que o conteúdo efetivamente distribuído está completamente inventariado. Conferir a documentação da versão adotada, validar dependências opcionais e variantes e evitar executar scripts de instalação ou build não confiáveis com permissões elevadas.

## Identificação e avaliação de licenças

1. Coletar metadados declarados no registro e manifesto, arquivos LICENSE/COPYING/NOTICE, cabeçalhos, textos do fornecedor, evidências do artefato e termos específicos por arquivo.
2. Normalizar identificadores e expressões sem perder o valor bruto ou a fonte. Aplicar a [política de licenças de terceiros](../policies/dependency-licenses.md) para AND, OR, WITH, versões e referências customizadas.
3. Comparar declaração e detecção. Quando houver divergência, não escolher o valor mais permissivo; investigar versão, proveniência, composição do pacote e escopo de cada texto. Não transformar múltiplas licenças detectadas em uma escolha OR sem evidência.
4. Classificar conforme o contexto de uso/distribuição e obrigações verificadas. Registrar termos desconhecidos e revisão pendente; não marcar como permitido apenas por ausência de alerta.
5. Resolver incompatibilidades por atualização, substituição, remoção segura conforme o [padrão de qualidade de código](code-quality.md), mudança de distribuição ou obtenção de direitos válidos. Revalidar após a alteração.

Exemplo fictício: um pacote possui manifesto MIT, mas inclui uma fonte sob OFL-1.1 e um arquivo de terceiros com termos próprios. Preservar as evidências por material, verificar se os arquivos estão no bundle distribuído, avaliar obrigações de cada um e corrigir o relatório. O manifesto não relicencia os demais arquivos.

### Metadados ausentes e falsos positivos

Distinguir ausência de informação de ausência de obrigações. Um scanner pode omitir componentes, detectar texto de exemplo, interpretar incorretamente uma licença ou herdar informação de outro pacote. Investigar a ocorrência específica e preservar evidências. Corrigir a configuração ou registrar curadoria específica, com versão, caminho ou artefato, justificativa, fonte e reavaliação. Não ocultar um componente desconhecido mediante exclusão global.

A curadoria corrige dados e classificação com evidência; exceção interna é decisão autorizada sobre política. Ambas devem ser rastreáveis; a segunda segue responsável, aprovação e expiração da política. Termos indefinidos ou direitos insuficientes impedem declarar conformidade.

## Atribuições e validação de artefatos

Manter textos de licenças, avisos de copyright, NOTICE, créditos de assets, indicações de alteração, ofertas ou referências de código-fonte e demais materiais conforme os termos efetivos e o contexto. O arquivo THIRD-PARTY-NOTICES é uma opção de agregação, não um nome universal obrigatório nem substituto de requisitos específicos.

- Relacionar cada aviso ao componente, versão e conteúdo efetivamente entregue, com fonte verificável. Preservar avisos de terceiros e textos exigidos; não gerar créditos genéricos que omitam titulares ou termos.
- Gerar ou atualizar avisos na mesma mudança que altera o inventário relevante. Revisar o resultado, inclusive licenças múltiplas e ativos manuais. Evitar duplicação de texto sem perder vínculo e atribuição de cada ocorrência.
- Validar o artefato final após empacotamento, minificação ou publicação de imagem: confirmar presença e acessibilidade dos avisos e demais materiais exigidos. Um arquivo na raiz do repositório não comprova que o material acompanha a distribuição.
- Verificar onde o destinatário acessa os avisos conforme tipo de produto (arquivo distribuído, seção de informações legais, pacote ou outro meio permitido). Validar obrigações adicionais de código-fonte ou modificação quando aplicáveis; não afirmar que apenas um arquivo de avisos satisfaz todas as licenças.

Exemplo fictício: uma biblioteca web incorpora um conjunto de ícones e um componente de terceiros no bundle. Conferir ambos no inventário, gerar avisos adequados, inspecionar o pacote que será publicado e verificar se o consumidor recebe os materiais exigidos.

## CI, políticas e evidências

| Momento | Controle |
| --- | --- |
| PR | Verificar alterações de manifestos, lockfiles, assets, código incorporado e política; avaliar impactos no inventário e avisos |
| Linha de integração | Inventário e relatório completos conforme escopo; referência versionada e comparável |
| Periodicamente | Reavaliar curadorias, exceções, componentes e qualidade de metadados; detectar alterações de política |
| Antes de distribuição | Validar SBOM do artefato efetivo, decisões de licença, avisos e obrigações aplicáveis |

Começar por advisory para visibilidade e triagem, estabelecer baseline tecnicamente válida e evoluir para gates incrementais e enforcement. Separar dívida conhecida de componentes novos ou alterados; não considerar um componente previamente existente automaticamente aprovado. Uma referência histórica não autoriza distribuição incompatível. Não permitir que advisory substitua comprovação dos direitos necessários antes de distribuir.

| Resultado | Tratamento |
| --- | --- |
| Execução completa, política atendida | Registrar aprovação técnica e evidências |
| Execução completa, pendências advisory | Triar e regularizar; não declarar conformidade plena |
| Violação de política ou revisão obrigatória pendente em gate | Bloquear conforme política; resolver ou encaminhar decisão competente |
| Falha técnica, saída inválida ou cobertura incompleta | Falhar o controle; não aprovar nem promover baseline |
| Não aplicável | Justificar escopo; não registrar como execução aprovada |

Comparar identidades, ocorrências, escopos, versões, expressões, classificação, exceções e artefatos, não apenas contagem. Mudanças de scanner, cobertura, política ou versão de schema exigem avaliar comparabilidade. Consolidar somente resultados completos das etapas obrigatórias e manter referência anterior quando houver falha. Relatórios e políticas de licenças devem permanecer distinguíveis dos de [segurança de software](software-security.md), ainda que compartilhem inventário e execução.

Versionar configuração e política, registrar comandos, ferramentas, versões, entradas e resultados. Preservar evidência de cobertura, revisão de licenças, decisões, avisos e validade de exceções. Não introduzir efeitos de deploy ou publicação na análise. A eventual disponibilização de SBOM ao destinatário depende de política, obrigações e autorização, pois pode revelar componentes privados.

## Retenção, revisão e entrega do SBOM

Definir política de retenção por tipo de evidência antes de automatizar a publicação. O responsável pelo produto e pelo compliance deve aprovar prazos considerando ciclo de vida, versões ainda distribuídas ou implantadas, suporte, capacidade de investigação, obrigações contratuais e legais, privacidade e custos. Não há prazo universal aplicável a todos os projetos.

| Evidência | Quando guardar | Prazo ilustrativo para uma política inicial |
| --- | --- | --- |
| PR e builds não distribuídos | Resultado, escopo, commit e evidências de decisões e falhas | 90 dias após encerramento da PR ou execução |
| Linha de integração e análises periódicas | Inventário validado, relatórios e histórico de comparação | 180 dias após execução; preservar baseline vigente e evidências referenciadas até substituição válida e revisão |
| Releases e artefatos distribuídos ou implantados | SBOM do artefato efetivo, digest, política, decisões, avisos e evidências de validação | Durante distribuição, operação e suporte da versão, mais 12 meses após o término do último desses períodos |

Os prazos são exemplos propostos, sujeitos à aprovação; não constituem obrigação normativa. Preservar evidências de decisões, exceções e correções enquanto necessárias ao artefato e aos prazos aplicáveis. Não apagar evidência vinculada a investigação, auditoria, litígio, obrigação de preservação ou versão ainda em uso apenas por expiração do armazenamento padrão de CI. Conciliar requisitos de retenção, descarte seguro e proteção de dados com o responsável competente. Definir responsável, início da contagem, armazenamento durável, acesso, integridade, recuperação e revisão periódica; não depender exclusivamente de links temporários de pipelines.

### Publicação e atualização

- Gerar e validar SBOM para cada versão ou artefato efetivamente distribuído quando o controle for adotado ou exigido; se builds distintos produzirem conteúdo diferente, preservar identidade e inventário de cada um. Corrigir erros de inventário por revisão identificada, mantendo vínculo ao mesmo artefato e histórico de versões do SBOM; uma mudança de conteúdo do software exige inventário correspondente ao novo artefato.
- Entregar o SBOM ao destinatário quando exigido por contrato, legislação, política aprovada ou compromisso de distribuição. Para software público, considerar disponibilizá-lo como artefato da release ou atestação vinculada ao digest. Para software interno, manter acesso aos responsáveis autorizados; para distribuição restrita, usar portal autenticado, registro de artefatos ou outro canal acordado. Não tornar público automaticamente o inventário de software privado.
- Definir formato/schema, identificação do produto e versão, associação ao artefato, integridade, canal, permissões e procedimento de acesso a revisões e correções. Validar o documento que será entregue e a capacidade de o destinatário autorizado recuperá-lo. Registrar data, versão, destino ou canal e evidência de publicação.
- Revisar informações sensíveis antes de disponibilizar. Não incluir credenciais, caminhos internos desnecessários ou dados não autorizados. Se a política permitir limitar informações da cópia destinada ao consumidor, manter inventário completo sob acesso adequado, declarar escopo e lacunas da versão entregue e verificar que ela satisfaz as obrigações aplicáveis. Não redigir de forma a mascarar componentes ou obrigações exigidas.
- Distinguir entrega de SBOM, entrega de avisos de terceiros e disponibilização de código-fonte quando exigida: um documento não substitui os demais. Manter falhas de geração ou cobertura visíveis e resolver pendências obrigatórias antes da distribuição.

## Alternativas e exceções

Projetos pequenos podem iniciar com grafo resolvido, inventário manual de assets e revisão dos avisos, evoluindo para SBOM estruturado e automação conforme risco. Quando um gerador não cobrir determinada variante ou arquivo, complementar com evidências manuais ou outra ferramenta e registrar limites. Exceções de política não dispensam os direitos necessários e obrigações aplicáveis.

## Validação

Usar o [checklist de compliance e SBOM](../checklists/license-compliance.md). Testar a política adotada com casos sintéticos de AND, OR, WITH, expressão inválida, metadado ausente, componente duplicado, exceção expirada, aviso faltante e falha técnica; verificar o comportamento do gate antes de torná-lo obrigatório. Não usar materiais privados ou credenciais em fixtures.

## Referências públicas

- [SPDX: expressões de licença, versão 2.3](https://spdx.github.io/spdx-spec/v2.3/SPDX-license-expressions/) — interpretação conforme versão.
- [SPDX License List](https://spdx.org/licenses/) — identificadores e termos.
- [CycloneDX: especificação](https://cyclonedx.org/specification/overview/) — modelo e formatos de inventário.
- [CycloneDX: SBOM](https://www.cyclonedx.org/capabilities/sbom/) — componentes e relações.
- [CycloneDX para npm](https://github.com/CycloneDX/cyclonedx-node-npm) — inventário Node.js/npm.
- [CycloneDX Maven Plugin](https://github.com/CycloneDX/cyclonedx-maven-plugin) — dependências Maven.
- [CycloneDX Gradle Plugin](https://github.com/CycloneDX/cyclonedx-gradle-plugin) — configurações e módulos Gradle.
- [CycloneDX Python](https://github.com/CycloneDX/cyclonedx-python) — fontes de inventário Python.
- [Syft](https://anchore.com/syft/) — inventário de imagens e sistemas de arquivos.
- [ScanCode Toolkit: detecção de licenças](https://scancode-toolkit.readthedocs.io/en/latest/explanation/scancode-license-detection.html) — evidências de textos e avisos.
- [OSS Review Toolkit](https://oss-review-toolkit.org/ort/docs/intro) — análise, avaliação de política e relatórios.
- [REUSE Specification](https://reuse.software/spec/) — identificação de licença e copyright por arquivo.
- [CycloneDX .NET](https://github.com/CycloneDX/cyclonedx-dotnet) — inventário de projetos .NET.
- [CycloneDX Go modules](https://github.com/CycloneDX/cyclonedx-gomod) — inventários de módulo, aplicação e binário Go.
- [CycloneDX Rust Cargo](https://github.com/CycloneDX/cyclonedx-rust-cargo) — inventário conforme alvos e configuração Cargo.
- [CycloneDX PHP Composer](https://github.com/CycloneDX/cyclonedx-php-composer) — inventário Composer.
- [Syft: catalogadores](https://oss.anchore.com/docs/guides/sbom/catalogers/) — cobertura por ecossistema e tipo de alvo.
- [Syft: formatos de saída](https://oss.anchore.com/docs/guides/sbom/formats/) — SPDX, CycloneDX e limites de representação.
- [Microsoft SBOM Tool](https://github.com/microsoft/sbom-tool) — geração SPDX de inventário de artefatos e componentes de build.

Voltar ao [catálogo de padrões](README.md).
