# Diretrizes de desenvolvimento

- Preservar grafia Unchated Lands e independência do Reforged.
- Nenhuma alteração no repositório Reforged nesta frente.
- Auditar APKs localmente; nunca versionar APK, DEX, recursos extraídos, saves, chaves ou senhas. Respeitar direitos e permissões.
- Não importar Sorrow como fonte nova. Não substituir DEX inteiro.
- Antes de alterar dados, mapear IDs e dependências, comparar hashes, registrar evidências e testar regressões.
- Separar ideias de decisões aprovadas; não anunciar funcionalidade sem implementação e validação.
- Android: validar abertura, novo personagem, importação de save e missões protegidas. Assinatura local; não solicitar segredo.
- Preferir patches reproduzíveis, mudanças pequenas e testes estáticos antes de homologação física.

- Aplicar obrigatoriamente [diretrizes permanentes de integração e autoria](docs/DIRETRIZES_INTEGRACAO.md) antes de importar conteúdo, especialmente mapas, criaturas, facções e encontros. Não empilhar inimigos ou fundir tabelas automaticamente.

- Decisão do mantenedor de 17/12/2026: preservar/congelar recursos aprovados, sem reabrir por retoques imperceptíveis; mudanças pontuais internamente, porém agrupar entregas independentes em lotes maiores para evitar instalações a cada ajuste. Só revisitar por defeito reproduzível, lacuna comprovada, regressão ou autorização expressa. Consultar docs/J11_STATUS_E_EXECUCAO.md antes de trabalhar. Não promover candidato sem confirmação de compilação e funcionamento; manter logs de progresso em atualizadores pesados.

- Neste projeto Unchated Lands, quando o mantenedor mencionar Linear, interpretar como GitHub. Anéis rejeitados na J11Z: usar modelos prontos externos, autorizados e avaliados em escala de jogo; não repetir montagem improvisada de aros e gemas.

- Decisão do mantenedor (17/12/2026, após J12A): HUD, interface e controles voltam a ser frentes autorizadas para melhorias inéditas, preservando integralmente as alterações já realizadas/aprovadas. Não reabrir desenhos, ações, áreas de toque ou lógica aprovada por preferência estética; investigar lacunas e defeitos reais, comparar antes/depois e testar regressão Android. DEX J11M continua preservado até proposta específica, com verificação de código e homologação física. Exceção explícita: restaurar o efeito de escudo de proteção anterior à J11X, rejeitado o hexágono atual. Manter ordem de execução e restrições das demais frentes; sem expansão ou balanceamento nesta revisão.
