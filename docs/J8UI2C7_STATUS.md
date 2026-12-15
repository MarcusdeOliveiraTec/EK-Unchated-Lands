# Alpha 0.4 — J8UI2C7

15/12/2026. Base C6E2 aprovada pelo mantenedor (abertura do save e visual). C6E apresentou VerifyError de registrador Float/Integer na tela de reputação; C6E2 corrigiu. C6A/B: seis atributos e invocação; C6C: fundos, ataque e recuperação por classe; C6D: filtros do diário, contador de cura e HUD dracônico; C6E2: altura HP e títulos de reputação. Aprovação visual não significa homologação integral das quatro classes.

## C7 — candidato local
- HP largura +50%, altura +14,3%; mana largura e altura +40% em relação à C6E2. Proporção estimada a partir do print; conferir no Android. Arte, moldura, preenchimento, XP, companheiro e menus preservados.
- Um método DEX alterado, 25.992 preservados; estrutura, branches, SHA-1/Adler32 e aplicação em fixture reconstruída aprovados. Sem teste Android ainda. Atualizador local SHA-256 `177c3667b5908d364dbb849c6fe9e53f1ee0841e9d367d037c53d76c670cb20c`. Não publicar payload de terceiros.
- Preferência: abrir com am start/activity resolvida, sem habilitar rotação automática. Orientação horizontal do próprio jogo é distinta de rotação global do Samsung; não modificar configurações globais sem necessidade.

## Backlog e escopo vigente
- P0: regressão de abertura/save/controles. C6E2 referência de rollback; C7 depende de teste físico.
- P2: auditoria de ícones de itens, não HUD, não equipamentos, não habilidades. Preservar poções aprovadas (mana média e HP 90, confirmar pelo atlas atual). Regras C5: 1625 definições, 102 poções, 49 pergaminhos, 199 itens gerais; 185 IDs distintos na triagem, 10 bloqueados por compartilhamento com equipamento, 2 sem região histórica. 173 aguardam comparação do atlas atual. Nenhum item modificado. Coleta focal C6E2.Itens via atualizador C7 --collect. Não alterar IDs, efeitos, preço, drop, ícones de armas/armaduras/acessórios. Materiais e itens de missão são candidatos à análise, não troca em massa.
- P1: J9 expansão marítima, acessibilidade de toda Ilha das Serpentes e ilhotas, rotas ida/retorno, Liberty/Freeport, requisitos, auditoria antes de criar. Depois Thuram, ambientação viva e sistemas futuros (arena etc.), conforme plano diretor.
- Ferraria, Solliga, quarta habilidade geral e títulos/traduções: verificações independentes; não reabrir HUD aprovado sem autorização.

## Fluxo de gestão
Registrar cada frente em issue com objetivo, escopo, prioridade, base, dependências, estado, critério de saída, evidência e rollback. Estados: backlog, análise, aprovado, implementação, candidato, homologação, concluído, bloqueado/pausado. Reordenar quando o mantenedor decidir. Atualizar documentação e issues a cada revisão; não marcar concluído antes de evidência. Manter código/documentação próprios no GitHub, sem APK ou DEX proprietário.

## Auditoria real dos itens — coleta recebida

Integridade ZIP e hashes dos arquivos declarados confirmados. 185 identificadores: 157 em triagem, 13 modificados desde J8UI1 (preservar), 11 bloqueados por equipamento nos dois descritores, 2 divergências (bear_head2/bear_head3), 2 sem região (1pouch/mushroom). Normal 604 IDs, linear 603. totem6 sobrepõe sash_white na variante linear. Cura 60/90 HP e mana 35/70 MP confirmadas por regras e pixels. Catálogo local de seis folhas e CSV, sem publicar texturas proprietárias. Piloto proposto: cura 30 HP e mana 20 MP; nenhuma alteração de APK nesta auditoria. Issue #2 atualizada. Homologação C7 ainda não confirmada.

## C7A — piloto local preparado

Base exigida: C7, DEX SHA-256 dd59df60861a811ec8e2387cfb3168fe33b3d164c8ff1b15745a4a5c83be6f8c. Duas artes originais geradas para o mod (PNG RGBA 512×512 separados; redução para 64×64). potion_red, item 5000, GainHP#30: items2.png (1,529,64,64); potion_lblue, item 5020, GainMana#20: (67,661,64,64). Coordenadas iguais nos dois descritores. Validação de CRC/hash da coleta, ausência de sobreposição com quaisquer outras regiões (inclusive duplicatas existentes), igualdade RGBA fora das duas regiões, preservação de DEX/regras e empacotamento em fixture parcial aprovados. Nenhum APK integral instalado/testado. Atualizador local SHA-256 3b1955fc8cf8a0753a22cdda8a1590a6aa17921f53974a6883d4e71eba35a7d3. Preservar os 13 ícones já modernizados, equipamentos, HUD, habilidades e C7 para rollback. Não publicar atlas proprietário. Próximo lote: resistências e demais consumíveis, após verificar compartilhamentos e homologação visual do piloto. J9 permanece independente, sem execução nesta revisão.

## C7B — resistências e utilidade

Mantenedor confirmou C7A após abertura por Activity extraída do manifesto com aapt. Instalação anterior retornou Success, mas am start com intent implícito falhou; usar componente explícito PKG/ACT sem mudar rotação global. Não há confirmação individual de todos os efeitos de barras ou consumíveis.

C7B candidata local sobre C7A: 12 ícones (13 definições de item), frio/fogo/choque/toxinas comum e maior, morte maior, clareza, heroísmo, Galade. A variante perfeita de toxinas compartilha potion_resist_toxic2. Preservados os 13 ícones anteriores e os 2 da C7A, equipamentos, regras, DEX, descritores e HUD. Força/velocidade/invisibilidade e escudo com efeitos diversos em um mesmo ícone ficam pendentes de análise; não separar IDs automaticamente. Artes originais geradas, separadas em 12 PNG RGBA 512x512 e reduzidas a 64x64. Apenas items2.png modificado. Verificação dos dois descritores, ausência de sobreposição, igualdade RGBA fora das 12 regiões e teste de empacotamento na fixture parcial C7A aprovados. APK integral e teste físico pendentes. SHA-256 atualizador a98f3dfc053443405da678a3a19c2d7fca8daeb09783a713d96d8afe5ee432a0. C7A referência de rollback. Próxima frente gráfica: pergaminhos após teste, sem alterar equipamentos. J9 preservada no backlog.

### C7B — instalação confirmada (15/12/2026)

Geração e assinatura local confirmadas pelo log (v1/v2/v3 válidas, certificado anterior preservado, 9131 arquivos preservados). ADB inicialmente desconectado; mantenedor confirmou sucesso após instruções de instalação. Sem evidência específica de teste de cada poção ou do save nesta confirmação. C7C (pergaminhos) é o próximo lote planejado; manter equipamentos e HUD intactos. Separar geração e instalação nos comandos futuros e resolver Activity pelo manifesto.

## C7C — direção revisada pelo mantenedor (15/12/2026)

HUD, menus, habilidades, atributos e controles congelados; não gerar novas artes com IA nesta frente. Preservar C7B instalada. C7C inclui pergaminhos distintos por efeito/tipo e outros itens gerais, em paralelo à investigação de melhorias de mods existentes. Artes geradas nesta preparação descartadas, não integradas. Prioridade territorial seguinte J9, conforme plano diretor. Usar recursos autorizados com créditos e sem importação indiscriminada.

Triagem real sobre Artes.Fontes.UL.zip e coleta C6E2 (itens não modificados em C7A/B): cruzamento conservador por ID numérico, nome base inglês, tipo, OnUse e hash de pixels de região normal, filtrando ícones em TRIAGEM e excluindo tipos iniciados por POTION. ENB: 135 correspondências com pixels diferentes, 78 identificadores atuais; Florendo: 129/74; The Weekend: 129/74; Remix: zero sob esse filtro estrito, não prova ausência de recursos úteis. Contagens não somáveis, podem incluir diferenças invisíveis de alpha ou meras recolorações; não equivalem a melhorias aprovadas. Exemplo ENB: pele de lobo danificada 1002 aponta hole_pelt, perfeita 1003 aponta grey_pelt; na base ambas grey_pelt. Fonte ENB com autorização informada pelo mantenedor; demais permissões a conferir. Próximo passo comparar visualmente candidatos, verificar aliases e descritores normal/linear e separar apenas identificadores gráficos seguros. Nenhum APK alterado nesta etapa. Choco Chips (Steam guia 3503985476) é fonte candidata PC, ainda não obtida/auditada; Graphics Overhaul e VDiego referências condicionadas. Não importar Sorrow como fonte nova.
