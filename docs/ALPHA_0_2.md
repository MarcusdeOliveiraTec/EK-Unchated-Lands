# Alpha 0.2 — recompensas isoladas, nome Android e ENB opcional

13/12/2026. Base REV10.4 assinada, SHA-256 9f18edc9161610a74f329b61ca3f49d1612b8572ddd6a325fd9d428ab1f348e5. Alpha 0.1b abriu normalmente no Android segundo o mantenedor. Alpha 0.2 compilada em duas variantes, não assinadas nesta sessão. Teste físico pendente.

## Alterações verificadas

- Rótulo Android Unchated Lands, recurso 0x7f0a001e, string global 256. Substituição dentro do espaço original, sem alteração de offsets ou tamanhos; 2927 demais strings globais intactas, estrutura de chunks conferida. Package net.ralexander.reforged, DEX e manifesto intactos. Mesma instalação e assinatura exigida. O nome exibido ainda deve ser confirmado no aparelho.
- Mantidas as 23 alterações cumulativas da 0.1b (incluindo os quatro PNGs próprios).
- 1345 recipientes examinados: 363 com itens/ouro fixo sem loot_table; 982 com tabela. Destes, 943 tinham recompensa incondicional configurada ou conteúdo fixo na 0.1b; agora 958. Não são garantias de entrega pelo motor.
- 15 recipientes comuns em 11 mapas receberam seis tabelas exclusivas, 37 novas linhas. Campo chance 100 para ouro, mantendo as linhas e chances anteriores das tabelas originais. As tabelas de inimigos não são alteradas nesta etapa.
- Um recipiente G10_tunnels referenciava tabela ausente dungeon_chest_1; nova tabela exclusiva com ouro e 15% de poção de cura leve. H11 permanece protegido até investigação.
- Restam 24 casos, incluindo 14 quest_location, 4 H11_halluc, 2 arena, 2 unique_tag, 1 altar e 1 H11; preservar até análise contextual.
- Não houve novos mapas, missões ou mudanças de dificuldade nesta versão.

## Mapas alterados

D8_tower2, G11_dungeon, H6_cave, H7_tomb, J12_castle, N7, O7, P8_mine, P9_tomb, P10_cave, G10_tunnels. Apenas atributo loot_table dos objetos selecionados. IDs, coordenadas, condições e outras propriedades preservados.

## ENB opcional

Arquivo verificado SHA-256 06475fc53ee31de030ea1bfbbabcd688dcf785b6bffe0973c50772ed7f5f9037. Seis sprites existentes: batrax, batrax_red, manticore, wyvern, wyvern_red, wyvern_white. PNGs 1260x1540 e limites de alfa idênticos quadro a quadro na grade 9x11 de 140px; outros sprites com divergências foram excluídos. Nove sons MP3: drako1/2, imp1/2/3, manti, rat1/2/3, decodificação integral sem erro, duração inferior a 3s. Preferência artística, volume e comportamento precisam de teste físico. Sem importação de tabelas, DEX ou mapas ENB.

A variante opcional requer fonte local íntegra e autorização de uso; não há redistribuição de recursos ENB ou APK no repositório. O comando exige --enb e --autoriza-recursos-enb. A variante básica dispensa ENB.

## Compilações locais e verificações

| Variante | Alterações cumulativas | Bytes | SHA-256 não assinado |
|---|---:|---:|---|
| Básica |35|336821171|258ef1b58537093bcc4dea4ff40ba4764cd7bdaba6174d163c9387fea8aa8867|
| ENB opcional |50|338974447|8b59f48ac1d26323371c31f2930a1e574980e07f27242914c577e262692f3efe|

CRC, entradas únicas, diferenças exatas e conteúdo dos arquivos aprovados em ambas; 18 verificações independentes de mídia e rótulo. As variantes diferem exclusivamente pelos 15 recursos ENB. Script SHA-256 a926ac45587dbdbebd16321e412818d21ec5b87305d0e25025cf94f37bb2bac5. Código: [atualizador](../scripts/Atualizar_UNCHATED_ALPHA_0_2.py), requer scripts 0.1 e 0.1b e pasta arte aprovada, distribuída separadamente ao mantenedor.

## Homologação

Backup EK.bak; assinatura local compatível via apksigner; abrir e carregar save, confirmar rótulo e ícone, testar mapas recém-gerados (recipientes já saqueados podem preservar estado), missões, comércio, animações e áudio. Não desinstalar nem limpar dados. Manter APK assinado 0.1b para recuperação. Nome de pacote independente, expansão de mundo, correções temáticas restantes e economia avançada continuam pendentes. Nenhuma alteração no Reforged.

## Homologação inicial Android — 13/12/2026

Mantenedor confirmou instalação e abertura normais da variante básica (35 arquivos alterados, ENB: 0). Log Termux confirma 1345 recipientes, 943 → 958 com recompensa configurada entre os 982 com tabela, 363 com conteúdo fixo e 39 → 24 sem recompensa incondicional. Atualizador concluiu; avisos Java sobre acesso nativo não impediram assinatura/instalação. Homologação funcional completa pendente; variante ENB ainda não testada fisicamente.

O mantenedor declarou possuir autorização de uso dos recursos ENB. Direção de distribuição: mod próprio com conteúdo editado, identidade Unchated Lands e créditos aos autores; não distribuir ENB original isoladamente. O alcance documental das permissões de redistribuição do jogo base e demais recursos não foi verificado independentemente.
