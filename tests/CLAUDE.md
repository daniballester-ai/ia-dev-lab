# CLAUDE.md (escopo: tests/)

Regra específica desta pasta, além das convenções do CLAUDE.md raiz:

- Usar apenas `unittest` da biblioteca padrão (não usar `pytest` neste projeto).
- Nome dos arquivos: `test_<modulo>.py`.
- Nome dos métodos: `test_<funcao>_<cenario_testado>` (ex.: `test_validar_cpf_invalido`).
- Cada teste deve seguir o padrão Arrange-Act-Assert, com um comentário `# arrange`,
  `# act`, `# assert` separando as três partes quando o teste tiver mais de 3 linhas.
