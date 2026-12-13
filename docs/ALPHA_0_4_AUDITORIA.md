# Alpha 0.4 — auditoria territorial e de encontros

13/12/2026. Iniciada após confirmação de abertura normal da Alpha 0.3 no Android. Homologação completa permanece pendente. A Alpha 0.4 prioriza expansão territorial conforme decisão mais recente do mantenedor; o roadmap preliminar não determina a ordem atual.

## Triagem a partir de AUDITORIA_ENCONTROS.json

309 mapas REV10.4, 169 ENB, 147 compartilhados, 22 exclusivos por caminho; 102 IDs de bestiário exclusivos, não necessariamente inéditos. 87 mapas compartilhados com diferença no resumo, 10 com aumento de objetos spawn.

- Prioridade de investigação: D8 (46→48, wyvern), H9_lair (75→79, orc_ben, orc_elite1, orc_sham1), H3/H3_cave (17→22 e 40→47, sem novos IDs locais indicados).
- G9 (96→109): concentração de NPCs e variantes; auditar missões, comércio, facções e conexões antes de qualquer modificação. Avaliar grupo G9_1, G9_1cave, G9_H, G9_karcer, G9_karcer1, G9_tract, G9_tract1.
- Outros mapas candidatos por nome: E12_temple, G10_dang, I10_grot, K13_labirint_-_Labirint_07. Verificar existência de equivalente, acesso, saída, registro no mundo, assets, loot e scripts.
- C1_test: quarentena por possível mapa de testes; não integrar sem evidência de conteúdo jogável.
- I10_tutorial: protegido. Nenhuma importação automática.

As identificações acima são hipóteses de triagem por nomes e contagens, não decisões de conteúdo. Não atribuir nível, hostilidade, finalidade ou novidade sem analisar as definições.

## Critérios de aprovação

Comparar APK REV10.4, Alpha 0.3 assinada e ENB local. Identificar conexões e dependências de mapa, propriedades, coordenadas, facções, tabelas, NPCs, missões e equivalências de bestiário; preservar IDs, mapas e registros protegidos. Classificar manter, substituir, adaptar, realocar, criar encontro ou descartar, com evidência. Selecionar um primeiro lote reduzido, testar saves novos e antigos, entrada/saída, desempenho, loot, XP e regressões. Nenhuma fusão indiscriminada.

## Estado

Relatórios anteriores recuperados e triagem realizada. APKs completos não acessíveis nesta sessão para análise direta; auditoria detalhada local necessária. Nenhum mapa, criatura ou APK da 0.4 modificado/compilado. Manter 0.3 funcional para recuperação e assinatura local. Corrigir mensagens de validação de caminhos no próximo atualizador cumulativo.


## Resultado da auditoria detalhada do mantenedor

Arquivo AUDITORIA_ALPHA_0_4_DETALHADA.json (schema 0.4-audit-1). APK atual SHA-256 a961274de4e9e1a9353406a5a6c350032b35f6ffda78f8e53dfaedc7e9c48136. 309 mapas atuais e 1271 IDs, sem alterações no inventário em relação à base; 22 mapas ENB exclusivos por caminho, 102 IDs exclusivos, 94 diferenças de objetos spawn (inclui diferenças de propriedades e geometria). 8 mapas têm dependências diretas ausentes, todos os 22 têm ao menos uma referência direta com CRC divergente de recurso presente. 69 IDs têm referências lexicais em objetos, 33 somente em textos; tract é correspondência exata sem ID com innkeeper.

- D8: 46→48. Dois pontos wyvern no ENB: um comum (781,2231) e outro condicionado a evento. Preservar evento e missão odd_couple. Piloto proposto: substituir apenas um slot comum da base por definição wyvern já existente, sem aumentar densidade. Seleção local conservadora por facção, níveis, ausência de ações especiais, proximidade à referência e distância de outros spawns e objetos protegidos; abortar se não houver candidato. Script de entrega local preparado, testado sinteticamente; APK real ainda não produzido.
- H9_lair: quatro objetos adicionais ligados a Orc Ben, xamã e elite (facções neutral/arena1), diálogo H9_orkben e variáveis ben1/orkben1. Integrar como narrativa, não como inimigos genéricos.
- H3/H3_cave: aumento de minotauros já presentes; não importar quantidade automaticamente.
- G10_dang: Covil dos Cultistas, 66 spawns, 107 efeitos, 10 triggers, 12 objetos de conversa, 5 entradas, 8 armadilhas; dependências de variáveis e transições por diálogos. Prioridade de integração territorial depois de verificar scripts, recursos e equilíbrio.
- H8_mason: 16 spawns, recursos Graveyard.tsx e Graveyard_2.tsx ausentes; revisar entradas repetidas e narrativa.
- G9_1/G9_1cave e G9_karcer/G9_karcer1: conjuntos de mapas com missões e múltiplos inimigos; preservar base existente, reorganizar sem duplicar. NG e H10: tabernas e interiores como conjunto. H6_podval: arena com 38 spawns, não importar sem redesenho. I10_grot remete ao tutorial protegido. E12_temple sem objetos; K13_labirint_-_Labirint_07 só transições/entrada. C1_test em quarentena.

Limitações: relatório não contém a totalidade dos mapas atuais, registros completos de areas.txt, dependências recursivas, diálogos integrais nem colisão de tiles. Não comprova jogabilidade ou equivalência semântica. Não publicar APKs, dados extraídos, chaves ou relatórios brutos. Nenhum mapa novo importado; candidato piloto ainda condicionado à validação local.

## Piloto D8 — resultado local e revisão B

13/12/2026. RELATORIO_ALPHA_0_4_PILOTO.json confirma bloqueio antes da compilação: nenhum candidato válido ou rejeitado, pois o filtro inicial exigia spawn direto num raio de 384 unidades. Wyvern já definida na base (níveis 10–12, faction enemy) e referenciada diretamente em nove mapas, inclusive arquivos de teste. Nenhum APK gerado. Alpha 0.3 preservada.

Decisão de revisão proposta: abandonar substituição arbitrária e tentar somente a inserção do ponto ordinário ENB (781,2231), com wander 2, mantendo todos os 46 spawns existentes e passando a 47 se aprovado. Não importar o segundo ponto associado a evento. Validar distância a outros objetos/spawns e pontos protegidos, correspondência de GIDs lógicos em janela 7x7 nas camadas do terreno, geometria, grupo, ID novo e preservação de todos os objetos existentes. Comparação estática não comprova colisão, navegabilidade ou comportamento em jogo. Script B entregue separadamente, passou testes sintéticos de inserção e bloqueio por terreno divergente e entrada próxima. Compilação real, assinatura e teste Android pendentes; se bloqueado, encerrar piloto D8 sem novas flexibilizações e priorizar expansão territorial. Não houve alterações em APK nesta sessão.

## Encerramento do piloto D8 — revisão B

RELATORIO_ALPHA_0_4_PILOTO_B.json: bloqueado antes da compilação por divergência no terreno. 53 diferenças: 49 na camada ground com mesmos índices locais e flags, mas fontes original_natural_grounds.tsx versus natural_grounds.tsx; quatro tiles town_objects.tsx extras em ground2 no ENB. Sem divergências reportadas nas outras cinco camadas. Objeto protegido mais próximo a 223,89 unidades e spawn mais próximo a 495,33; passaram os filtros de distância. Não comprova equivalência dos tilesets nem navegabilidade. Nenhum APK produzido. Encerrar piloto D8 sem revisão C; preservar Alpha 0.3.

Próxima frente: preparar simultaneamente G10_dang (Covil dos Cultistas) e H8_mason (Santuário de Mason), com implementação independente por mapa. Coletor local privado de leitura entregue para selecionar XML/TMX/TSX, tabelas, diálogos/quest relevantes, registros de áreas e inventário de dependências, sem copiar imagens, áudio, DEX, saves ou chaves. Teste sintético de seleção recursiva e bloqueio de sobrescrita aprovado; execução real pendente. Não publicar o pacote técnico bruto. Ainda não há alteração de mapa nem APK 0.4.

## Expansão Mason — candidato de exploração independente

Pacote técnico privado recebido (291 arquivos textuais; ZIP CRC válido). H8_mason 76×48, camada nonwalk 96×96 com 302 tiles não vazios fora dos limites; G10_dang 72×72 com dimensões coerentes. Mason tem 16 spawns de origem, duas entradas com ID 2, dependências gráficas ausentes, missão externa NG_mason diferente da base, itens 10075/10076 inexistentes na base e flames1 com dano configurado 2000. Covil tem diálogo F10_grote com aviso de desenvolvimento e retorno F10,5 ausente no mapa atual; não integrar automaticamente.

Preparado atualizador local Atualizar_UNCHATED_ALPHA_0_4_MASON.py SHA256 4bb09a86ca631211f6636fe117fe6c0a25d1674d700a7700ba9ef78f67f63714. Candidato independente: aproveita geometria de Mason, normaliza nonwalk para 76×48 preservando recorte interno, adiciona camada scenery vazia, usa compressão zlib, elimina entrada 2 duplicada; 11 spawns com IDs de criaturas existentes (3 zumbis, 5 esqueletos, 2 arqueiros, 1 skeleton_hero), realoca um spawn isolado e três sarcófagos, 3 novas tabelas loot com itens existentes, 3 entradas internas e transições originais, saída H8,15; novo diálogo de entrada inglês/espanhol/PT em H8 e ponto de retorno, sem modificar objetos antigos ou missões. Não importa missão original, efeitos, mecanismos narrativos ou criaturas específicas de Mason neste piloto. Permite retorno mágico. Recursos gráficos diferentes isolados por nomes próprios, sem sobrescrever recursos existentes. APK atual e ENB exigem hashes auditados. Compilação local verifica inventário e conteúdo, assinatura com helper anterior.

Validação sobre textos reais do pacote: preservação estrutural H8, áreas e loot, 357 células alcançáveis no grafo estático, todas as entradas, spawns e recompensas alcançáveis, saída acessível no grafo. Resolução de recursos testada com representação simulada dos binários baseada no inventário CRC, não com imagens reais; número de adições depende da comparação local. Não equivale a validação física. APK real não produzido nesta sessão; homologar inicialização, acesso, retorno, colisão, inimigos, recompensas, save novo/antigo. Covil permanece em preparação. Não publicar pacote bruto ou APK.

## Homologação inicial Mason — 13/12/2026

Mantenedor confirmou compilação, instalação, abertura normal e preservação do save anterior. Acesso à Cripta, renderização, colisões, combate, recompensas, retorno e save dentro da nova área ainda não testados. Relatório local da compilação ainda não recebido para conferência independente. Manter Alpha 0.3 como recuperação e Mason como candidato com inicialização validada. Preparação do Covil dos Cultistas pode prosseguir independentemente; evitar acumular alterações em candidato territorial ainda não homologado em jogo.

## Identidade permanente e preparação Covil — 13/12/2026

Mantenedor determinou preservar logo e ícone aprovados como identidade permanente, substituir somente ocorrências de marca Reforged correspondentes, manter fundo, botões e demais elementos; avaliar animações de abertura separadamente. Print do menu ainda mostra banner Reforged, apesar das alterações logo.png/logo2.png/logo3.png registradas anteriormente; origem efetiva não identificada. Não gerar nova arte. Coletor visual local seleciona recursos candidatos, dimensões, SHA-256, referências literais DEX e correspondência com artes locais; nenhum DEX, save ou segredo exportado. Teste sintético aprovado.

Covil G10_dang: geometria 72×72 e sete camadas coerentes. Grafo conservador de chão livre identifica 24 componentes, cinco com entradas originais distintas (39, 165, 62, 788 e 112 células, total 1166). Entrada inicial tem somente 39 células nessa aproximação; não equivale a colisão real. Porta externa ENB em F10 (403,3017) sobre nonwalk, retorno (477,2997) livre. Preparação independente propõe entrada (432,2960), cinco setores unidos por diálogos de viagem bidirecionais e saída disponível em cada setor, 14 spawns de IDs enemy existentes sem ações de morte especiais, três recompensas novas com IDs existentes; setor inicial seguro. Não importa missão original ou armadilhas/mecanismos dependentes do ENB neste candidato de exploração. Camadas preservadas; testes com textos reais e dependências simuladas pelo inventário CRC passaram. Script local de preparação somente leitura, não gera APK; dependências binárias reais e teste Android pendentes. Mason continua instalado sem novas alterações, homologação interna pendente. Decisão de portais é proposta experimental, não aprovação definitiva da narrativa.

## Covil — preparação real e diagnóstico visual

RELATORIO_COVIL.json confirma preparação estática local com os APKs auditados: 3 arquivos modificados e 18 adicionados, cinco setores e 14 spawns, três recompensas. Nenhum APK gerado nessa preparação. Atualizador independente Atualizar_UNCHATED_ALPHA_0_4_COVIL.py entregue, SHA-256 db7390c18bc09704e91c0f01dcf70055503adbd13588e0069d77096318dd319a. Exige os 21 hashes do relatório antes do build. Reexecução sobre pacote textual reproduziu 19/19 hashes de arquivos não PNG, usando representação simulada dos recursos binários por inventário. Verificação de delta aceita alterações previstas e rejeita bytes divergentes em teste sintético. Compilação e assinatura reais pendentes. Base continua Alpha 0.3, não acumular com Mason antes da homologação territorial.

IDENTIDADE_VISUAL_DIAGNOSTICO.zip: CRC válido; inspeção dos 19 recursos confirma logo.png, logo2.png, logo3.png e res/drawable-xhdpi/icon.png idênticos às artes aprovadas. Banner Reforged mostrado no print não localizado nesses candidatos. Ícones UI 16/32/128 são diferentes do ícone Android. Diagnóstico ampliado incluído no atualizador, com demais imagens UI, texturas candidatas, inventário e tentativa de verificar APK instalado via pm path (pode ser bloqueado pelo Android). Nenhum recurso visual substituído ou redesenhado. Preservar menu, fundos, créditos e splashes; corrigir somente recurso confirmado após análise. Nenhum APK modificado nesta sessão.

## Covil compilado e correção visual localizada

RELATORIO_ALPHA_0_4_COVIL.json: candidato independente assinado, SHA-256 a9b0203a6551ce6db6e1e0bfea596df590575cd114899f71d776e043e41799a5; 21 arquivos previstos verificados, demais entradas iguais à Alpha 0.3 conforme relatório. Android pendente. Diagnóstico ampliado (77 imagens, ZIP íntegro) confirma banner Reforged incorporado em assets/data/ui/worldmap.png (2280×1875). Não comprova que o menu usa essa ocorrência; pm path falhou no aparelho. Correção localizada preparada usando arte logo.png já aprovada, retângulo x=[76,731), y=[1525,1735), nenhum pixel externo alterado, verificação independente no PNG real aprovada. Script local Corrigir_IDENTIDADE_UNCHATED_0_4.py usa biblioteca padrão, valida hashes auditados e altera somente worldmap.png além da assinatura; aceita Mason ou Covil independentes. APK corrigido ainda não compilado/testado no aparelho. Preservar artes, ícone, animações, créditos e demais recursos. Não consolidar mapas antes da homologação interna.

## Homologação visual e próximas etapas

Mason Visual instalado via ADB com Success; SHA-256 local e instalado idênticos: c612049da36e490ef2c826501b76c6bb0cab09c09085539926b8e3ab211cff4a. Screenshot do usuário confirma logo Unchated Lands no menu inicial. Bordas pretas laterais do banner registradas como pendência cosmética para próxima revisão visual agrupada, sem recompilação isolada. Preservar arte aprovada, ícone e demais elementos; conferir outras ocorrências da marca anterior e encaixe do banner. Validação do mapa mundial em jogo e exploração interna de Mason/Covil ainda pendentes. Prioridade: homologar Mason, testar Covil preservando saves e consolidar expansões após testes. ADB: IP previamente utilizado 192.168.0.83, porta variável (42535 na sessão atual); confirmar porta antes de reconectar, mDNS indisponível no servidor atual. Não desinstalar nem limpar dados.

## Frentes paralelas — gráficos, dificuldade, spawns e itens

Solicitação do mantenedor: investigar estas frentes em paralelo à expansão e agrupar mudanças aprovadas, incluindo bordas do banner. Referências conferidas em PLANEJAMENTO.md, DIRETRIZES_INTEGRACAO.md, AUDITORIA_ENB.md e ALPHA_0_2.md. Priorizar comparação local Unchated/REV10.4/ENB de sprites, atlas, ícones, equipamento equipado, projéteis, partículas, vegetação, terreno, animação e áudio; avaliar dimensões, quadros, transparência, referências, memória e compatibilidade. Choco Chips, Graphics Overhaul, Insane and Nightmare e Multiple Companions permanecem referências externas, sem compatibilidade ou disponibilidade verificada nesta revisão. Auditar dificuldade por região/classe, níveis, atributos, resistências, habilidades, XP, ouro, facções, densidade e condições de spawn; preservar encontros protegidos, Fúria do Mundo e progressão inicial. Cruzar IDs de itens com loot, lojas, recipientes, missões e recompensas; detectar itens sem referência ou raros, duplicação, chances excessivas e desequilíbrio preço/atributos. Não confundir ausência de referência textual com impossibilidade de obtenção. Preservar 15 melhorias de recipientes da 0.2 e investigar 24 casos protegidos sem alteração automática. Economia avançada (estoque limitado, preços variáveis, frequência ponderada, especialização e renovação) permanece em investigação separada por risco DEX/save. Agrupar mudanças aprovadas na próxima candidata, mantendo deltas independentes para diagnóstico; nenhuma alteração de APK nesta revisão documental. Homologação interna Mason/Covil continua pendente.
