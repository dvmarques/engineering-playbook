# Automações e workflows

Exemplos de pipelines e rotinas de validação, independentes de infraestrutura específica sempre que possível.

São previstos exemplos para GitHub Actions, Jenkins e Cloud Build, entre outras opções quando aplicáveis. Cada automação deve documentar entradas, saídas, permissões mínimas, dependências, tratamento de falhas e evidências de execução. Não execute operações em ambientes reais sem autorização.

O diretório `workflows/` da raiz contém exemplos e modelos para adoção em outros projetos; não é o diretório `.github/workflows/`, reservado à configuração executável do GitHub Actions deste repositório. Não presuma que exemplos sejam executados automaticamente.

O workflow de documentação deste repositório está em [`.github/workflows/documentation.yml`](../.github/workflows/documentation.yml); consulte o [guia](../tools/docs/README.md). Edições em `.github/workflows/` podem exigir permissão específica de workflows na integração usada; não presuma que permissão de escrita de conteúdo seja suficiente. Nenhum workflow reutilizável para projetos consumidores está disponível nesta entrega. Consulte os [modelos](../templates/README.md) e o [índice geral](../README.md).
