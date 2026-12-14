# Plano diretor de desenvolvimento — Alpha 0.4

Data: 14/12/2026. Direção proposta para validação pelo mantenedor, consolidando decisões anteriores. Este documento é a referência de ordem, dependências e critérios de entrega; o histórico técnico permanece em ALPHA_0_4_AUDITORIA.md. Não representa homologação de conteúdo ainda não testado.

## Objetivo e limites
Completar e enriquecer o mundo de Exiled Kingdoms, com identidade medieval própria, exploração, narrativa, progressão coerente, quatro classes equilibradas e interface legível. Offline primeiro. Não importar multiplayer, substituir DEX inteiro, apagar conteúdo original ou empilhar encontros de doadores. Preservar saves, IDs, missões, controles, desempenho, formatação PT-BR e regiões existentes. Reaproveitamento seletivo mediante autorização e créditos; publicar apenas código/documentação próprios.

## Estado verificável
- J4: candidato assinado, SHA256 bb1ce2cb5926f93f8dfd4849578060515675c0707092a9301791443837d9a01a; DEX preservado 1920899338ad860cd991db85e4a42386dd005f12bc0ded0c6025db04620b4452. Abertura J4 ainda não confirmada.
- J1 e J2: abertura confirmada, não homologação funcional. J3: assinatura confirmada.
- Ilha das Serpentes: Costa dos Recifes, Dunas Silenciosas, Cidade Velada implementadas.
- Reino dos Orcs: fronteira E5, fortaleza E5_cave, minas E5_mine implementadas.
- Deepfrost: refúgio e galerias implementados, não cidade reconstruída.
- Diário: seis registros de expansão implementados, funcionamento no motor pendente.
- Thuram, capital orc, cidade/arena, novos ícones e repaginação ampla pendentes.
- Doadores disponíveis: ENB, Sorrow, Reforged e relatório inicial do Sorrow Remix Ultimate; Florendo/The Weekend baixados, relatórios não recebidos nesta etapa. VDiego e APK Multiplayer não confirmados. ZIP de repositório não equivale a APK.
- Complemento.J5.2.20261214-120901-878415.zip recebido: 8268321 bytes, 41 entradas, 40 recursos, CRC íntegro, todos 40 hashes/tamanhos correspondentes, zero erros declarados. Parte 2/2. Contém 38 PNG de cenários (incluindo orc1–12, town_objects, montanhas e ruínas) e dois PNG de UI (touchpad_base e uiskin). Base J4 e fonte Remix SHA256 653a9d96813bd2086993bbb9d95d256903421bc3353e40b85c26171edb3796c5 correspondem. Parte 1 não localizada nos arquivos disponíveis. Não afirmar dependências completas ou importar texturas compartilhadas automaticamente.

## Etapas com critérios de saída
1. Consolidação: validar abertura, save existente, controles, diário, diálogos, mapa mundial, comércio, viagem/retorno e recompensas únicas nas regiões implementadas. Completar inventário privado de doadores, dependências e permissões. Registrar resultados por função; pendências críticas bloqueiam integração dependente.
2. Conclusão territorial: Reino dos Orcs (capital e ligação com E5/minas/fortaleza; não duplicar fronteira), Ilha das Serpentes (templo e conclusão da narrativa), Deepfrost (reconstrução com estruturas e moradores sem apagar ruínas), Thuram (auditar mapa e acesso, construir ligação coerente com mundo existente). Cada região exige entradas/saídas, caminhos alcançáveis, facções, NPCs, missões, recompensas, identidade, PT e teste real. Coordenadas mundiais sem sobreposição; não criar viagem rápida incompatível.
3. Repaginação visual: catalogar tilesets/sprites/animações e atlas; Remix como fonte de capital/arena/interface interna, VDiego como referência de cenários vivos quando disponível, Multiplayer como referência do menu offline quando disponível. Testar primeiro em área delimitada. Criar ícones originais a partir de funções existentes; preservar dimensões, alpha, IDs, estados, áreas de toque, descritores, variantes linear. Não confundir retrato com sprite físico. Não trocar tileset compartilhado sem verificar todos consumidores. Sem geração/importação em massa antes do piloto.
4. Interface/experiência: movimento, ataque, campeões/companheiros conforme função real, habilidades, buffs/debuffs, itens, inventário, menus, mapa e textos. Validar contraste, escala, leitura, toque e animação no Android. Integrar arte e código em deltas verificáveis, não copiar DEX completo.
5. Novos sistemas: cidade com arena própria PvE offline. Cidade com moradores, comércio e missões; desafios por progressão, regras de entrada/saída, recompensas controladas, proteção contra repetição indevida. Projeto de mecânica antes da integração; teste de arena piloto, depois ampliação. Preservar a ambientação própria, evitar personagens de outras franquias.
6. Equilíbrio: análise por classe, slot, nível, região, origem de loot, preço, disponibilidade, dano, defesa, mana, resistências e dificuldade. Corrigir desequilíbrios durante cada entrega e realizar passagem global antes de congelar conteúdo. Não inflacionar XP/níveis nem substituir todo loot indiscriminadamente.
7. Homologação: regressão de save, instalação/atualização, controles, missões, mapa, comércio, combate, arte, estabilidade e desempenho; critérios de lançamento, créditos e documentação. Não avançar versão de produto apenas por compilação.

## Próximos ciclos propostos, não compromissos de escopo
- J5: consolidar J4, concluir coleta da capital/atlas (parte 1), selecionar capital orc, conectar regiões existentes; piloto pequeno de identidade visual e equipamentos locais apenas se dependências e permissões confirmadas. Se capital bloqueada, avançar tarefa independente documentada sem inventar dados.
- J6: concluir cadeia de Ilha das Serpentes (templo e narrativa) e aplicar aprendizados do piloto visual.
- J7: reconstrução de Deepfrost e ligação inicial de Thuram, após auditoria de regiões originais. Pode dividir por risco técnico, mantendo um objetivo central.
- Ciclos seguintes: completar Thuram, interface/menu, cidade/arena, balanceamento global e regressão. Ordem condicionada a dependências, não a novas descobertas. A numeração posterior é provisória.

## Operação de cada revisão
Um objetivo principal verificável; uma frente complementar visual e uma de equilíbrio quando compatíveis. Novas descobertas entram no backlog, sem interromper a revisão em curso salvo falha crítica. Estados: ideia -> análise -> aprovado -> implementação -> candidato assinado -> abertura confirmada -> homologado funcionalmente. Nunca tratar assinatura ou abertura como homologação. Critério de saída: base SHA/certificado, delta de recursos, referências/IDs, build, teste Android com evidência, registro do que falta e rollback. Manter três versões de recuperação após validação; não excluir fontes. Usar coleta focal, evitar transferências redundantes. Repositório atualizado em cada avanço; relatório de revisão registra o que entrou, o que não entrou e por quê. Não gerar APK apenas para registrar plano ou reordenar backlog.

## Política de priorização
P0: falhas de abertura, save, controle, acesso/retorno, missões bloqueadas, corrupção. P1: conclusão das regiões e narrativa existentes. P2: diversidade visual e usabilidade com pilotos. P3: novos sistemas dependentes de base funcional. P4: conteúdo adicional e ideias ainda não analisadas. Equilíbrio e tradução são transversais. Revisão sem homologação integral pode avançar em tarefa independente, mas dependências críticas permanecem explicitamente bloqueadas. Este roteiro é mantido como referência única de trabalho e pode ser alterado por decisão explícita do mantenedor.
