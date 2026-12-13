# Unchated Lands 0.1 Alpha — candidato de dados

Data: 13/12/2026. Implementação inicial efetivamente gerada a partir da REV10.4 instalada pelo mantenedor. Sem teste físico, sem assinatura nesta sessão e sem Release pública.

## Identidade da base e do candidato

| Artefato | SHA-256 |
|---|---|
| APK-base recebido | 9f18edc9161610a74f329b61ca3f49d1612b8572ddd6a325fd9d428ab1f348e5 |
| DEX, idêntico em ambos | b8a60d24acf080055208b1f285953d9dd47da9b71b67b6729cf63bb9f9267d28 |
| APK candidato não assinado | bb11d737e3fafbf58b20117a820c66ce908b9d3ec20d101aef855bc5bdbb7771 |
| Atualizador testado | cd9a327d2a19da1b5c4de58a23dbc6ef2cbd1be7d6c2a720a39f187335b0756e |

Base 337688603 bytes, 9001 entradas, CRC válido. Candidato 336664384 bytes, 8998 entradas (três assinaturas antigas removidas). Exatamente 19 arquivos de dados alterados, manifesto e DEX byte a byte preservados. 51 verificações adicionais aprovadas, incluindo ordem e estrutura de IDs, referências de sprites e retratos, campos de missões, novas linhas de loot, integridade do APK. Certificado SHA-256 extraído da base corresponde ao certificado local conhecido. Verificação da assinatura do candidato depende de apksigner no dispositivo.

## Implementado

- 12 NPCs: Salteadora, Mercenária, Informante, Guia, Guardiã, Brutamontes, Lutador, Líder de Bando. IDs e mecânicas preservados, troca de sprites, sons e retratos aplicável.
- 6 itens (10106 a 10111): Faca de Osso, Adaga de Treino, Invocar Salteadora, Calças de Treino, Calças Acolchoadas, Ração do Guerreiro. Efeitos, preço e IDs preservados; ícone de armas reutiliza recurso existente.
- Nova Garand e estradas à noite: substituição de seis linhas de encontro por viajantes civis, neutralização das três conversas de oferta (EN/ES/PT). Os scripts de recuperação antigos permanecem intactos para saves em andamento. A oferta anterior podia causar perda de dinheiro até 100 mil, itens, inventário e emboscada.
- P7: duas conversas de informantes reescritas sem mudar ações, condições, índices ou destinos. Guia renomeada.
- 60 recipientes com referência direta a seis tabelas de loot: bandit_chest_4 (35), bandit_chest_3 (5), bandit_chest_tu (7), bandit_chest_or (3), bandit_sport_chest (2), vorator_nest (8). Campo chance 100 para ouro ou ovo existente; três novas linhas de ouro. Não houve mudança de tabelas de chefes nem de XP. Validar semântica de chance no jogo.
- Inventário preliminar de mapas: 1345 objetos container, 982 com loot_table, 363 sem. Ausência de loot_table não equivale a vazio. Excluir recipientes de missão/roteiro; auditoria restante pendente.

## ENB: comparação parcial com REV10.4

O arquivo montado nesta sessão tem 363249664 bytes (SHA-256 cda6fd52b775eca95bf89afd04e5a6032245795cd1be7ffc351b6c39d06e78d4), sem diretório central ZIP válido. Recuperadas 3945 entradas com CRC e tamanho verificados individualmente; interrupção em assets/data/tmx/tents_2.png. Comparação por SHA-256 dos conteúdos recuperados, inclusive caminhos diferentes:

| Categoria | Recuperados | Idênticos no caminho | Idênticos em outro caminho | Hash ausente na base |
|---|---:|---:|---:|---:|
| Sprites | 772 | 53 | 19 | 700 |
| Diálogos | 1294 | 654 | 1 | 639 |
| Mapas/TMX | 539 | 148 | 2 | 389 |
| Sons | 401 | 40 | 5 | 356 |
| Gráficos | 330 | 100 | 7 | 223 |
| Missões | 244 | 203 | 0 | 41 |
| Músicas | 51 | 11 | 0 | 40 |
| Regras | 26 | 3 | 0 | 23 |

Nenhum recurso ENB importado. Arquivo integral necessário para prosseguir com integração; autorização de uso e dependências ainda precisam de verificação.

## Próximas decisões

- Preservar package ID net.ralexander.reforged para esta prova de compatibilidade, não para distribuição final. Instalação com a chave compatível substitui o Reforged existente. Fazer backup e não desinstalar.
- Identidade visual pendente: ui/logo.png (1673x530), ui/logo2.png (550x162), ui/logo3.png (1295x408) contêm marca Reforged; ui/splash1/2/3 são ilustrações que devem ser preservadas inicialmente. Ícone res/drawable-xhdpi/icon.png (96x96). Auditar uso e criar arte original posteriormente.
- Revisar retratos sobrescritos nos mapas e demais diálogos temáticos; não declarar remoção total.
- Completar loot, progressão, economia, mundo e auditoria ENB em ciclos independentes.
- Não publicar APK ou recursos de terceiros sem autorização; manter somente código próprio e documentação.

## Teste físico

1. Fazer backup EK.bak e manter APK-base.
2. Validar assinatura compatível localmente pelo atualizador; não instalar se falhar.
3. Abrir, criar personagem e carregar save; revisar controle, inventário, comércio e viagens.
4. Verificar viajantes noturnos, informantes P7, NPCs remodelados, seis itens e seis tabelas de saque.
5. Exportar novo backup e testar recuperação. Registrar resultados antes de afirmar compatibilidade.

Código: [Atualizador Alpha 0.1](../scripts/Atualizar_UNCHATED_ALPHA_0_1.py).
