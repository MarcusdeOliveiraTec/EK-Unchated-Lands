# Estado operacional — J11O a J11X (17/12/2026, horário de Belém)

## Regra vigente do mantenedor
O que funciona e foi aprovado deve permanecer congelado. Reabrir exclusivamente por defeito reproduzível, regressão, incompatibilidade ou autorização explícita, nunca por mero retoque cosmético ou contagem de pixels. Trabalhar em lotes maiores de frentes independentes, com um único APK candidato por lote, depois de testes estáticos. Não alterar território, arquitetura urbana, mecânicas ou balanceamento durante este ciclo gráfico. Não publicar APK, DEX, recursos extraídos, payloads proprietários, saves ou segredos.

## Registro por revisão
| Revisão | Entrega relatada | Evidência/estado |
|---|---|---|
| J11O | Restaurou nitidez dos ícones e preservou DEX J11M | APK localizado, compilado |
| J11P | Padronização seletiva de ícones | Incorporada na J11Q; sem homologação isolada |
| J11Q | Cinco partículas, cinco sprites de cabeça/elmos, três referências adicionais de arma; água Freeport | APK 356 MiB, 70 modificações, gerado 20:22; jogo normal confirmado |
| J11R | 30 candidatos: cenário, vestuário, criaturas, efeitos | Funcionamento geral informado; total aplicado não confirmado por relatório |
| J11S | 35 candidatos: vestuário, cenário, criaturas, efeitos | Funcionamento geral informado; total aplicado não confirmado por relatório |
| J11T inicial | 11 candidatos, 0 compatíveis | Rejeitada; nenhum APK gerado |
| J11T v2 | 11 recursos com hashes da coleta real de 703 entradas; projéteis, sete efeitos, espadas e terreno | Compilação confirmada; base usada nas revisões posteriores |
| J11U | 32 sprites de armaduras masculinas, quatro criaturas | Validação geral confirmada |
| J11V | 6 mapas/1650 células candidatas e 24 sprites de elmos | Compilou; mantenedor rejeitou ganho visual dos retoques de elmo, sem solicitar reversão; congelar |
| J11W | 49 mapas, 62.211 células aquáticas, 2 recursos adicionais | Captura confirma 51/51 aplicáveis, APK 362 MiB gerado 22:12, DEX preservado e certificado verificado; jogo normal informado. Última base com funcionamento geral confirmado |
| J11X r1 | 92 mapas, 51.129 células aquáticas candidatas em sete famílias, 17 pares atlas/tileset, 4 efeitos redesenhados, 96 modificações + 34 adições | Candidata; Termux não retornou ao prompt. Não há confirmação de APK, assinatura ou homologação. Não promover a base |
| J11X reparo r2 | Mesmo pacote gráfico; extração base85 por blocos, progresso por fase; sem nova arte | Sintaxe, SHA do pacote, integridade ZIP e 130 hashes de payload verificados localmente. Mantenedor confirmou compilação em 17/12/2026; execução dentro do jogo e aparência ainda não confirmadas |

Não somar contagens de mapas/células de versões como cobertura mundial única: há sobreposição e não há auditoria final de renderização. Funcionamento geral não é homologação específica de todas as missões/efeitos.

## Diagnóstico de execução J11X
O atualizador original contém 17.127.050 caracteres base85 distribuídos em mais de 155 mil literais; faz decodificação integral antes de emitir o primeiro log. Isso pode consumir memória e CPU excessivas no Android; não é causa confirmada do travamento sem dados de processo. Reparo lê o arquivo J11X.py original sem importá-lo, extrai em blocos e exige SHA original b7f8a9f19a3f442194a98efecfc7c2a095d904ac6f6f383c6b082914ee3b7609. ZIP interno SHA256 46077571c2e67971f08c3cbf11c666dd37b29e417ffb176f9e34e373d6c0dc1b; 130 recursos + manifesto verificados. Reparo SHA256 a331b8105aa228e188abc7b367bab65ec2579ab1ef411fb88dd384533d459e4a. Guardas de base, assinatura, alinhamento, DEX e hashes preservadas. Não executar dois builds simultâneos, não sobrescrever APK existente, não excluir J11W. Sem confirmação física, não declarar J11X concluída.

## Frentes e critérios de encerramento
| Frente | Estado | Critério para seguir/encerrar |
|---|---|---|
| HUD, menus, barras, controles, ícones aprovados | Congelada | Só regressão ou defeito comprovado; não reabrir aparência |
| DEX J11M e colisão jogador/companheiros | Congelada | Casos de passagem confirmados; preservar byte a byte; linha de visão residual só por defeito comprovado |
| Equipamentos já revisados e elmos | Congelada | Não gastar etapas com acabamento imperceptível; não reverter sem solicitação |
| Água de J11W já aprovada | Preservar | Não reprocessar por preferência estética; somente lacuna comprovada ou defeito |
| J11X água restante | Compilada; validação visual pendente | Testar biomas, margens, emendas, desempenho e colisão; fechar após cobertura auditada, sem retrabalho de mapas aprovados |
| Cachoeiras, espuma e correntezas | Pendente | Identificar referências e suporte efetivo de animação; integrar onde houver contexto; teste real |
| Efeitos de habilidades | Parcial; congelar efeitos aprovados | Só novos efeitos ainda ausentes ou defeitos concretos, manter dano/recarga |
| Animações corporais de combate | Pendente | Mudança de sequência/movimento perceptível, sincronização camadas/armas, teste real; não contar recolor como animação nova |
| Criaturas, NPCs, armas, escudos e modelos realmente distintos | Pendente seletiva | Curadoria autorizada, melhoria visível em tamanho de jogo, referência correta e sem regressão |
| Curadoria visual de itens do jogo | Pendente; autorizada em 17/12 | Substituições visualmente superiores e semanticamente coerentes; preservar mecânicas e artes aprovadas |
| Vegetação animada, clima, iluminação, fauna ambiental | Pendente | Investigar capacidade do motor e desempenho, piloto em recursos ainda não modernizados |
| Tradução/diário/contratos e regressões | Somente defeitos comprovados nesta fase | Não reabrir textos aprovados; verificar notificações recorrentes Freetown se reproduzidas |
| Território, arquitetura, Thuram, ilhas, arena, classe nova, balanceamento | Suspensa nesta fase | Retomar apenas por decisão do mantenedor após encerramento gráfico |

## Ordem operacional
1. J11X compilada segundo o mantenedor; confirmar abertura, save e renderização antes de depender dela. J11W permanece como recuperação.
2. Após J11X validada, fechar o sistema aquático com auditoria de cobertura e lacunas reais; se já atende, congelar. Cachoeiras/correntezas apenas onde viáveis.
3. Em paralelo preparar um lote grande de animações corporais, modelos distintos, curadoria visual de itens, ambientação viva e efeitos ainda inéditos; selecionar por diferença perceptível em escala real e compatibilidade técnica. Não obrigar download para cada ajuste.
4. Homologar por função, atualizar documentos/registro de alterações e encerrar etapa gráfica com lista explícita do que foi implementado, rejeitado, congelado e adiado. Preservar decisões anteriores de expansão e equilíbrio no plano diretor.

Nenhum APK nem recurso de terceiros foi publicado por esta atualização documental.

## Decisão adicional — curadoria visual dos itens (17/12/2026)
Curadoria visual de itens do jogo: substituir seletivamente artes, ícones e, quando aplicável, modelos físicos de itens cuja aparência seja genérica, incoerente com a função ou claramente inferior a uma alternativa existente autorizada. Priorizar diferença perceptível na escala real do jogo, silhueta, material, função e identidade por família (armas, escudos, armaduras, poções de cura/mana/restauração, pergaminhos, acessórios, ingredientes, materiais e itens de missão). Diferenciar variantes e tiers sem depender exclusivamente da cor; evitar duplicatas confusas. Comparar alternativas lado a lado, verificar aliases, atlas normal/linear, referências de equipamento corpo a corpo/à distância, dimensões, transparência, animações e consumidores compartilhados. Preservar IDs, nomes funcionais, atributos, efeitos, preços, drops, receitas, missões, saves e artes já aprovadas; não substituir o item lógico nem alterar balanceamento nesta frente. Não gerar arte de itens por IA; aproveitar recursos existentes autorizados e registrar origem/créditos. Não publicar payload proprietário. Agrupar no próximo lote gráfico maior e fechar por famílias após validação visual; não revisitar por retoques imperceptíveis.
