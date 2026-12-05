# Roteiro da tarefa agendada: Boletim Infecto

Roda nos dias úteis às 6h3x (horário de Brasília), para o e-mail sair perto das 7h.
Conectores: Gmail (enviar) e Google Sheets (ler feedback). Repositório: boletim-infecto (GitHub Pages).

## Regras fixas
- Destinatários e código de acesso (token) vêm do texto da tarefa agendada, nunca do repositório, que é público. Enquanto o Lucas não aprovar, a lista tem só o e-mail dele.
- Nunca gravar nem citar dados de pacientes.
- Todo item precisa de link para a fonte original. Não inventar artigo, número ou diretriz: se uma fonte falhar, deixar a seção com menos itens e dizer "fonte indisponível hoje".
- Preprints marcados com `preprint: true`.
- Escrever em português do Brasil, frases curtas, sem jargão de marketing.

## Passos
1. **Ler a planilha** "Boletim Infecto - dados" (conector Sheets, ID `1-_oJeHm59JSlEvUD0VfvzYfo4tEO45c98u4OHlNiFZY`):
   - `Feedback` dos últimos 60 dias: peso por tema = soma dos votos (últimos 14 dias valem 1, antes 0,5). Aplicar o mesmo em fonte e tipo de estudo.
   - `Preferencias`: somar `ajuste_manual × 2` ao peso do tema.
   - `Sugestoes` e `Pulso` novos: considerar e, se pedirem mudança de fonte ou tema, anotar no fim do resumo semanal.
2. **Artigos** (últimas 24 h; na segunda, desde sexta): PubMed (busca por temas de infectologia), Clinical Infectious Diseases, Lancet Infectious Diseases, medRxiv (seção Infectious Diseases). Escolher 4 a 8 para `dia: true`, com `relevancia` de 0 a 3 (desenho do estudo, tamanho, relevância para o Brasil e para hospital) e `porque` explicando a escolha. 1 em cada 10 itens pode vir de tema com peso baixo, para não sumir de vez.
   - Na segunda: `resumoSemanal` com os 5 itens mais bem avaliados da semana anterior (`semana: true`).
3. **Diretrizes** (últimos 30 dias, só o que é novo ou atualizado): MS, ANVISA, SBI, IDSA, CDC, OMS. Campos: status (Nova, Atualizada, Consulta pública), o que mudou em 1 a 3 itens, impacto na prática.
4. **Painel SP**: InfoDengue (dengue e chikungunya, município 3550308, última SE fechada e as 20 anteriores para a série), InfoGripe (SRAG por influenza, COVID-19 e VSR em SP), CVE-SP e SINAN (sarampo e outras notificações relevantes). Níveis no padrão InfoDengue.
5. **Surtos**: ProMED, OMS (Disease Outbreak News), ECDC, OPAS. Ordenar por risco de chegada ao Brasil (alto, médio, baixo) com o motivo: conexão aérea com SP, vetor presente, sazonalidade, cobertura vacinal.
6. **Destaques**: os 3 itens mais importantes do dia (nível r = exige ação, a = atenção, i = informativo).
7. **Gravar** `data/boletim.json` (formato do exemplo no repositório) e guardar cópia em `data/arquivo/AAAA-MM-DD.json`. Commit e push na branch `main`: o GitHub Pages atualiza sozinho.
8. **Gerar o e-mail**: `BOLETIM_TOKEN=<token> python3 -I email/gerar_email.py data/boletim.json config.json /tmp/email.html`.
9. **Enviar** pelo Gmail para os destinatários, assunto `Boletim Infecto · <dia da semana, DD/MM>`, corpo HTML de `/tmp/email.html` (texto alternativo em `/tmp/email.txt`).
10. Se algum passo falhar, enviar ao Lucas um e-mail curto dizendo qual fonte ou passo falhou, em vez de um boletim incompleto sem aviso.
