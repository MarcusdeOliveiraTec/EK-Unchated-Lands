# Unchated Lands — Alpha 0.4
## Notas acumuladas da versão | revisão J12L
Atualizado em 18/12/2026. O funcionamento geral da J12L foi confirmado pelo mantenedor. A homologação de todos os recursos em jogo ainda está em andamento. O texto descreve implementações acumuladas registradas no desenvolvimento, não uma garantia de funcionamento de cada recurso em todos os aparelhos.

## Mundo e exploração
- Expansão do Reino dos Orcs, com capital Urk-Daonassar, conexões regionais e conteúdo de exploração.
- Desenvolvimento da Ilha das Serpentes, com Cidade Velada, Porto de Âmbar, Enseada do Norte, Costa dos Recifes, Dunas Silenciosas, Espigão das Serpentes e outras áreas conectadas.
- Ruínas, santuários, arquivos, cisternas, masmorras e passagens secretas; organização de rotas terrestres e marítimas, acessos e retornos.
- Reconstrução de Deepfrost, com moradores, comércio e serviços.
- Encontros regionais, criaturas e chefes selecionados; revisão da distribuição de ameaças e recompensas. A homologação integral de caminhos, transições e missões permanece pendente.

## Missões e narrativa
Novas cadeias e experiências de investigação, resgate, exploração, decisões e mecanismos. Entre os conteúdos registrados estão Memórias dos Velados, Sinais da Maré, Câmara do Juramento Partido, O Observatório das Marés, O Traidor entre os Velados, Labirinto dos Esquecidos, Herdeiros da Civilização Perdida, O Último Náufrago, Porto de Âmbar, Cisterna de Âmbar e Um Remédio para os Recifes. Foram trabalhadas traduções, pistas no diário, condições de acesso e recompensas. Não se promete que todas as cadeias estejam livres de bloqueios nesta alpha.

## Progressão, dificuldade e economia
- Revisão da experiência de combate em níveis avançados, especialmente a progressão entre 25 e 30, sem diminuir retroativamente os requisitos de nível.
- Ajustes seletivos do modo Difícil: escala de algumas criaturas, preços de equipamentos e consumíveis, ouro e recompensas; revisão de tarifas de viagens, hospedagem e cura.
- Revisões de habilidades, equipamentos e recompensas compartilhadas também existem. Nem toda alteração é exclusiva do modo Difícil.
- Poções adicionais de cura de 150, 250, 400 e 600 HP e mana de 60 e 100; disponibilidade depende de região, loot e dificuldade.
- Novos equipamentos regionais e alternativas para as quatro classes; revisão seletiva de recompensas e consumíveis.
- Correções de elegibilidade e consumo dos pergaminhos de efeitos aleatórios, preservando restrições de áreas especiais.
- Armadilhas regionais revisadas, incluindo variantes de fogo, gelo e dano tóxico. Nem todos os estados elementais planejados foram implementados.

## Combate e habilidades
- Revisão de recarga e custo de mana de habilidades selecionadas das quatro classes.
- Bola de Fogo com recarga de 5/3/2/0 segundos e mana de 4/10/20/36 conforme nível da habilidade.
- Revisão de invocações de elementais de choque.
- Efeitos de fogo, gelo, eletricidade, cura, veneno, auras, impacto, teletransporte e projéteis mágicos modernizados.
- Modelo anterior do escudo de proteção restaurado na J12B por preferência visual do mantenedor.
- Melhoria da movimentação entre jogador e companheiros, com passagem em portas confirmada nos casos testados; ajustes de percepção e linha de visão ainda sujeitos a regressão.

## Identidade visual e interface
- Revisões de HUD, barras, joystick, menus, ícones de atributos, habilidades, resistências e consumíveis.
- Ícones de poções avançadas e pergaminhos diferenciados por função; revisão de ingredientes, acessórios e itens especiais.
- 26 registros de anéis revisados com 11 artes prontas externas, substituindo a composição rejeitada na J11Z; 16 sinetes compartilham um modelo.
- J12G: curadoria de 19 registros de acessórios e documentos e correções de referências gráficas de cogumelo e cabeças de urso.
- J12I: diferenciação visual de cinco registros de lobos e três NPCs, utilizando seis sprites existentes, sem alteração de atributos ou comportamento.
- Revisões seletivas de sprites de humanoides, criaturas, armas, vestuário e armaduras, sem prometer novas sequências corporais de combate.
- Revisão de mensagens, localização PT-BR e avisos indevidos de contratos temporários.

## Ambientação viva
- Água animada em cidades, costas, planícies, áreas alagadas, pântanos, regiões nevadas e outros biomas, com atlas compartilhados e animações adaptadas aos tipos de água.
- Animações de portais azuis e vermelhos e de 23 plataformas de teletransporte (21 mapas na J11Y).
- Rajadas localizadas na vegetação: 11.521 células de árvores externas em 73 mapas usam fases espaciais; 96 células internas permanecem estáticas. O ciclo periódico de 14 segundos alterna movimento e repouso. Não é um sistema físico de clima dinâmico.
- Névoa animada em trecho dos esgotos e quatro variedades de cultivos com movimento.
- J12D: 34 círculos e selos mágicos e seis fontes de líquido vermelho animados em 20 mapas.
- J12E/J12F: piloto de vento visível com 105 pontos decorativos em três mapas, 83 pontos de brasas e 37 de neve em nove mapas. São animações periódicas, não um sistema climático dinâmico.
- J12H: animações de 2.123 tochas e 929 braseiros em 171 mapas, com propriedades de iluminação originais preservadas; não constitui iluminação dinâmica.
- As contagens referem-se aos registros técnicos das revisões; não constituem medição independente da renderização de todo o mundo.

## Ainda em desenvolvimento (não faz parte das promessas desta versão)
Cachoeiras e correntezas, cobertura aquática final, moinhos, vento visível com partículas por bioma, iluminação e clima ampliados, fauna ambiental, novas animações corporais, curadoria de itens e melhorias inéditas da interface. Expansões futuras de Thuram, ilhas e dragões, e novos sistemas, permanecem no planejamento. J12J–J12L: lobo de fogo com pelagem vermelha sem chamas sobrepostas, diferenciação visual de outras criaturas, atualização seletiva das ilustrações de ajuda e reconstrução localizada da água da Floresta Sagar Noroeste. A validação visual específica permanece em andamento.

## Instalação e relatos
Android. Antes de atualizar, exporte e guarde seus saves. A atualização sobre uma instalação existente depende da identidade do pacote e da assinatura; não desinstale uma versão que contenha seu progresso sem backup. Compatibilidade integral de saves e dispositivos ainda não garantida. Em caso de problema, informe revisão, versão do Android, região, missão e passos para reproduzir; não publique saves, chaves ou informações pessoais.

## Créditos
Unchated Lands é um mod comunitário independente, organizado e mantido por Marcus de Oliveira. Exiled Kingdoms e seus recursos originais pertencem aos respectivos titulares; Reforged PT-BR é a base de trabalho, com crédito a Rodrigo Alexander. A integração seletiva inclui recursos de ENB Mod+ e outros projetos, conforme documentação técnica. Créditos gráficos registrados: Keith333, Mikodrak, Clint Bellanger (Fireball Spell / Icicle Spell, CC BY 3.0), Kutejnikov (17 Rings) e KDRN (12 Fantasy Rings, CC0 declarado). Consultar as fontes e direitos de cada recurso; créditos não substituem permissão de redistribuição. Nenhuma associação oficial com o desenvolvedor original é alegada.

## Documentação técnica
- [Histórico de desenvolvimento e revisão J12](J11_STATUS_E_EXECUCAO.md)
- [Histórico de interface, expansão, equilíbrio e efeitos](J8UI2C7_STATUS.md)
- [Auditoria territorial](ALPHA_0_4_AUDITORIA.md)
- [Roadmap](ROADMAP.md)
- [Pesquisa de dragões](DRAGOES_EXPANSAO_FUTURA.md)
