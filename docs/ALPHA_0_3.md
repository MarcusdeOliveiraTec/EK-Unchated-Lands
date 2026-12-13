# Alpha 0.3 — ENB integrado e adaptação cultural

13/12/2026. Alpha 0.2 básica abriu normalmente no Android; Alpha 0.3 compilada e verificada estaticamente, assinatura local e teste físico pendentes. Build cumulativo a partir da REV10.4 assinada original, requer ENB local com hash verificado pela rotina 0.2. 50 arquivos alterados em relação à base, incluindo 15 recursos ENB (6 sprites, 9 sons). Nenhum APK ou recurso externo distribuído no repositório.

## Adaptações confirmadas

Duas variantes metalist_female e metalist_female_2 agora Fanática da Cripta, com sprite female_tunic_white e camada female_mainhand_rod preservada, som hey2 em vez de metal. Quatro spawns existentes: C13_tomb, H5_tomb, R11_tomb, S11_tomb. Não alterar mapas, posições, facções, atributos, IA ou habilidades. Não identificar esse encontro como Emo sem evidência; busca literal em textos dos APKs disponíveis não encontrou o encontro mencionado.

Itens 10112 Bastões de Guerra, 10113 Jaqueta do Andarilho, 10114 Aguardente de Cana, 10115 Destilado Alquímico. Descrição deste último corrigida para perda de 105 PV em vez de 30, preservando efeito LoseHP#105;GainMight#100,3. Nomes das duas armas internas e 25 referências de loot ajustados; probabilidades, IDs, valores e efeitos intactos. Não foram criados novos sprites de itens nem alterados diálogos neste ciclo.

## Validação

Diferença exata de seis tabelas em relação à variante 0.2 ENB: bestiary (2 linhas; somente sprite e som), bestiary_names (2), items (4; somente nome), items_text (4), weapons (2; somente nome), loot (25; somente coluna descritiva). Comparação independente confirmou contagem e ordem de linhas e preservação dos campos protegidos. CRC, conteúdo, lista de entradas, manifesto, DEX e splashes validados. Candidato não assinado: 338974305 bytes; SHA-256 7575bd5cf6ac254945b5d5787ac0d1637fd079e70cf1dac57defc794f4eba38e. Script SHA-256 6bd7be684b497bb7974a3d93be9a8a7d9e58b948d57a21095487eeed8ec2c26c.

## Auditoria inicial de encontros ENB

309 mapas TMX na REV10.4 e 169 no ENB; 147 caminhos comuns, 22 exclusivos por caminho no ENB. 87 mapas comuns diferem no resumo de spawns; 10 têm mais objetos spawn no ENB. Exemplos (base → ENB): I10_tutorial 13→32, G9 96→109, H3_cave 40→47, H3 17→22, H9_lair 75→79, D8 46→48. Contagem de objetos, não de inimigos ativos; inclui NPCs e outros objetos. Bestiário: 1271 IDs base, 559 ENB, 102 IDs ENB ausentes na base. Não são necessariamente criaturas inéditas. Avaliar dependências, posições, facções, densidade, missões e recompensas antes de importar. Tutorial protegido. Nenhum mapa ou encontro importado nesta etapa.

## Instalação

Pacote local de entrega inclui scripts cumulativos, arte aprovada, relatórios e instruções. Usar REV10.4 original e EK_ENB_eng.apk verificado, assinatura compatível local, backup do save e APK 0.2. Não desinstalar. Package ID continua net.ralexander.reforged. Homologar abertura, save, nomes, sprites, sons e encontros. Créditos aos autores originais; adaptação e curadoria pelo mantenedor.

## Homologação inicial Android — 13/12/2026

O mantenedor confirmou a compilação e assinatura locais, a instalação e abertura normal da Alpha 0.3. Adotar como referência de inicialização funcional; manter 0.2 como recuperação. Não equivale à homologação completa de saves, missões, loot, sprites, sons ou encontros. APK ENB recuperado da lixeira pelo mantenedor. A falha anterior ocorreu por argumento ENB vazio, antes da compilação.
