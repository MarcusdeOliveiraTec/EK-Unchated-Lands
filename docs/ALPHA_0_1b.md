# Alpha 0.1b — identidade visual e auditoria ENB integral

13/12/2026. Candidato compilado localmente a partir da REV10.4 assinada (SHA-256 9f18edc9161610a74f329b61ca3f49d1612b8572ddd6a325fd9d428ab1f348e5). Não assinado nesta sessão; teste físico pendente.

## Identidade
Artes fornecidas e aprovadas pelo mantenedor: Minotauro na masmorra (1536x1536) e banner Unchated Lands (1536x512). Redimensionamento Lanczos sem recorte nem deformação; margens laterais para ajustar proporção. Logo secundário mantém margens transparentes, com banner central opaco.

| Recurso | Dimensões | SHA-256 |
|---|---|---|
| assets/data/ui/logo.png | 1673x530 | 2d3912d45562f372ff54c1050b29930995cb3b2c27a91fcec738eb948dd9f82f |
| assets/data/ui/logo2.png | 550x162 | e0264b3f06b15651a52f4820be53e70a2c3b67919b7ca9989a6ff6b00ea3c1cd |
| assets/data/ui/logo3.png | 1295x408 | 2789c7958849ab178eb8ba34b8dbeab944cc462065b81e3f2b3a8f14266c361d |
| res/drawable-xhdpi/icon.png | 96x96 | 1f781d29e3f72027afe601631e99bcb1f99092ac69e19cd6d31ad425953ca864 |

23 arquivos modificados (19 da Alpha 0.1 + 4 PNGs). Teste ZIP/CRC e comparação exata de entradas aprovado. DEX, manifesto, resources.arsc e splash1/2/3 idênticos à base. APK candidato: 336820748 bytes, SHA-256 b0848fbcce9beba3224f1318c5446122183a1db0ab87dba864bdc8f8774c14d6. Nenhum novo recurso ENB importado. O package ID e rótulo Android permanecem os do Reforged; instalação assinada com a mesma chave substitui o app existente. Backup obrigatório; não desinstalar.

## ENB integral
O arquivo EK_ENB_eng.apk está completo nesta sessão: 397657892 bytes, SHA-256 06475fc53ee31de030ea1bfbbabcd688dcf785b6bffe0973c50772ed7f5f9037, 4266 entradas, CRC válido. Esta análise supera a recuperação parcial anterior.

Comparação por SHA-256, contando arquivos em assets/data:

| Área | Total ENB | Mesmo caminho/hash | Mesmo hash outro caminho | Hash ausente na REV10.4 | Caminho ausente |
|---|---:|---:|---:|---:|---:|
| Sprites |772|53|19|700|431|
| Sons |401|40|5|356|315|
| Mapas/TMX |621|197|2|422|236|
| Diálogos |1294|654|1|639|146|
| Missões |244|203|0|41|19|
| Músicas |51|11|0|40|18|
| Gráficos |330|100|7|223|10|
| Mundo |55|16|0|39|11|
| Regras |26|3|0|23|0|
| Interface |160|108|0|52|8|

Diferenças binárias ou caminhos ausentes não significam necessariamente novidades. Exemplos para auditoria: sprites de wyvern, minotauro, ferreiro e camelo; sons de ape e batrax; arquivos de cenário altar, blacksmith, barreiras e paredes; tabelas advent, civilian, headhunt e traveler_random. Descartar Thumbs.db como recurso de jogo. Priorizar verificação de dependências de atlas, nomes e IDs; nenhuma fusão integral. Respeitar autorização dos autores.

## Instalação e validação
Usar o atualizador 0.1b com script 0.1 e pasta arte contendo as quatro imagens adaptadas (fornecidas separadamente no pacote privado de entrega). O repositório contém somente scripts e documentação; não contém as imagens binárias nem APK. Python sem Pillow necessário no telefone. Assinatura local com certificado da REV10.4 e verificação apksigner. Validar abertura, ícone, menu, carregamento de save e gameplay anterior. Não declarar compatibilidade até teste.

## Homologação inicial Android — 13/12/2026

O mantenedor confirmou instalação bem-sucedida, abertura normal e acesso ao jogo dentro de uma tumba. A aprovação limita-se à instalação, inicialização e acesso ao gameplay. Não houve ainda verificação geral da identidade visual, NPCs, recompensas, comércio ou compatibilidade completa de saves. Alpha 0.1b passa a ser a referência de desenvolvimento com inicialização validada; preservar a base e os backups. Nenhuma regressão reportada neste teste inicial.
