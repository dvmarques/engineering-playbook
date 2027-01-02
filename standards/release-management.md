# Gestão de releases e versionamento

**Nível:** recomendado para adoção do processo; obrigatório para controles de publicação definidos pelo projeto quando adotados.

**Aplicabilidade:** software, bibliotecas, documentação versionada, SDKs, imagens, ferramentas e serviços com versões identificáveis. Adequar o processo ao contrato público, modelo de distribuição, linhas suportadas e criticidade.

**Maturidade:** padrão documentado, exemplos e modelos ilustrativos; nenhuma release, tag ou publicação executada nesta entrega.

## Objetivo

Publicar versões rastreáveis, com conteúdo, compatibilidade, aprovação, artefatos e evidências identificados. Permitir manutenção, comunicação de mudanças e recuperação sem alterar indevidamente versões já disponibilizadas.

Aplicar a [governança Git](git-workflow.md) para origem e destino das mudanças e o [padrão de CI/CD](ci-cd.md) para build, gates, integridade, promoção e recuperação. Uma integração de código, uma tag, uma publicação de pacote e um deploy são eventos distintos, ainda que automatizados em sequência.

## Responsabilidades e regras

- O responsável pela versão define contrato, escopo, linhas suportadas, versionamento e critérios de publicação; o autor prepara mudanças e documentação; o revisor verifica conteúdo, compatibilidade e evidências. A autoridade de release aprova a publicação e, quando aplicável, a autoridade operacional aprova a implantação.
- Vincular versão a mudanças rastreáveis, PRs, commit final, tag, artefatos, digests, resultados de testes e decisões. Não publicar com base apenas em uma versão de manifesto ou em CI verde de commit diferente.
- Proteger tags e registros contra alteração não autorizada. Não reutilizar identificador publicado para conteúdo diferente; corrigir por nova versão e comunicar consumidores.
- Definir cadência, canais de distribuição, suporte, política de depreciação e manutenção. Não presumir que toda integração gere release ou que toda release autorize deploy.

## Versionamento

Preferir Semantic Versioning (SemVer) quando existir um contrato público de compatibilidade definido. O contrato pode incluir APIs, comportamento documentado, CLI, formatos de dados, interfaces de configuração e compatibilidade de plataforma. Para documentação ou serviços sem contrato versionado para consumidores, CalVer ou outra convenção identificável pode ser adequada; documentar sem misturar semânticas.

| Alteração | Incremento SemVer para versão estável 1.0.0 ou superior |
| --- | --- |
| Correção compatível de comportamento | PATCH: 2.4.1 → 2.4.2 |
| Funcionalidade compatível ou depreciação de API pública | MINOR: 2.4.1 → 2.5.0 |
| Mudança incompatível no contrato público | MAJOR: 2.4.1 → 3.0.0 |

Em uma release com várias mudanças, aplicar o incremento exigido pela alteração de maior impacto; zerar componentes inferiores quando incrementar major ou minor. Uma alteração interna ou documental sem mudança de contrato não exige por si só uma nova versão; se publicada, seguir a política estabelecida. Mudanças substanciais de comportamento, dependências, runtime ou schema podem ser incompatíveis mesmo sem alteração da assinatura de uma API. Não classificar automaticamente pela nomenclatura de commits ou tamanho do diff.

SemVer considera 0.y.z desenvolvimento inicial: a API pública não é considerada estável. Definir convenção explícita antes de 1.0.0 para avisar quebras e requisitos de migração; por exemplo, reservar minor para mudanças incompatíveis e patch para correções compatíveis. Isso é uma política adicional, não garantia da especificação. A versão 1.0.0 estabelece o contrato público estável conforme o projeto.

### Pré-releases e metadados

- Usar identificadores como 2.5.0-alpha.1, 2.5.0-beta.1 e 2.5.0-rc.1 para versões candidatas não estáveis, quando necessário. A precedência de uma pré-release é inferior à versão normal correspondente. Cada candidato publicado tem identidade própria; não sobrescrever RC anterior.
- Metadados de build, como 2.5.0+build.42, não alteram precedência SemVer. Não usá-los como mecanismo único de ordenação ou distinção de versões em registros que os normalizam ou ignoram. Verificar regras do ecossistema.
- Separar canais estável e de pré-release, e impedir seleção involuntária pelo canal padrão. Validar o candidato final e o conteúdo produzido para a versão estável; mudança de metadados de versão ou empacotamento pode gerar artefato diferente do RC, exigindo validação correspondente.
- Em monorepos, definir versionamento conjunto (lockstep) ou independente por componente, relações entre versões e escopo de publicação. Registrar releases coordenadas; não exigir incremento de todo módulo sem motivo em modelo independente.

### Tags e identidade

Preferir tags anotadas como v2.5.0 (o prefixo v é convenção Git, não parte do SemVer). Para múltiplos componentes independentes, usar convenção inequívoca, como component-a/v2.5.0. Registrar correspondência com a versão do pacote, imagem ou aplicativo; alguns ecossistemas possuem também número de build monotônico, que deve ser gerenciado separadamente.

Criar tag no commit final validado da linha apropriada, não no HEAD implícito ou na branch de preparação antes da integração. Usar assinatura quando exigida, verificando identidade e confiança da chave. Proteger tags, restringir criação e não mover ou excluir tags publicadas como procedimento de correção. Antes da publicação, verificar se a versão/tag já existe e se o conteúdo corresponde à identidade esperada; tratar colisões como falha. A criação de tag pode disparar automações: conferir gatilhos e autorização previamente.

## Changelog e release notes

Manter changelog versionado com mudanças relevantes ao usuário ou mantenedor. Separar conteúdo ainda não publicado das versões anteriores. Registrar versão e data efetiva da publicação, agrupar por natureza da mudança (adicionado, alterado, depreciado, removido, corrigido, segurança), usar links a issues/PRs quando apropriado e preservar histórico. Não copiar indiscriminadamente todos os commits nem divulgar informações privadas.

Preferir uma entrada coerente por mudança rastreável, sem duplicar descrição a cada ajuste da mesma issue. Na preparação, mover para a seção da versão apenas o escopo aprovado; deixar mudanças futuras em Não publicado. Conferir se a versão no changelog e nos manifestos corresponde ao candidato. Se a data inicialmente planejada mudar, registrar a data efetiva de publicação sem reescrever a história.

Release notes são comunicação da entrega: resumir benefícios, correções, mudanças incompatíveis, depreciações, requisitos de atualização, limitações conhecidas e referências de distribuição. A geração automática a partir de PRs/commits pode apoiar o trabalho, mas exige revisão de escopo, classificação, linguagem, confidencialidade e instruções de migração. Avisos de segurança sujeitos a divulgação coordenada seguem processo apropriado; não expor credenciais ou detalhes privados.

Consultar o [modelo de release notes](../templates/release-notes.md).

## Fluxo de publicação

![Fluxo de release e hotfix: seleção, versão, integração, validação, autorização, publicação e propagação](../diagrams/release-publication.svg)

[Fonte Mermaid](../diagrams/release-publication.mmd)

O diagrama representa o fluxo lógico comum. Correções antes da publicação exigem novo candidato e revalidação; após a publicação, preservar a identidade da versão e seguir o procedimento de recuperação. A verificação da publicação não equivale a aprovação de deploy. A sincronização deve ser concluída nas linhas aplicáveis, inclusive quando a publicação necessitar de correção posterior.

### Release regular

1. Definir escopo, versão, critérios de compatibilidade, riscos, consumidores, janela e plano de recuperação. Identificar a linha e o candidato.
2. Preparar alterações necessárias de versão, changelog, documentação, notas, migrações e dependências. Revisar o diff em relação à última versão da mesma linha, não apenas à última PR.
3. Validar o candidato com build, testes, qualidade, segurança, licenças, inventário/SBOM e verificações de artefatos conforme aplicabilidade. Para bibliotecas, verificar contratos e versões suportadas de consumidores; para serviços, validar migrações e configuração.
4. Integrar por PR conforme governança. Conferir o commit final resultante e repetir verificações pertinentes, especialmente se a integração alterou o conteúdo. Preparar artefatos finais reproduzíveis, identificados por digest, com evidências e avisos correspondentes.
5. Obter autorização de publicação vinculada à versão, SHA, artefatos e canais. Verificar permissões, exclusividade da versão, tags e destino. Criar tag aprovada, publicar artefatos e notas conforme política e registrar a execução. Se o build depende da tag ou de metadados inseridos na publicação, validar o resultado final antes de disponibilizar; não promover artefato não verificado.
6. Conferir o resultado nos canais autorizados: tag aponta ao SHA correto, versões e digests correspondem, artefatos e avisos acessíveis ao destinatário, release notes corretas. Registrar publicação parcial ou falha sem declarar sucesso.
7. Sincronizar linhas aplicáveis, validar destinos e registrar encerramento. Para deploy, seguir autorização própria, promoção e verificações posteriores de CI/CD.

### GitHub Flow

![GitHub Flow: linha de integração e versões por tag](../diagrams/github-flow.svg)

[Fonte Mermaid](../diagrams/github-flow.mmd)

Preparar e revisar mudanças por branches temporárias de main e integrar conforme política, preferindo squash para PRs comuns. Selecionar o SHA final aprovado para a versão, mesmo que main tenha evoluído posteriormente. Se houver estabilização ou manutenção de versão anterior, usar linha temporária ou de manutenção apropriada e propagar correções seletivamente quando necessário. Não criar develop apenas para realizar releases.

### GitFlow

![GitFlow: promoção de release e sincronização](../diagrams/gitflow-release.svg)

[Fonte Mermaid](../diagrams/gitflow-release.mmd)

Partir do candidato de develop; usar release/* quando a estabilização precisar ocorrer em paralelo. Integrar a release na linha estável por merge commit, preservando ancestralidade; revalidar o SHA integrado e publicar mediante autorização. Sincronizar main (ou master) em develop por PR com merge commit, resolver conflitos e preservar mudanças futuras. Não incluir alterações novas de develop ainda não aprovadas na release. Quando todo develop estiver aprovado e não houver estabilização paralela, promover diretamente segundo a governança Git.

### Hotfix

![GitFlow: hotfix na versão estável e propagação](../diagrams/gitflow-hotfix.svg)

[Fonte Mermaid](../diagrams/gitflow-hotfix.mmd)

Identificar a versão realmente afetada por tag, commit e artefato. Se a linha estável atual não representa essa versão, partir da tag afetada ou branch de manutenção apropriada. Corrigir com escopo mínimo, teste de regressão, avaliação de risco e verificações aplicáveis. Usar PATCH se a correção for compatível; urgência não autoriza classificar mudança incompatível como patch.

No GitHub Flow, integrar em main quando ela representar o conteúdo elegível para publicação; caso contrário, publicar a correção na linha de manutenção e propagá-la por PR a main. No GitFlow, integrar por merge commit na linha estável apropriada e propagar a partir dela a develop, releases em estabilização e demais linhas suportadas afetadas. Em linhas divergentes, aplicar seletivamente a correção e registrar relação com a origem; não mesclar mudanças futuras na versão afetada.

A aprovação emergencial pode usar fluxo acelerado definido, mas não dispensar evidências mínimas, identidade da versão, autorização e verificação de segurança. Registrar exceções autorizadas e revalidação posterior. Encerrar somente após verificar a presença e o comportamento da correção em todos os destinos pertinentes. Excluir branch temporária apenas quando commits necessários e referências duráveis estiverem preservados, conforme governança Git.

## Publicação, recuperação e suporte

Separar candidato, versão publicada, artefato distribuído e versão em execução. Preferir promover artefatos imutáveis conforme CI/CD; uma versão pode ter vários artefatos por plataforma, cada qual com identidade própria. Não presumir que publicar um pacote ou criar uma release de Git implante o software. Validar canais, permissões e aprovações independentemente.

| Situação | Tratamento |
| --- | --- |
| Falha antes de qualquer publicação | Corrigir o candidato, revalidar e obter aprovação atualizada; verificar se a versão/tag foi reservada antes de reutilizar identificador |
| Publicação parcial com identidade correta | Registrar destinos publicados e pendentes; retomar apenas operações idempotentes do mesmo conteúdo, se suportado e autorizado |
| Conteúdo incorreto já disponibilizado | Interromper distribuição adicional; avaliar depreciação, retirada ou nova versão corretiva; comunicar consumidores; não sobrescrever |
| Regressão após deploy | Interromper promoção; avaliar rollback ao artefato/configuração anteriores ou correção adiante, com autorização e revalidação |
| Migração de dados incompatível | Executar plano de recuperação autorizado; não presumir que reverter binário restaure estado |
| Hotfix em linha antiga | Publicar nova versão nessa linha, propagar correção e manter relação entre releases |

Quando uma tag ou versão já estiver publicada, não mover, substituir conteúdo ou apagar evidências para disfarçar falha. Se houver necessidade excepcional de retirada por segurança, legalidade ou incidente, obter autorização, registrar motivo, preservar evidências restritas e considerar cópias que já chegaram a consumidores. Não presumir que unpublish seja possível ou reverta instalações.

Preservar artefatos anteriores, configuração e evidências conforme ciclo de vida, retenção e obrigações. Verificar compatibilidade de dados e contratos, vulnerabilidades e direitos de distribuição antes de rollback. Em caso de incidente, registrar versão afetada, alcance conhecido, contenção, decisão de recuperação, verificação posterior e comunicação necessária. Definir linhas suportadas e datas/condições de fim de suporte; não manter branches antigas sem política explícita.

## Exemplos ilustrativos

| Cenário | Versão e decisão |
| --- | --- |
| 2.4.1 com correção compatível | 2.4.2; validar regressão |
| 2.4.1 com funcionalidade compatível e depreciação | 2.5.0; documentar alternativas e prazo de remoção |
| 2.4.1 com remoção de contrato público | 3.0.0; comunicar quebra, migração e consumidores |
| 2.5.0-rc.1 com correção antes da estabilidade | Novo candidato 2.5.0-rc.2; validar novamente antes de 2.5.0 |
| 2.4.1 em produção e 3.0.0 em desenvolvimento | Patch compatível 2.4.2 a partir da linha afetada; propagar sem publicar 3.0.0 |
| Pacote 2.5.0 publicado com erro de empacotamento | Corrigir e publicar 2.5.1 se compatível; avisar consumidores e preservar identidade de 2.5.0 |

## Automação e evidências

Ferramentas como Release Please ou Changesets podem preparar versões e changelog conforme a estratégia escolhida; recursos de releases e registros de pacotes podem distribuir artefatos. São alternativas, não requisitos. Validar convenções de commits, versionamento por componente, modo de pré-release, autorização, prevenção de colisões, identidade de artefatos e tratamento de falhas antes de ativar. Não habilitar publicação automática por simples alteração de manifesto ou merge sem política aprovada. As configurações executáveis serão detalhadas nos perfis e modelos apropriados.

Registrar versão, canal, data, escopo, linha, SHA, tag, artefato/digest, versão anterior, gates, autorização, avisos, publicação verificada, sincronização e pendências. Para alterações incompatíveis, preservar instruções de migração e evidência de compatibilidade; para hotfix, vínculo à versão afetada e destinos da propagação. Consultar os padrões de [CI/CD](ci-cd.md) e [compliance de licenças e SBOM](license-compliance.md) para retenção e evidências.

## Alternativas e exceções

Projetos pequenos podem publicar manualmente, desde que a identificação, a aprovação, as verificações e a recuperação sejam rastreáveis. Serviços com entrega contínua podem usar versões por commit e promoção de artefatos conforme política documentada; bibliotecas e APIs públicas podem exigir SemVer e múltiplas linhas suportadas. Não impor GitFlow, assinatura ou ferramenta universal quando o controle equivalente atender ao risco e aos requisitos. Exceções devem ter justificativa, escopo, responsável, aprovação e validade; nunca criar direitos ou autorizações inexistentes.

## Validação

Usar o [checklist de release](../checklists/release-management.md). Testar inicialmente em repositório ou registro isolado e autorizado, sem publicar em canais reais: seleção de incremento, candidato divergente, tag já existente, falha de gate, artefato incorreto, publicação parcial, ausência de autorização, hotfix em linha antiga e propagação. Verificar recuperação e rollback conforme aplicabilidade. Não executar release real apenas para testar o padrão.

## Referências públicas

- [Semantic Versioning](https://semver.org/) — precedência, compatibilidade e imutabilidade das versões.
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) — organização de mudanças para pessoas.
- [Git: tag](https://git-scm.com/docs/git-tag) — tags anotadas e assinadas.
- [GitHub: releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) — publicação vinculada a versões.
- [GitHub: notas de release geradas automaticamente](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes) — apoio à preparação de notas.
- [Release Please](https://github.com/googleapis/release-please) — preparação de versões e changelog.
- [Changesets](https://github.com/changesets/changesets) — versionamento e changelog de pacotes, inclusive monorepos.
- [Calendar Versioning](https://calver.org/) — alternativa de convenção temporal.

Voltar ao [catálogo de padrões](README.md).
