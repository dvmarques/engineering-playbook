# Referências

Catálogo de fontes públicas e decisões técnicas genéricas. Referências não substituem requisitos do playbook e devem ser revisadas quando houver mudança de versão ou contexto.

## Fontes iniciais

- [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow) — fluxo de contribuição baseado em branches e PRs.
- [GitFlow — Vincent Driessen](https://nvie.com/posts/a-successful-git-branching-model/) — modelo com linhas estável e de desenvolvimento.
- [GitHub: proteção de branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) — controles de integração.
- [Mermaid](https://mermaid.js.org/) — documentação de diagramas em texto.
- [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli) — geração de imagens a partir de fontes Mermaid.
- [W3C: imagens informativas](https://www.w3.org/WAI/tutorials/images/informative/) — orientação de acessibilidade.
- [Prettier: CLI](https://prettier.io/docs/cli) — formatação e verificação.
- [TypeScript: TSConfig](https://www.typescriptlang.org/tsconfig/) — configuração do compilador.
- [ESLint: referência da CLI](https://eslint.org/docs/latest/use/command-line-interface) — lint e interpretação de execução.
- [Knip: configuração de arquivos](https://knip.dev/guides/configuring-project-files) — entradas e escopo.
- [Maven Dependency Plugin](https://maven.apache.org/plugins/maven-dependency-plugin/analyze-mojo.html) — análise de uso de dependências.
- [Spotless](https://github.com/diffplug/spotless) — formatação.
- [Checkstyle](https://checkstyle.org/) — regras de estilo Java.
- [PMD](https://pmd.github.io/pmd/index.html) — análise de código-fonte.
- [SpotBugs](https://spotbugs.readthedocs.io/en/stable/) — análise de bytecode.
- [Dependency Analysis Gradle Plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) — análise de dependências JVM/Android.
- [Android Lint](https://developer.android.com/studio/write/lint) — qualidade de código e recursos.
- [detekt](https://detekt.dev/docs/intro/) — análise Kotlin.
- [Ruff](https://docs.astral.sh/ruff/) — lint e formatação Python.
- [Vulture](https://github.com/jendrikseipp/vulture) — candidatos a código morto Python.
- [deptry](https://deptry.com/usage/) — análise de dependências Python.
- [Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — organização dos níveis de testes.
- [Vitest](https://vitest.dev/guide/) — testes JavaScript/TypeScript.
- [Jest](https://jestjs.io/docs/getting-started) — testes JavaScript.
- [Testing Library](https://testing-library.com/docs/) — testes de componentes.
- [Playwright: boas práticas](https://playwright.dev/docs/best-practices) — testes de jornadas web.
- [JUnit](https://docs.junit.org/current/user-guide/) — testes JVM.
- [Testcontainers](https://testcontainers.com/) — dependências isoladas.
- [JaCoCo](https://www.jacoco.org/jacoco/trunk/doc/counters.html) — métricas de cobertura.
- [Android: fundamentos de testes](https://developer.android.com/training/testing/fundamentals) — testes locais e instrumentados.
- [pytest](https://docs.pytest.org/en/stable/) — testes Python.
- [Python: unittest](https://docs.python.org/3/library/unittest.html) — testes na biblioteca padrão.
- [coverage.py](https://coverage.readthedocs.io/en/latest/) — cobertura Python.
- [Pact](https://docs.pact.io/) — testes de contrato.
- [Grafana k6](https://grafana.com/docs/k6/latest/) — testes de carga e thresholds.
- [Apache JMeter](https://jmeter.apache.org/) — testes de desempenho.
- [Locust](https://docs.locust.io/en/stable/) — simulação de carga.
- [StrykerJS](https://stryker-mutator.io/docs/stryker-js/introduction/) — mutation testing JavaScript/TypeScript.
- [PIT](https://pitest.org/) — mutation testing JVM.
- [mutmut](https://mutmut.readthedocs.io/en/latest/) — mutation testing Python.
- [Android: relatórios de cobertura](https://developer.android.com/studio/test/coverage-report) — cobertura Android.
- [Android: Espresso](https://developer.android.com/training/testing/espresso) — testes de UI Views.
- [Android: testes no Compose](https://developer.android.com/develop/ui/compose/testing) — testes de UI Compose.
- [Playwright para Python](https://playwright.dev/python/docs/intro) — E2E web.
- [NIST: Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf) — práticas de desenvolvimento seguro e resposta a vulnerabilidades.
- [FIRST: CVSS](https://www.first.org/cvss/) — severidade e vetores.
- [FIRST: EPSS](https://www.first.org/epss/) — probabilidade estimada de exploração.
- [CISA: Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — evidência de exploração conhecida.
- [NVD](https://nvd.nist.gov/) — dados de vulnerabilidades.
- [OSV](https://osv.dev/) — advisories por ecossistema.
- [Semgrep](https://semgrep.dev/docs/) — análise estática, regras e modos de execução.
- [GitHub: code scanning](https://docs.github.com/en/code-security/concepts/code-scanning/code-scanning) — CodeQL e integração de resultados.
- [OWASP Dependency-Check](https://dependency-check.github.io/DependencyCheck/) — análise de dependências e atualização de dados.
- [OWASP Dependency-Check: supressões](https://dependency-check.github.io/DependencyCheck/general/suppression.html) — identificação incorreta e supressões específicas.
- [OSV-Scanner](https://google.github.io/osv-scanner/) — análise de dependências e artefatos suportados.
- [Trivy](https://trivy.dev/docs/latest/) — análise de vulnerabilidades, segredos e configurações conforme alvo.
- [npm audit](https://docs.npmjs.com/cli/commands/npm-audit) — advisories de dependências npm.
- [pip-audit](https://pypi.org/project/pip-audit/) — análise de dependências Python.
- [Gitleaks](https://github.com/gitleaks/gitleaks) — detecção de segredos.
- [GitHub: remoção de dados sensíveis de um repositório](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — limites do histórico Git e resposta a exposição.
- [OWASP MASTG: análise estática automatizada](https://mas.owasp.org/MASTG-TECH-0025/) — escopo e limitações da análise móvel.
- [OWASP MASTG: MobSF (Android)](https://mas.owasp.org/MASTG/tools/android/MASTG-TOOL-0002/) — inspeção estática de artefatos Android.
- [ZAP: Automation Framework](https://www.zaproxy.org/docs/automate/automation-framework/) — definição de ambiente e automação de verificações dinâmicas.
- [Trivy: análise de configuração Terraform](https://trivy.dev/docs/latest/tutorials/misconfiguration/terraform/) — análise de IaC e planos suportados.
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
- [SPDX: exceções de licença](https://spdx.org/licenses/exceptions-index.html) — exceções padronizadas.
- [CycloneDX .NET](https://github.com/CycloneDX/cyclonedx-dotnet) — inventário de projetos .NET.
- [CycloneDX Go modules](https://github.com/CycloneDX/cyclonedx-gomod) — inventários de módulo, aplicação e binário Go.
- [CycloneDX Rust Cargo](https://github.com/CycloneDX/cyclonedx-rust-cargo) — inventário conforme alvos e configuração Cargo.
- [CycloneDX PHP Composer](https://github.com/CycloneDX/cyclonedx-php-composer) — inventário Composer.
- [Syft: catalogadores](https://oss.anchore.com/docs/guides/sbom/catalogers/) — cobertura por ecossistema e tipo de alvo.
- [Syft: formatos de saída](https://oss.anchore.com/docs/guides/sbom/formats/) — SPDX, CycloneDX e limites de representação.
- [Microsoft SBOM Tool](https://github.com/microsoft/sbom-tool) — geração SPDX de inventário de artefatos e componentes de build.
- [Semantic Versioning](https://semver.org/) — convenção de versionamento.

Ao acrescentar uma referência, registre finalidade, versão ou data quando relevante e eventuais limitações. Não inclua referências privadas nem dados capazes de identificar experiências profissionais de origem.

Consulte a [política de confidencialidade](../policies/confidentiality.md) e o [índice geral](../README.md).
