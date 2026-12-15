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
