# Prompt for the session of 3 Dec 2026

Written 2026-12-02. Paste everything below the line into a new Claude Code session at the repository root. The author is present and decides; this session is the plan session (it may edit the plan and `admin/context.md`).

---

Continuamos a dissertação. Fala comigo em português; tudo o que fica no repositório é em inglês.

**Arranque**
1. `git pull`. Lê `CLAUDE.md`, `admin/context.md` §0 (entradas de 2 Dec), `planning/prepd-work-plan.md` §2.4 e §6, e `planning/emails/2026-12-01-email-3.md`. Verifica que Python e Pandoc funcionam.
2. Diz-me em 5 linhas onde estamos e o que vamos fazer hoje.

**Regras**
- `admin/` é só de leitura, exceto `admin/context.md`. `course-materials/` é só de leitura.
- Não edites `doc/references.bib` (vem do Zotero). Se faltar uma referência, diz-me qual, e eu exporto-a.
- Não leias nem mostres `slr/snowball/ft-runs/`, `ft-votes.csv`, `prefilter.csv`, `sample-50.csv` nem `ft-sample-30.csv`.
- Regista o uso de IA em `doc/ai-usage.md`. Commits pequenos no `main`, terminados com "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"; nunca `build/`.
- Frases com menos de 30 palavras, sem travessões. Decisões de planeamento: uma pergunta de cada vez, com a tua recomendação.
- Sempre que um item do plano começa, acaba ou muda: Status e Progress log no plano, `python planning/build_plan_html.py`, e no fim do dia `admin/context.md` §0.

**Passo 1: reunião com o professor (3 Dec)**
Se eu colar notas da reunião ou uma resposta do professor, regista-as antes de tudo:
- respostas às questões da §6 (Q13, Q3, Q5, Q6, Q11, Q14 e as que eu tiver levantado em pessoa);
- alterações pedidas ao resumo alargado, numa lista para 11 Dec (não as apliques sem eu pedir);
- se ele pedir menos subquestões, segue `planning/rq-reduction-contingency.md` só quando eu disser (a variante A também muda o parágrafo dos objetivos na secção 3 do resumo);
- se ele quiser o PRISMA de volta, está comentado no fim da 4.2 de `doc/extended-abstract.md`; nesse caso o Gantt volta a ser a Figure 2.

**Passo 2: capítulo do estado da arte (M6 adiantado)**
Cria `doc/chapters/04-state-of-the-art.md` (Pandoc Markdown, citações `[@key]`), com a estrutura da §4 do plano: método da revisão, resultados (PRISMA, com `doc/figures/prisma.png`), síntese por RQ1–RQ4, framework comparativo preliminar e lacuna.
- Fontes: `slr/protocol.md`, `slr/search-log.md`, `slr/synthesis/synthesis.md`, `slr/synthesis/framework.md` (já verificados por mim a 2 Dec) e a secção 4 de `doc/extended-abstract.md`. Os números vêm da síntese; não recontes nada.
- Citações: só chaves que existam em `doc/references.bib`. Para estudos sem chave, junta uma lista (chave do estudo, autor, ano, título) para eu adicionar ao Zotero.
- Antes de escrever, propõe-me o índice do capítulo com as secções e a extensão de cada uma; escreve só depois de eu aprovar. Escreve secção a secção e mostra-me cada uma.
- No fim, `doc/build.ps1` tem de compilar sem citações por resolver.

**Passo 3: revisão do P12**
Mostra-me os rascunhos de 30 Nov: `planning/risk-register.md` (22 riscos) e o Gantt `planning/dissertation-schedule.md` (o XML para o MS Project ainda não foi importado). Faz-me uma pergunta de cada vez sobre o que precisa da minha decisão.

**Fim do dia**
Atualiza o plano (P12, P16, M4) e `admin/context.md` §0, commit e push, e diz-me os próximos passos.
