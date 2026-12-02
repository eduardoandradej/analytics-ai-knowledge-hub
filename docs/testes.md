# Testes

[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md)

Todos os testes usam somente a biblioteca padrão do Python. O teste de equivalência Python × R do laboratório 01 roda quando o `Rscript` está instalado; caso contrário, é pulado e o restante segue.

```bash
python scripts/validate_catalog.py        # schema + regras semânticas do catálogo
python scripts/generate_catalog.py --check  # derivados (JSON, CSV, índices) em dia
python scripts/check_links.py             # links, imagens (Markdown e HTML) e âncoras locais em todos os .md
python -m unittest discover -s tests -v   # suíte completa
```

| Arquivo | O que cobre |
|---|---|
| `tests/test_catalogo.py` | Schema, IDs, URLs normalizadas, encurtadores, rastreamento, regras de `validado`, derivados em dia, prioridade da Disciplina 01 |
| `tests/test_import.py` | Importador em cópia temporária do repositório: simulação sem escrita, novos, complementos sem sobrescrita, conflitos, rejeição de encurtadores, CSV, ZIP, ZIP inseguro, pacote inválido, histórico e bloqueio de reprocessamento |
| `tests/test_laboratorio.py` | Funções do laboratório 01, reprodutibilidade dos dados sintéticos e igualdade das saídas Python e R |
| `tests/test_integridade.py` | Diretrizes de integridade acadêmica nos arquivos exigidos, texto oficial em destaque no README, modelos com aviso, ausência de datas não confirmadas, biblioteca temática e criação de áreas de acompanhamento |
| `tests/test_navegacao.py` | Páginas por formato (cada recurso na sua página, validados primeiro, português antes, preprints separados), "Comece em português" e "Primeira visita" só com validados; chamada "Primeira vez por aqui?" logo após o menu do README, guia sem comandos Git e com caminhos para todas as áreas, trilha original preservada, links de retorno ao início e ao guia em todas as páginas, âncoras válidas e regra de identificadores do GitHub |
| `tests/test_repositorio.py` | Links locais, SVG bem-formados, ausência de segredos, termos internos e PDFs versionados; **higiene**: nenhum temporário versionado e nenhum asset, modelo ou documento órfão |

## Última execução

2026-12-02, Python 3.13 e R 4.3.3: **52 testes, todos aprovados**, incluindo a equivalência Python × R. A verificação remota de links (`check_links.py --rede`) é opt-in e não roda no CI.
