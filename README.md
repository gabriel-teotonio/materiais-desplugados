# Materiais desplugados — skill para produtos low-ticket (BNCC Computação)

Skill do Claude Code (`.claude/skills/material-desplugado/`) + 9 subagentes (`.claude/agents/`) para criar kits imprimíveis de
robótica desplugada, pensamento computacional, mundo digital e cultura digital, alinhados à **BNCC Computação**
(Pré-escola, Anos Iniciais e Anos Finais): atividades com peças de recortar e usar + planos de aula, em PDF A4.

- **Fluxo:** briefing → mapa BNCC (códigos verificados por script) → pesquisa → design instrucional (`kit.yaml`) → **Gate A** → páginas/PDF → **Gate B** → empacotamento.
- **Testes:** `python3 -I .claude/skills/material-desplugado/scripts/selftest.py` (21 defeitos propositais devem ser reprovados; QA de PDF; lookup BNCC).
- **Produto piloto:** `produtos/robo-bit-pre/` (pré-escola, 4 atividades, 3 planos) com os relatórios dos dois gates.
- **Pesquisa:** `research/` (BNCC Computação oficial extraída e validada, pedagogia, mercado BR, fontes internacionais e licenças, guia visual).
  Os PDFs/prints de terceiros baixados **não** estão no repositório (direitos).
- Referências e regras: `.claude/skills/material-desplugado/SKILL.md`.

Licenças: fontes tipográficas sob SIL OFL 1.1 (`assets/fonts/*/OFL.txt`). Textos oficiais da BNCC Computação reproduzidos literalmente com fonte citada.
Atenção: o conteúdo do kit piloto é produto à venda — mantenha o repositório privado se não quiser distribuí-lo.

## Codex (OpenAI)
Funciona também no Codex: `AGENTS.md` (instruções do repo), skill em `.agents/skills/material-desplugado` (symlink para `.claude/skills/...`) e subagentes em `.codex/agents/*.toml` — **gerados** a partir de `.claude/agents/*.md` com `python3 -I .claude/skills/material-desplugado/scripts/sync_codex_agents.py` (o `selftest.py` confere a sincronia). No Codex, peça o subagente pelo nome (ex.: `revisor_bncc`). Limite: o Codex não restringe ferramentas por agente; para auditoria somente leitura use `--sandbox read-only`.
