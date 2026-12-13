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
