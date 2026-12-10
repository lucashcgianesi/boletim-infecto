# Roteiro da tarefa agendada: Boletim Infecto

Roda nos dias úteis às 6h3x (horário de Brasília), para o e-mail sair perto das 7h.
Conectores: Gmail (enviar) e Google Sheets (ler feedback). Repositório: boletim-infecto (GitHub Pages).

## Regras fixas
- Destinatários e código de acesso (token) vêm do texto da tarefa agendada, nunca do repositório, que é público. Enquanto o Lucas não aprovar, a lista tem só o e-mail dele.
- Nunca gravar nem citar dados de pacientes.
- Todo item precisa de link para a fonte original. Não inventar artigo, número ou diretriz: se uma fonte falhar, deixar a seção com menos itens e dizer "fonte indisponível hoje".
- Preprints marcados com `preprint: true`.
- Escrever em português do Brasil, frases curtas, sem jargão de marketing.

## Fontes permitidas (pedido da Bárbara, 10/12/2026)
Usar **somente** estas fontes em Artigos, Diretrizes e Destaques. Nada de medRxiv/preprints, Eurosurveillance, Vaccine, ICHE, subtítulos das revistas (Lancet Infect Dis, JAMA Intern Med, Nature Medicine etc.), OMS, ECDC, ProMED ou outras, até o Lucas dizer o contrário.
- **Revistas** (só a revista principal): Nature, New England Journal of Medicine, The Lancet, Clinical Infectious Diseases, JAMA, Clinical Microbiology and Infection (CMI, ESCMID).
- **Sociedades e agências**: IDSA, CDC (inclui MMWR e HAN), ESCMID, SHEA, ASM, SBI.
- **Nacionais**: Ministério da Saúde, COVISA (Coordenadoria de Vigilância em Saúde da Prefeitura de SP), ANVISA.
- **Revisões**: Cochrane, UpToDate, PubMed. No PubMed, só revisões sistemáticas, meta-análises e revisões de infectologia (filtro `pubt.systematicreview` ou `pubt.review`), de qualquer periódico indexado; artigos originais continuam vindo só das seis revistas. Cochrane: novas revisões do Cochrane Database of Systematic Reviews. UpToDate: atualizações de infectologia ("What's new"), se a página abrir; ela costuma ser fechada para acesso automático, então não insistir.
- Exceção provisória: o **Painel SP** continua usando os dados do InfoDengue e do InfoGripe, e a aba **Surtos** pode usar OMS e OPAS como dado de vigilância, enquanto o Lucas não decidir o contrário. Sempre que possível, prefira o mesmo dado publicado por MS, COVISA ou CDC.
- Nature, NEJM, Lancet e JAMA publicam de tudo: pegar só o que for de infectologia, microbiologia, controle de infecção, vacinas ou antimicrobianos.

## Passos
1. **Ler a planilha** "Boletim Infecto - dados" (conector Sheets, ID `1-_oJeHm59JSlEvUD0VfvzYfo4tEO45c98u4OHlNiFZY`):
   - `Feedback` dos últimos 60 dias: peso por tema = soma dos votos (últimos 14 dias valem 1, antes 0,5). Aplicar o mesmo em fonte e tipo de estudo.
   - `Preferencias`: somar `ajuste_manual × 2` ao peso do tema.
   - `Sugestoes` e `Pulso` novos: considerar e, se pedirem mudança de fonte ou tema, anotar no fim do resumo semanal.
2. **Artigos** (últimas 24 h; na segunda, desde sexta): só as seis revistas da lista. Listar novidades por periódico no crossref, uma chamada por vez: `api.crossref.org/journals/<ISSN>/works?filter=from-created-date:AAAA-MM-DD&select=DOI,title,created`. ISSNs: Nature 1476-4687, NEJM 1533-4406, Lancet 1474-547X, CID 1537-6591, JAMA 1538-3598, CMI 1469-0691 (se vier vazio, tentar o ISSN impresso: 0028-0836, 0028-4793, 0140-6736, 1058-4838, 0098-7484, 1198-743X). Também valem os sites das revistas (advance articles / online first) e o MMWR do CDC. Revisões: PubMed pelo site (WebFetch em `pubmed.ncbi.nlm.nih.gov/?term=<tema>&filter=pubt.systematicreview&sort=date`; as E-utilities costumam ser bloqueadas; se der limite de acesso, tentar de novo uma vez depois de outro passo) e Cochrane pelo crossref (ISSN 1465-1858). Incluir 1 a 2 revisões por dia quando houver, com `tipo: "Revisão sistemática"` ou `"Revisão"`. Escolher 4 a 8 para `dia: true`, com `relevancia` de 0 a 3 (desenho do estudo, tamanho, relevância para o Brasil e para hospital) e `porque` explicando a escolha. Se as revistas da lista tiverem menos de 4 artigos de infecto na janela, ampliar até 7 dias sem repetir itens já publicados, ou publicar menos itens; nunca completar com outra fonte. 1 em cada 10 itens pode vir de tema com peso baixo, para não sumir de vez.
   - Na segunda: `resumoSemanal` com os 5 itens mais bem avaliados da semana anterior (`semana: true`).
3. **Diretrizes** (últimos 30 dias, só o que é novo ou atualizado): Ministério da Saúde, COVISA, ANVISA, SBI, IDSA, CDC, ESCMID, SHEA, ASM. Campos: status (Nova, Atualizada, Consulta pública), o que mudou em 1 a 3 itens, impacto na prática.
4. **Painel SP**: InfoDengue (dengue e chikungunya, município 3550308, última SE fechada e as 20 anteriores para a série), InfoGripe (SRAG por influenza, COVID-19 e VSR em SP), COVISA e Ministério da Saúde (sarampo e outras notificações relevantes). Níveis no padrão InfoDengue.
5. **Surtos**: CDC (HAN, Travel Health Notices), Ministério da Saúde, ANVISA, COVISA; OMS (Disease Outbreak News) e OPAS só pela exceção provisória acima. Ordenar por risco de chegada ao Brasil (alto, médio, baixo) com o motivo: conexão aérea com SP, vetor presente, sazonalidade, cobertura vacinal.
6. **Destaques**: os 3 itens mais importantes do dia (nível r = exige ação, a = atenção, i = informativo).
7. **Gravar** `data/boletim.json` (formato do exemplo no repositório) e guardar cópia em `data/arquivo/AAAA-MM-DD.json`. Commit e push na branch `main`: o GitHub Pages atualiza sozinho.
8. **Gerar o e-mail**: `BOLETIM_TOKEN=<token> python3 -I email/gerar_email.py data/boletim.json config.json /tmp/email.html`.
9. **Enviar** pelo Gmail para os destinatários, assunto `Boletim Infecto · <dia da semana, DD/MM>`, corpo HTML de `/tmp/email.html` (texto alternativo em `/tmp/email.txt`).
10. Se algum passo falhar, enviar ao Lucas um e-mail curto dizendo qual fonte ou passo falhou, em vez de um boletim incompleto sem aviso.
