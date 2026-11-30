# Como trabalho com IA: do pedido à produção

Público: desenvolvedores do laboratório da PGE-MS. Duração: 15 a 20 minutos. Ocasião: apresentação interna, projetada
de dentro do Claude (artefato). Estilo cinema (`docs/cinema.md`), tema `pge`, 13 paradas em 6 cenários. Prazo: 1h30
a partir do "sim" de 30/11/2026.

Mensagem em uma frase: uma pessoa sozinha, com quatro assinaturas de IA e um fluxo de PR pequeno, revisão cruzada e
teste como portão, mantém um sistema que gente de verdade usa todo dia. O que a plateia leva: convicção de que o método
funciona (o fecho é o resultado, sem proposta de adoção).

## Metáfora

O pedido é um fio de luz laranja que sai de um celular no escuro e atravessa uma fábrica até acender um prédio de dia.

| cenário | o que o fio encontra |
|---|---|
| 1. noite e celular | o fio nasce na tela e se divide em duas portas (Grokbot e orquestrador) |
| 2. quatro torres | uma torre por assinatura, altura proporcional ao preço; a do orquestrador despacha fios finos para executores |
| 2b. a laje | a câmera sobe e mostra que a fábrica inteira está sobre uma laje: a VM Linux |
| 3. o bloco | o fio vira um bloco pequeno (o PR); atrás dele, a fileira dos PRs já juntados |
| 4. revisão | dois feixes das outras torres varrem o bloco; na segunda rodada só um volta |
| 5. parede e portão | 32.400 pontos acendem em onda; ao lado, 4 VMs Spot; o portão só abre com "verificado" |
| 6. amanhecer | o prédio do QuatiLex acende, o céu clareia e aparecem os números de produção |

## Roteiro

| # | manchete | o que a tela prova | fonte |
|---|---|---|---|
| 1 | Tudo começa com uma mensagem. | o celular acende no escuro | fala do usuário (30/11/2026) |
| 2 | Duas portas de entrada. | Grokbot → agentes no T3 Code; ou orquestrador | fala do usuário |
| 3 | Quatro assinaturas, US$ 420 por mês. | Claude 100, Gemini 200, ChatGPT 20, Grokbot 100 (altura = preço) | fala do usuário; soma 420 |
| 4 | Um orquestra, vários executam. | Carbon ou Fable despacha modelos menores | fala do usuário |
| 5 | Tudo roda numa VM Linux. | devvm-pge: Ubuntu 24.04, 4 vCPU, 15 GB, Azure | `uname -a`, `nproc`, `free -g` na VM em 30/11/2026; Azure: regras de ambiente do usuário (`~/.claude/CLAUDE.md`, pool em RG-DEVVM) |
| 6 | PR pequeno, um assunto só. | o fio vira bloco | fala do usuário |
| 7 | 942 PRs juntados. | fileira de 942 blocos; 5.423 commits desde 20/05/2026 | `gh pr list --state merged` e `git rev-list --count HEAD` no `~/repos/quatilex` da VM, 30/11/2026 |
| 8 | Quem escreve não revisa. | dois feixes de modelos diferentes do autor | fala do usuário; `~/.claude/rules/revisao-pr-modelos.md` |
| 9 | No máximo duas rodadas. | segunda rodada só com quem reprovou | `~/.claude/rules/revisao-pr-modelos.md` (limite rígido de 2 sessões) |
| 10 | 32.400 testes antes do merge. | parede de 32.400 pontos | `pytest --collect-only -q tests/unit tests/integration` na VM, 30/11/2026; 305 arquivos `*.test.*`/`*.spec.*` em `frontend/src`; etapas de `scripts/verificar.sh` |
| 11 | Nada sobe sem prova. | seletor de afetados, 4 VMs Spot de 32 vCPU, tag `verificado/<sha>` | `CLAUDE.md` do QuatiLex (seção verificação e deploy), `scripts/deploy_prod.sh`, `~/.claude/rules/testvm-spot-pool.md` |
| 12 | QuatiLex em produção. | 58 usuários nos últimos 30 dias, 24.010 peças, 14.725 processos; AWS São Paulo | SQL só leitura no banco de produção via SSM (instância em sa-east-1), 30/11/2026 15h05 UTC |
| 13 | Nota 4,90 de 5. | 1.607 das 1.749 avaliações com 5 estrelas | mesma consulta (`conversas.nota`, 1 a 5 estrelas ao finalizar a peça) |

Números completos da consulta de produção (30/11/2026): 88 usuários com acesso liberado; 58 com uso nos últimos 30
dias e 45 nos últimos 7 (sessão ou chat); 24.010 peças desde 17/06/2026; 14.725 processos; 4.606 conversas; 1.749
avaliações, média 4,90 (5: 1.607; 4: 125; 3: 11; 2: 1; 1: 5). O voto de polegar do chat não tem registro e ficou de
fora.

## Decisões

- Manchete em caixa normal: o tema `pge` só aceita caixa alta em rótulo curto (`temas/pge/regras.md`).
- Laranja só no fio do pedido e nos números de destaque; o resto da fábrica é luz fria do `--cor-fundo` e do
  `--cor-papel`. "Ficam verdes" virou "acendem": o tema não tem verde.
- Rótulos das torres e das peças da fábrica ficam no HTML, presos à posição 3D projetada em cada quadro.
- Sem espec formal nem plano separado, pelo prazo; o desenho aprovado na conversa está aqui.

## Entrega como artefato

Publicado em https://claude.ai/artifact/9c9nwopNCrw5riFTz6fL6h (privado). O artefato bloqueia folha de estilo e script
que não estejam no próprio arquivo, então a página publicada é o `deck.html` com o script empacotado pelo esbuild
(`--bundle --format=esm --minify`, motor e three.js num só bloco) e o `tema.css` embutido, com fontes e logo em
`data:`. Fica em `artefato/`, fora do git; para regerar, repita esses dois passos e publique o mesmo arquivo. A
página empacotada passou pelo `./ap paradas` com os mesmos 13 quadros do deck.
