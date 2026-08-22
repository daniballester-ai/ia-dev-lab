# ADR 0001: Escolha da ferramenta de IA para desenvolvimento

## Status
Aceito

## Contexto
A atividade prática pede a configuração de pelo menos uma ferramenta de IA para
desenvolvimento, testada dentro do projeto `ia-dev-lab`, cobrindo tanto a categoria
"IDE + assistente" quanto "CLI agent".

## Decisão
Usar o **Claude Code** (Anthropic) como ferramenta de IA, rodando integrado ao VS Code
via extensão nativa. Essa escolha cobre as duas categorias ao mesmo tempo: funciona como
CLI agent (acesso a arquivos, terminal e Git do projeto) e como assistente dentro do
editor (IDE + assistente), sem precisar configurar duas ferramentas separadas.

## Alternativas consideradas
- **VS Code + GitHub Copilot**: bom para autocomplete inline, mas com menos autonomia
  para tarefas multi-arquivo e operações de terminal/Git dentro do fluxo de trabalho.
- **Codex CLI**: alternativa de CLI agent equivalente; não escolhida por já haver
  familiaridade prévia com o Claude Code.

## Consequências
- O projeto usa `CLAUDE.md` (em vez de `AGENTS.md`) como arquivo de contexto, por ser o
  formato nativo do Claude Code.
- Regras de escopo por pasta (ex.: `tests/CLAUDE.md`) ficam disponíveis nativamente,
  sem necessidade de convenção adicional.
- A integração com servidor MCP (Etapa 5) usa o arquivo `.mcp.json`, também no formato
  nativo do Claude Code.
