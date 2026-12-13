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
