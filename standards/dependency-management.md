# Gestão e atualização de dependências

**Nível:** recomendado para adoção do processo; obrigatório para os controles definidos pelo projeto quando adotados.

**Aplicabilidade:** aplicações, bibliotecas, monorepos, runtimes, SDKs, plugins de build, ferramentas, imagens-base e dependências de automação.

**Maturidade:** padrão documentado; configurações e comandos ilustrativos, sem implantação em projetos consumidores.

## Objetivo

Reduzir obsolescência, exposição a vulnerabilidades e custo de migração, mantendo builds reproduzíveis, contratos compatíveis e evidências de validação. Preferir a versão estável mais recente compatível e validada; não permanecer em uma geração anterior apenas por conveniência nem atualizar cegamente para a maior versão disponível.

## Política de seleção

O responsável técnico define plataformas suportadas, critérios de compatibilidade, cadência e gates. O autor investiga e valida o conjunto resolvido; o revisor verifica riscos, escopo e evidências. O responsável autorizado aprova desvios, conforme risco.

| Critério | Decisão |
| --- | --- |
| Versão estável | Selecionar a mais recente dentre as versões estáveis compatíveis, com base em fontes oficiais e data da avaliação |
| Compatibilidade | Conferir runtime, SDK, compilador, framework, plugins, BOM, peers, APIs e consumidores |
| Manutenção | Considerar suporte, fim de vida, disponibilidade de correções e saúde do projeto; planejar migração antes de perder suporte |
| Segurança | Verificar vulnerabilidades, origem e integridade; priorizar remediação conforme risco |
| Licenças | Reavaliar termos e conteúdo efetivamente distribuído; uma nova versão pode ter licença diferente |
| Pré-release, snapshot ou branch móvel | Evitar em entregas estáveis; exceção de escopo limitado, versão identificável, justificativa e plano de saída |
| Incompatibilidade | Planejar migração coordenada, ou manter temporariamente a última versão compatível com justificativa e prazo de reavaliação |

Consultar changelog, notas de release, matriz de compatibilidade e instruções de migração. Distinguir a última versão publicada da última estável, da versão mais recente permitida pelo intervalo atual e da versão efetivamente resolvida. Tags como latest e stable dependem do ecossistema; não presumir que sejam imutáveis ou corretas.

SemVer orienta a avaliação de mudanças major, minor e patch quando adotado pelo fornecedor; não garante compatibilidade. Tratar mudanças de APIs experimentais e versões 0.x com atenção. Outros esquemas de versão exigem regras próprias. Patch pode conter regressão e major pode ser adotado sem atraso quando compatível e validado.

A preferência pela versão estável mais recente não exige atualizar todos os componentes de uma vez. Quando houver impedimento, registrar versão atual, candidata, incompatibilidade comprovada, responsável, risco, prazo e plano de migração. Não fixar major antigo indefinidamente.

## Declaração, resolução e integridade

Inventariar dependências diretas, transitivas, build, testes, runtime, ferramentas e artefatos distribuídos. Centralizar versões relacionadas quando o ecossistema oferecer mecanismo apropriado (BOM, plataforma, catálogo, constraints ou configuração comum). Não duplicar versões manualmente quando a plataforma já as gerencia, salvo override justificado.

- Versionar manifestos, lockfiles e configuração de resolução pertinentes ao projeto. Atualizar manifesto e lockfile juntos, por ferramenta suportada; não editar lockfiles manualmente sem procedimento validado.
- Fixar versões do runtime, gerenciador e ferramentas de build de forma reproduzível. Em aplicações, usar resolução congelada nas etapas de CI e empacotamento; bibliotecas devem também validar os intervalos e consumidores suportados. O lockfile usado para testar uma biblioteca não fixa necessariamente as versões resolvidas pelo consumidor.
- Quando não houver lockfile nativo para todo o grafo, fixar versões de dependências e plugins, controlar fontes e preservar o grafo efetivamente resolvido. Evitar intervalos móveis, snapshots, tags mutáveis e downloads sem verificação em builds de release.
- Usar registros e fontes autorizados, HTTPS e verificação de integridade conforme ecossistema (hashes, checksums, assinaturas ou atestações disponíveis). Não confundir existência de hash com autenticidade. Evitar fallback não controlado entre registros públicos e privados, nomes semelhantes e dependências de origem inesperada.
- Executar resolução e instalação em ambiente isolado, com credenciais mínimas e sem acesso de escrita desnecessário. Avaliar scripts de instalação e plugins como código executável; não usar segredos de produção em jobs de atualização.

| Ecossistema | Controle ilustrativo |
| --- | --- |
| Node.js | package-lock.json, pnpm-lock.yaml ou yarn.lock conforme gerenciador; npm ci ou equivalente congelado; revisar peers, workspaces e overrides |
| Java/Maven | dependencyManagement/BOM, versões de plugins, POM efetivo e mvn dependency:tree; BOM não é lockfile completo |
| Gradle/Android | Catálogo de versões, plataformas, constraints e dependency locking quando adequado; conferir configurações, variantes e plugins |
| Python | Lockfile ou requisitos resolvidos com versões e hashes quando suportados; validar ambiente e marcadores de plataforma |
| .NET | Gerenciamento central de versões quando aplicável; packages.lock.json e restauração em modo bloqueado quando configurados |
| Go | go.mod e go.sum; conferir grafo e versão selecionada, diretivas replace e plataforma; go.sum verifica conteúdo, não é lockfile tradicional |
| Rust | Cargo.lock conforme política e tipo de projeto; build com --locked; conferir features e alvos |
| Ruby/Bundler | Gemfile e Gemfile.lock conforme política; bundle install em modo frozen/deployment para aplicações; conferir versão Ruby, plataformas e grupos |
| PHP/Composer | composer.json e composer.lock conforme política; composer install com lockfile validado; conferir versão PHP, extensões, plataforma, plugins e scripts |
| Imagens e automações | Digest de imagem e SHA completo de ações de terceiros quando possível; manter referência da versão humana e mecanismo de atualização |

As opções são ilustrativas, não exaustivas. A matriz contempla os ecossistemas exemplificados no padrão de compliance e SBOM; perfis tecnológicos detalharão suas configurações. Conferir a documentação da versão adotada. Em Ruby e PHP, validar a consistência entre manifesto e lockfile antes de instalar; para bibliotecas, o lockfile de desenvolvimento não determina a resolução do consumidor. Em Composer, verificar também requisitos da plataforma real; não usar a opção de ignorá-los como solução de incompatibilidade. Catálogos e BOMs centralizam ou influenciam versões; não presumir que substituem verificação do grafo ou garantem compatibilidade de todos os componentes.

### Dependências transitivas e overrides

Identificar quem introduz cada componente, a versão solicitada e a efetivamente selecionada. Preferir atualizar a dependência direta, BOM ou plataforma responsável pela transitiva. Quando necessário, usar override, constraint, exclusão ou patch suportado, com evidência de compatibilidade, responsável, motivação, escopo, expiração e condição de retirada.

Não forçar uma versão transitiva apenas para eliminar um alerta; verificar API/ABI, comportamento, dependências relacionadas, testes e artefato final. Não excluir dependências necessárias nem adicionar dependência direta artificialmente para esconder conflito. Se um componente não tiver correção compatível, considerar substituição, mitigação e plano de migração conforme o [padrão de segurança](software-security.md).

## Processo de atualização

1. Identificar versões atuais declaradas e resolvidas, componentes obsoletos, vulnerabilidades, EOL, origem, riscos e versões candidatas.
2. Escolher alvo estável compatível; consultar notas oficiais, matriz de suporte, mudanças de licença, migrações, contratos e dependências relacionadas.
3. Definir escopo atômico: atualização independente ou conjunto coerente de componentes acoplados. Registrar versão anterior, alvo, motivação, critérios de aceite e estratégia de reversão.
4. Criar branch e PR rastreáveis; atualizar manifestos, lockfiles, configurações, documentação e código necessário no mesmo conjunto quando a compatibilidade exigir.
5. Resolver em ambiente controlado, comparar grafo antes/depois e validar build, testes, segurança, licenças, artefatos e contratos.
6. Integrar apenas após revisão e gates aplicáveis. Acompanhar regressões e, se necessário, reverter ou corrigir conforme plano. Reconciliar propostas automáticas que se tornaram obsoletas.

### Agrupamento e mudanças incompatíveis

| Situação | Estratégia |
| --- | --- |
| Dependência isolada de baixo risco | PR pequena e independente |
| Pacotes de uma mesma família, framework e plugins acoplados | Grupo coerente, alinhado à matriz de compatibilidade, com validação conjunta |
| Major com alteração de contrato, runtime, banco ou protocolo | Planejamento específico, migração de consumidores e testes de compatibilidade |
| Vulnerabilidade urgente | PR focada e fluxo acelerado autorizado; não aguardar lote rotineiro |
| Atualizações independentes de alto risco | Separar para facilitar diagnóstico e reversão |

Não agrupar todos os upgrades indiscriminadamente. Agrupar somente quando reduzir trabalho sem perder rastreabilidade, ou quando versões interdependentes precisarem ser integradas atomicamente. Caso não seja possível chegar diretamente à versão estável mais recente, usar etapas de migração verificáveis, mantendo cada etapa temporária explicitamente planejada. Não integrar parcialmente um grupo que depende de compatibilidade conjunta.

Exemplo fictício: uma biblioteca de interface passa para uma versão que exige novo runtime e novo plugin de compilação. Avaliar o conjunto suportado, atualizar os três em uma PR coerente e validar consumidores. Evitar forçar o novo runtime isoladamente ou manter indefinidamente a biblioteca antiga. Se outro componente impedir a migração, registrar a evidência e tratar o bloqueio.

### Automação e cadência

Usar ferramentas como Dependabot ou Renovate para abrir propostas revisáveis. Configurar os ecossistemas e diretórios realmente existentes, linha de integração apropriada, frequência, limite de PRs, grupos, labels, responsáveis e credenciais específicas. Não habilitar dois bots para os mesmos manifestos sem coordenação.

Como política inicial ilustrativa: detectar atualizações rotineiras semanalmente, triar vulnerabilidades conforme o risco assim que conhecidas e revisar mensalmente pendências, versões sem suporte e exceções. Ajustar frequência à criticidade, volume, capacidade da equipe e requisitos aplicáveis. Uma janela de espera para releases recém-publicadas pode reduzir risco de supply chain; deve ser proporcional, documentada e não atrasar uma correção urgente sem decisão explícita.

As PRs de segurança e as de versão podem ter comportamento diferente conforme ferramenta. Confirmar configurações e cobertura separadamente. Revisar propostas que permanecem abertas, conflitam ou foram substituídas por atualização manual; não fechar alertas sem verificar a versão resolvida e a resolução do risco.

Os exemplos abaixo são fragmentos de configuração, não automações ativas deste repositório. Escolher uma ferramenta; adaptar ao layout, branch, labels, suporte e política de permissões. A execução do bot não autoriza merge.

#### Dependabot (exemplo npm)

Arquivo a adaptar: `.github/dependabot.yml`.

```yaml
version: 2
updates:
  - package-ecosystem: npm
    directory: "/"
    schedule:
      interval: weekly
    open-pull-requests-limit: 5
    cooldown:
      default-days: 7
    labels:
      - dependencies
    groups:
      test-tooling:
        patterns:
          - "vitest"
          - "@vitest/*"
        update-types:
          - minor
          - patch
```

O grupo acima se restringe a atualizações de versão minor/patch da família exemplificada; majors continuam sujeitas à revisão específica. O cooldown de sete dias é ilustrativo e se aplica às atualizações de versão, não às atualizações de segurança do Dependabot. A cadência semanal continua independente da idade mínima de uma release. Conferir suporte ao cooldown, tratamento de transitivas, registros e configuração separada das atualizações de segurança na plataforma. A label deve existir ou ser adaptada ao projeto. Nenhum ecossistema é habilitado por este exemplo no repositório de documentação.

#### Renovate (exemplo npm)

Arquivo a adaptar: `renovate.json`.

```json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "enabledManagers": ["npm"],
  "automerge": false,
  "prConcurrentLimit": 5,
  "minimumReleaseAge": "7 days",
  "internalChecksFilter": "strict",
  "labels": ["dependencies"],
  "packageRules": [
    {
      "matchManagers": ["npm"],
      "matchPackageNames": ["vitest", "@vitest/*"],
      "matchUpdateTypes": ["minor", "patch"],
      "groupName": "test tooling"
    }
  ]
}
```

O exemplo limita escopo, agrupa mudanças relacionadas e aplica idade mínima ilustrativa de sete dias às atualizações rotineiras, com filtro estrito para versões ainda não elegíveis. Atualizações de segurança identificadas pelo Renovate ignoram a verificação de minimumReleaseAge do bot; a detecção de vulnerabilidades precisa estar configurada e disponível. Restrições próprias do gerenciador de pacotes podem continuar impedindo a resolução da versão corretiva; tratar falhas e exceções por risco, sem desativar indiscriminadamente os controles. Definir janela de execução e base branches conforme instalação e política. Validar a configuração com a ferramenta na versão adotada e observar uma execução sem integração automática antes de habilitar o serviço. Renovate e Dependabot não substituem critérios de compatibilidade, segurança ou aprovação.

A idade mínima não comprova integridade, autenticidade ou ausência de código malicioso. Verificar suporte a timestamps, comportamento diante de metadados ausentes, regeneração de lockfiles, atualizações transitivas e integração com o gerenciador de pacotes. A configuração do bot, isoladamente, não garante a mesma proteção para upgrades manuais nem para todas as dependências indiretas. Validar a política com casos de release recente, versão elegível, timestamp ausente e correção urgente; quando houver impedimento, registrar evidência e decidir de forma autorizada.

Não liberar automerge indiscriminadamente. Somente considerar integração automática quando explicitamente autorizada, com regra de baixo risco, proteção de branch, checks obrigatórios completos, política de segurança/licença atendida e rastreabilidade; excluir mudanças críticas, incompatíveis ou com evidências inconclusivas. Não usar tokens privilegiados para contornar gates.

## Validação antes da integração

| Controle | Evidência |
| --- | --- |
| Resolução reproduzível | Instalação/build em ambiente limpo, manifestos e lockfiles consistentes, versões e grafo antes/depois |
| Compatibilidade | Notas de release e matriz de suporte, compilação, tipagem, contratos e variantes |
| Comportamento | Testes unitários, integração, contrato, E2E e regressão proporcionais ao risco |
| Segurança | SCA, segredos e demais controles pertinentes; vulnerabilidade confirmada resolvida ou decisão autorizada |
| Licenças | Inventário/SBOM quando adotado, termos e avisos atualizados conforme conteúdo distribuído |
| Artefato e operação | Empacotamento, inicialização, smoke, consumidores, migrações e métricas pertinentes |
| Reversibilidade | Commit ou artefato anterior identificado, procedimento e impactos em dados/contratos avaliados |

Aplicar os padrões de [qualidade](code-quality.md), [testes](testing-strategy.md), [segurança](software-security.md) e [compliance de licenças](license-compliance.md). Em monorepos, testar consumidores afetados e, se o impacto não puder ser delimitado, executar suíte completa. Para mudanças de bibliotecas públicas, validar versões e plataformas que o contrato promete suportar, não apenas o lockfile do desenvolvimento.

Comparar o grafo efetivamente resolvido e o artefato, não somente o diff do manifesto. Conferir transitivas adicionadas/removidas, fontes alteradas, versões inesperadas, duplicidades, escopos e caminhos de dependência. Um build verde não comprova que a versão vulnerável deixou de ser distribuída; confirmar a ocorrência no inventário e repetir a análise.

Falhas técnicas, resolução parcial, teste obrigatório ausente ou resultado inconclusivo impedem aprovar o controle correspondente. Não desativar verificações, relaxar constraints ou aceitar incompatibilidades silenciosamente para obter aprovação.

## Rollback e exceções

Antes de integrar mudança de alto risco, identificar versão/artefato anterior, grafo e configuração correspondentes. Em caso de regressão, avaliar reversão coerente de manifestos, lockfiles, código e configuração, ou correção adiante quando rollback for inseguro. Preservar artefatos imutáveis; não reconstruir versão anterior com dependências móveis esperando obter conteúdo idêntico.

Mudanças de schema, persistência, protocolo e contratos podem tornar rollback de binário insuficiente. Planejar compatibilidade, migrações, backup e recuperação autorizados conforme risco. Não reintroduzir versão vulnerável ou uso incompatível sem decisão explícita e mitigação. Registrar incidente, validação após recuperação e plano de nova tentativa. A execução de deploy ou rollback operacional exige autorização própria.

Para qualquer adiamento, pin excepcional, override ou uso de pré-release, registrar componente e versão, restrição, evidência, risco, responsável, aprovador quando necessário, prazo e condição de revisão. Não renovar automaticamente. Priorizar componentes sem suporte e vulnerabilidades conforme política.

## Rastreabilidade e acompanhamento

Registrar issue/PR, componente, versão declarada e resolvida antes/depois, origem, escopo, motivo, data da avaliação, fontes oficiais, mudanças de grafo e licença, testes, resultado dos gates, exceções e decisão final. Associar evidência ao commit e artefato.

Monitorar tempo de atualização, componentes sem suporte, PRs antigas, regressões, exceções expiradas, vulnerabilidades e cobertura da automação. Não medir sucesso apenas pela quantidade de PRs mergeadas. Acompanhar mudanças de versão de runtimes e ferramentas junto das bibliotecas.

## Alternativas e exceções

Projetos pequenos podem adotar revisão periódica manual com inventário e checklist, sem bot. Projetos com múltiplos componentes acoplados podem usar plataforma compartilhada e atualizações coordenadas. Manter controles equivalentes e documentar limitações. Versões de suporte prolongado podem ser escolhidas quando a geração mais recente não atender à plataforma, compatibilidade ou requisitos; justificar e revisar. O processo não autoriza alterar projetos consumidores nem executar deploy.

## Validação

Usar o [checklist de gestão de dependências](../checklists/dependency-management.md). Antes de habilitar automação, testar configuração, limites, agrupamento, permissões e abertura de propostas em contexto autorizado, e verificar falhas e critérios de bloqueio. Os exemplos de configuração são ilustrativos, não homologados.

## Referências públicas

- [Semantic Versioning](https://semver.org/) — semântica de versões quando adotada.
- [Dependabot: opções de configuração](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference) — ecossistemas, frequência e grupos.
- [Renovate: opções de configuração](https://docs.renovatebot.com/configuration-options/) — regras, agrupamento e limites.
- [Renovate: minimum release age](https://docs.renovatebot.com/key-concepts/minimum-release-age/) — intervalo de espera e limitações.
- [npm ci](https://docs.npmjs.com/cli/commands/npm-ci/) — instalação congelada.
- [Maven: POM Reference](https://maven.apache.org/pom.html) — gerenciamento e resolução.
- [Gradle: dependency locking](https://docs.gradle.org/current/userguide/dependency_locking.html) — versões resolvidas.
- [Gradle: catálogos e plataformas](https://docs.gradle.org/current/userguide/centralizing_catalog_platform.html) — diferença entre declaração e alinhamento.
- [Bundler: gestão de dependências](https://bundler.io/guides/bundler_workflow.html) — resolução, lockfile e instalação.
- [Composer: uso básico](https://getcomposer.org/doc/01-basic-usage.md) — instalação, atualização e lockfile.
- [Composer: bibliotecas](https://getcomposer.org/doc/02-libraries.md) — resolução pelo consumidor e validação de intervalos.
- [Dependabot: otimização de PRs](https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/optimizing-pr-creation-version-updates) — cooldown e comportamento de atualizações de segurança.

Voltar ao [catálogo de padrões](README.md).
