# Boletim Infecto

Boletim diário de infectologia: página com abas (GitHub Pages) e e-mail das 7h nos dias úteis.

- `index.html` + `data/boletim.json`: a página. O JSON do dia é gerado pela tarefa agendada.
- `email/gerar_email.py`: monta o e-mail a partir do JSON.
- `apps-script/Code.gs`: recebe o feedback (Útil / Não útil / preferências) numa planilha Google.
- `tarefa/roteiro.md`: o que a tarefa agendada faz todo dia útil.

Sem dados de pacientes. O código de acesso e os destinatários nunca ficam neste repositório.
