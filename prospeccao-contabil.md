# PROSPECÇÃO CONTÁBIL — BRIEFING PARA CLAUDE CODE

> Leia este arquivo inteiro antes de agir. Ele é a fonte única de verdade do projeto.
> Atualize as seções "Status" e "Registro de contatos" ao fim de cada sessão.

---

## 0. Resumo em 5 linhas

- **Quem:** Vinicius Santos, desenvolvedor (Python, JS, React, SQL, Excel, automação, dashboards, IA aplicada).
- **Meta:** **4 vendas da Oferta A (R$ 250) = R$ 1.000 recebidos via Pix até quinta, 24/12/2026.** (25/12 é feriado; tratar 24/12 como prazo final.)
- **Público:** escritórios de contabilidade pequenos/médios em **BA, PE e CE**, com dono/sócio acessível.
- **Seu papel (Claude Code):** pesquisar cada escritório, confirmar contato, identificar a área de atuação, criar um **gancho** personalizado e **redigir** a mensagem. **Quem envia é o Vinicius, manualmente, uma a uma.**
- **Regra de ouro:** nunca inventar dado. Se não achou, escreva "não encontrado".

---

## 1. A ideia (fluxo de trabalho por escritório)

Para cada escritório da base (seção 7), em ordem de prioridade:

1. **Google Maps** → buscar "`<nome> contabilidade <cidade>`".
   - Anotar: nome exato da ficha, endereço, telefone, site, nota/nº de avaliações, se está "fechado permanentemente".
   - Navegação manual, um escritório por vez. **Não** fazer scraping em massa do Maps.
2. **Site oficial** (se houver) → página de serviços, "sobre", contato.
   - Anotar: e-mail corporativo, WhatsApp comercial, serviços, segmentos atendidos, nome de sócio **somente se publicado profissionalmente**.
3. **CNPJ** (cnpja.com, cnpj.biz, consulta Receita) → confirmar que está **Ativa**, cidade, porte (ME/EPP/Demais), data de abertura.
4. **Instagram / LinkedIn da empresa** → últimos posts: do que falam? (Reforma Tributária, IR, BPO, abertura de empresa, nicho médico, etc.)
5. **Descobrir a área** do escritório (ver tabela de ganchos, seção 4).
6. **Criar o gancho**: 1 frase que prove que pesquisamos, baseada em fato verificável + URL.
7. **Redigir a mensagem** (WhatsApp ou e-mail) usando o roteiro da seção 5.
8. **Registrar** tudo na seção 8 (ou em `contatos.csv`) com status e URLs de evidência.
9. **Duplicidades:** se dois registros levam ao mesmo CNPJ/telefone/site → marcar DUPLICADO, manter um só.

### Classificação de verificação
- **VERIFICADO:** empresa ativa + contato confirmado em fonte oficial (site, ficha Maps, perfil oficial).
- **PARCIALMENTE VERIFICADO:** empresa existe, contato pendente ou divergente.
- **NÃO VERIFICADO:** não foi possível confirmar.
- **DUPLICADO:** mesma empresa de outro registro.

### Pontuação rápida (0–100) para priorizar
| Critério | Pontos |
|---|---|
| Porte pequeno, dono acessível | 20 |
| Sinais de rotina manual / muitos clientes pequenos (MEI, Simples) | 20 |
| Oportunidade de planilha (BPO, folha, carteira grande) | 15 |
| Processos complexos (vários serviços, nichos) | 15 |
| WhatsApp/e-mail direto confirmado | 15 |
| Capacidade de pagar (site profissional, tempo de mercado, equipe) | 15 |

**Ausência de informação ≠ evidência de necessidade.** Na dúvida, pontue baixo.

---

## 2. Ofertas

| Oferta | Preço | Uso agora |
|---|---|---|
| **A — Organização de planilhas** | R$ 250 | **OFERTA PRINCIPAL até 24/12** |
| B — Dashboard gerencial | R$ 350 | Upsell após A |
| C — Automação de processos | R$ 497 | Só depois de diagnóstico |
| D — Desenvolvimento web | R$ 497 | Só se o cliente pedir site |

**Por que A:** entrega em 48h, preço fácil de aprovar, revela necessidades reais para vender B/C depois.

**Combinações para a meta:** 4×A = R$ 1.000 · 3×A + 1×B = R$ 1.100.

### Escopo mínimo da Oferta A
- Até 1 planilha / 3 abas
- Padronização (nomes, CNPJ, datas, valores)
- Remoção de duplicidades
- Listas suspensas e validações
- Fórmulas dos cálculos principais
- Aba de resumo
- Vídeo curto explicando o uso
- **Prazo:** 48h após receber o arquivo
- **Pagamento:** 50% Pix no início + 50% na entrega
- **Fora do escopo:** automação, integração, dashboard (viram B/C)
- **Confidencialidade:** termo simples; preferir dados fictícios ou anonimizados

---

## 3. Regras (não negociáveis)

1. Não inventar telefone, e-mail, sócio, serviço ou problema.
2. Toda informação importante precisa de **URL de evidência**.
3. Não afirmar que o escritório tem um problema; **perguntar**.
4. **Não enviar mensagens.** Claude Code só pesquisa e redige; Vinicius revisa e envia.
5. Nada de envio em massa. Uma mensagem por vez, personalizada.
6. Usar só contatos comerciais publicados pela empresa (não celular pessoal de funcionário encontrado por acaso).
7. Recusa ou "não me contate" = parar e marcar **NÃO CONTATAR**.
8. Não prometer resultados (horas economizadas, zero erros) antes de ver a planilha.
9. Não repetir a mesma mensagem para escritórios diferentes: o gancho muda sempre.
10. Trabalhar em lotes de 10 e atualizar este arquivo ao fim de cada lote.

---

## 4. Tabela de ganchos (área → gancho → pergunta)

Use **somente** se a área for confirmada na pesquisa.

| Se o escritório... | Gancho (exemplo) | Pergunta de diagnóstico |
|---|---|---|
| Faz **BPO financeiro** | "Vi que vocês oferecem BPO financeiro…" | "As conciliações e contas a pagar dos clientes passam por planilha antes de ir pro sistema?" |
| Atende muitos **MEI / Simples** | "Vi que o foco de vocês é MEI e Simples…" | "Como vocês controlam quem já mandou documento no mês e quem está pendente?" |
| Tem **departamento pessoal / folha** | "Vi que vocês cuidam de DP…" | "Férias, admissões e eventos de folha ficam controlados em planilha?" |
| Atende **nicho** (saúde, médicos, e-commerce, condomínios) | "Vi que vocês são especializados em [nicho]…" | "Os clientes desse nicho mandam dados em formatos diferentes que vocês precisam padronizar?" |
| Fala de **Reforma Tributária** nos posts | "Vi o conteúdo de vocês sobre Reforma Tributária…" | "Vocês já estão levantando quais clientes serão mais impactados? Isso está em planilha?" |
| Faz **abertura/legalização** de empresas | "Vi que abertura de empresas é forte aí…" | "Como vocês acompanham o andamento de cada processo (Junta, Prefeitura, alvarás)?" |
| Escritório **antigo/tradicional** (20+ anos) | "Vi que vocês estão há [X] anos no mercado…" | "Tem algum controle antigo que todo mundo usa, mas só uma pessoa entende?" |
| **Cresceu** recentemente (vagas abertas, nova sede) | "Vi que vocês estão contratando / mudaram de sede…" | "Com a equipe crescendo, os controles internos acompanharam?" |
| Site **desatualizado** ou sem site | **Não usar como gancho** (soa como crítica). Só mencionar se o cliente perguntar sobre site → Oferta D. | — |

---

## 5. Roteiro comercial

### 5.1 Primeiro contato — WhatsApp
```
Olá, bom dia! Sou o Vinicius, desenvolvedor focado em organização de dados
para escritórios contábeis. Vi que vocês [GANCHO].
Uma pergunta rápida: hoje vocês controlam alguma rotina (clientes, pendências,
prazos, honorários) em planilha que dá mais trabalho do que deveria?
```

### 5.2 Primeiro contato — E-mail
```
Assunto: Pergunta rápida sobre os controles do [ESCRITÓRIO]

Olá, [NOME se público / equipe do ESCRITÓRIO],

Sou o Vinicius, desenvolvedor e estudante de Engenharia de Software. Trabalho
organizando planilhas e bases de dados de escritórios contábeis: padronização,
remoção de duplicidades, fórmulas e validações.

Vi que vocês [GANCHO]. Por isso queria entender: existe hoje algum controle em
planilha (carteira de clientes, pendências de documentos, honorários, prazos)
que costuma gerar retrabalho ou conferência manual?

Se existir, faço um diagnóstico rápido e gratuito e, se fizer sentido, organizo
em até 48 horas a partir de R$ 250.

Abraço,
Vinicius · [WHATSAPP] · [PORTFÓLIO]
```

**Versão neutra (sem gancho verificável):** troque "Vi que vocês…" por "Trabalho com escritórios de pequeno porte e costumo encontrar os mesmos gargalos em planilhas de controle."

### 5.3 Perguntas de diagnóstico (2 ou 3 por conversa)
- Qual planilha vocês abrem todo dia e mais têm medo de que dê errado?
- Quanto tempo por semana alguém gasta conferindo ou corrigindo essa planilha?
- Já perderam um prazo ou cobraram errado por dado desatualizado?
- A mesma informação é digitada em mais de um lugar?
- Quando alguém sai de férias, os outros entendem a planilha?
- Como vocês sabem quais clientes estão com documentos pendentes?

### 5.4 Respostas por cenário

**Positiva:**
> Ótimo. Para eu não chutar nada: consegue me mostrar como ela está hoje? Pode ser print ou cópia com dados de clientes apagados ou trocados. Em até 24h te digo o que eu faria, prazo e valor exato.

**Desinteresse:**
> Sem problema, obrigado pelo retorno! Se surgir alguma planilha dando trabalho, é só chamar.
→ Marcar NÃO CONTATAR. Encerrar.

**"Quanto custa?":**
> Uma organização típica (padronizar, tirar duplicidades, validações e resumo) fica a partir de R$ 250, entregue em até 48h. Te passo valor fechado depois de ver a planilha.

**"Já temos sistema":**
> Não é para substituir. Tem algo que ainda sai do sistema para o Excel, como relatório, conferência ou controle paralelo? Normalmente é aí que está o retrabalho.

**"Não temos problema":**
> Que bom! Só por curiosidade: qual controle vocês ainda fazem manualmente, mesmo funcionando? Às vezes não é problema, só tempo recuperável.
→ Se continuar "nenhum", agradecer e encerrar.

**"Manda apresentação":**
> Mando sim. Qual rotina interessa mais: carteira de clientes, pendências, honorários ou prazos? Aí te mostro um exemplo parecido.
→ PDF de 1 página com antes/depois anonimizado.

**"Quero orçamento":**
> Preciso de 3 coisas: (1) a planilha ou modelo com dados fictícios, (2) o que mais incomoda, (3) quem usa no dia a dia. Devolvo hoje com escopo, prazo e valor.

**Não respondeu:**
- +1 dia útil: "Oi, [nome], conseguiu ver minha mensagem? Se não for prioridade agora, sem problema."
- +2 dias úteis: última tentativa com algo útil (dica curta de validação de dados). Depois, parar.
- **Nesta semana:** compressão — follow-up no mesmo dia à tarde ou no dia seguinte de manhã.

**Interessado, mas não fecha:**
> Para facilitar: começo só pela parte que mais incomoda, 50% Pix no início e 50% na entrega, depois de validar. Se não ficar como combinado, ajusto sem custo. Consegue fechar até quarta para eu entregar antes do Natal?

---

## 6. Plano da semana (meta: 4 vendas)

**Funil necessário (estimativa conservadora para semana de Natal):**
~40 contatos qualificados → ~10 respostas → ~6 conversas → ~5 orçamentos → **4 fechamentos**.

| Dia | Foco | Metas |
|---|---|---|
| **Seg 21/12** | Pesquisar os 20 de maior potencial + redigir mensagens | 15–20 contatos enviados à tarde (14h–16h) |
| **Ter 22/12** | Pesquisar restante + enviar + follow-up de segunda | +20 contatos · 3+ conversas · 2 orçamentos |
| **Qua 23/12** | Fechar + começar entregas (receber 50%) | 2–3 fechamentos · iniciar entregas |
| **Qui 24/12** | Último fechamento até 12h + entregas + receber saldos | 4 vendas · R$ 1.000 recebidos |

**Horários de contato:** 9h–11h e 14h–16h (BA, PE e CE = mesmo fuso de Brasília). Evitar 24/12 à tarde.

**Capacidade:** cada entrega A ≈ 3–5h. Com 4–6h/dia, no máximo **2 entregas por dia** a partir de quarta. Se fechar mais de 4, combinar entrega para 26–28/12.

### Indicadores diários
| Indicador | Meta diária |
|---|---|
| Escritórios pesquisados | 15–20 |
| Mensagens enviadas | 15–20 |
| Respostas | 3–5 |
| Conversas de diagnóstico | 2–3 |
| Orçamentos enviados | 1–2 |
| Vendas fechadas | acumular 4 até 24/12 |
| R$ recebido (Pix) | acumular R$ 1.000 |

---

## 7. Base de contatos (50 registros — NENHUM verificado ainda)

> Telefones/e-mails abaixo vieram de um levantamento antigo. **Tratar todos como não confiáveis até confirmar.**

### Bahia
| ID | Escritório | Cidade | Telefone (base) | E-mail (base) | Status |
|---|---|---|---|---|---|
| 1 | Melos Escritório Contábil | Salvador | (71) 99997-9615 | comercial@melosescritoriocontabil.com.br | NÃO VERIFICADO (busca sem resultado) |
| 2 | Contty Contabilidade | Salvador | (71) 98822-1010 | contato@contty.com.br | NÃO VERIFICADO (busca sem resultado) |
| 3 | Publoffice Assessoria | Salvador | (71) 99380-5830 | contato@publoffice.com.br | NÃO VERIFICADO (busca sem resultado) |
| 4 | Escrita Digital | Salvador | (71) 99965-9504 | — | NÃO VERIFICADO (busca sem resultado) |
| 5 | NWK Contabilidade | Salvador | (71) 99977-9514 | contato@nwkcontabilidade.com.br | NÃO VERIFICADO — checar se é "NTW Contabilidade" (diretório Conta Azul) |
| 6 | PH Contabilidade | Salvador | (71) 3389-3207 | contato@phcontabilidade.com | NÃO VERIFICADO (busca sem resultado) |
| 7 | Consil Soluções em Contabilidade | Salvador | (71) 99102-2576 | — | NÃO VERIFICADO (ConsulFis é outra empresa) |
| 8 | Prisma Contabilidade | Feira de Santana | (75) 98117-4699 | prismacontabil0@gmail.com | NÃO VERIFICADO (busca sem resultado) |
| 9 | Horizontes Contábil | Feira de Santana | (75) 99286-4769 | atendimento@horizontescontabil.com.br | NÃO VERIFICADO (busca sem resultado) |
| 10 | SAM Contábil | Feira de Santana | (75) 3603-8530 | atendimento@samcontabil.com.br | NÃO VERIFICADO — candidata "Sam Assessoria Contábil LTDA" (Conta Azul) |
| 11 | FR Contabilidade | Feira de Santana | (75) 98148-2596 | — | PARCIAL — existe (parceira Conta Azul, foco PMEs); contato pendente |
| 12 | Castelo Branco Contabilidade | Feira de Santana | (75) 3199-0707 | — | PENDENTE |
| 13 | Vereda Contabilidade Consultiva | Feira de Santana | (75) 99841-1105 | — | PENDENTE |
| 14 | Contas Contabilidade | Feira de Santana | (75) 3199-2999 | — | PENDENTE — possível "Contas Serviços Contábeis" (30 anos, Conta Azul) |

### Pernambuco
| ID | Escritório | Cidade | Telefone (base) | E-mail (base) | Status |
|---|---|---|---|---|---|
| 15 | ATIVA Gestão Contábil | Recife | (81) 99695-3388 | contato@ativagestaocontabil.com.br | PENDENTE |
| 16 | Calado Assessoria Contábil | Recife | (81) 99539-8556 | izidio@calado.cnt.br | PENDENTE |
| 17 | Office Assessoria Contábil | Recife | (81) 99952-1204 | office@officecontabilpe.com.br | PENDENTE |
| 18 | Emecinco Contabilidade | Recife | (81) 99817-9848 | — | PENDENTE |
| 19 | Correria Serviços Contábeis | Recife | (81) 98466-6957 | — | PENDENTE |
| 20 | Diretriz Contabilidade | Recife | (81) 3097-4549 | — | PENDENTE |
| 21 | Monte Contabilidade | Recife | (81) 3033-0571 | — | PENDENTE |
| 22 | 4Hands Auditoria & Consultoria | Recife | — | contato@4handsgroup.com.br | PENDENTE |
| 23 | A R de Macedo Serviços Contábeis | Recife | — | sac@agmconsultoria.com | PENDENTE (domínio não bate com o nome) |
| 24 | A. P. Albuquerque Assessoria Contábil | Recife | — | ap@apassessoriacontabil.com.br | PENDENTE |
| 25 | A/C Assessoria Empresarial | Recife | — | financeiro@acertocontabilidade.com.br | PENDENTE (domínio não bate com o nome) |
| 26 | Absoluta Contabilidade | Recife | — | jorge@absolutacontabilidade.com.br | PENDENTE |
| 27 | AC Consult Gestão em Contabilidade | Recife | — | financeiro@acconsultcontadores.com.br | PENDENTE |
| 28 | ACENE Contabilidade | Recife | — | financeiro@acenecontabilidade.com.br | PENDENTE |
| 29 | Agenda Empresarial | Recife | — | fcesar@agenda.com.br | PENDENTE |
| 30 | AGIR Assessoria Empresarial | Recife | — | agir@agir.cnt.br | PENDENTE |
| 31 | AJSF Consultoria Contábil | Recife | — | Ailtonjsfilho@gmail.com | PENDENTE (e-mail pessoal — só usar se publicado como comercial) |
| 32 | ALEC Contábil | Recife | — | adelvanialec@alec.com.br | PENDENTE |
| 33 | AMO Consultoria Contábil | Recife | — | amoconsultoriacontabil@gmail.com | PENDENTE |
| 34 | AMP Consultoria Contábil | Recife | — | financeiro@dataconte.com.br | PENDENTE (domínio não bate com o nome) |
| 35 | Aquino e Vasconcelos | Caruaru | — | rodrigo@avbr.net | PENDENTE |
| 36 | Aragão Negócios Empresariais | Santa Cruz do Capibaribe | — | sac@aragaoeassociados.com.br | PENDENTE |
| 37 | Asconcil Gestão Contábil | Olinda | — | jacintia@asconcil.com.br | PENDENTE |
| 38 | Assconta Assessoria Contábil e Fiscal | Recife | — | secretariagq@assconta.com.br | PENDENTE |

### Ceará
| ID | Escritório | Cidade | Telefone (base) | E-mail (base) | Status |
|---|---|---|---|---|---|
| 39 | Formma Contábil | Fortaleza | (85) 3486-0070 | comercial@formmacontabil.com.br | PENDENTE |
| 40 | Contarf Contabilidade | Fortaleza | (85) 98849-3368 | contato@contarfcontabilidade.com.br | PENDENTE |
| 41 | CONPLUS Contabilidade | Fortaleza | (85) 98802-6541 | atendimento@conpluscontabilidade.com.br | PENDENTE |
| 42 | LS Gestão Contábil | Fortaleza | (85) 99602-1384 | lsgestaocontabil.contato@gmail.com | PENDENTE |
| 43 | Leitte Contabilidade | Juazeiro do Norte | (88) 99921-6131 | — | PENDENTE |
| 44 | Monteiro & Albuquerque | Fortaleza | (85) 98956-1601 | integracao@monteiroealbuquerque.com.br | PENDENTE |
| 45 | Conmax | Fortaleza | (85) 3388-8000 | contato@conmax.com.br | PENDENTE (checar porte — pode ser grande) |
| 46 | Betel Contabilidade | Fortaleza | (85) 3223-2272 | samia@betelcontabilidade.com.br | PENDENTE |
| 47 | P&P Contabilidade | Fortaleza | (85) 3477-2977 | — | PENDENTE |
| 48 | Lift Contabilidade | Fortaleza | (85) 3063-3607 | — | PENDENTE |
| 49 | Mathias Contabilidade | Fortaleza | (85) 99910-3635 | — | PENDENTE |
| 50 | Controlpax Contabilidade | Fortaleza | (85) 3036-6246 | — | PENDENTE |

### Candidatos novos (encontrados no diretório Conta Azul, Feira de Santana)
- Compliance Assessoria Contábil — sem contato verificado
- Geficon Contabilidade SS LTDA — sem contato verificado
- Turin Contabilidade e Consultoria Empresarial — sem contato verificado

Fonte: https://contaazul.com/encontre-contador/lista/BA/feira-de-santana/

---

## 8. Registro de contatos (preencher)

Formato sugerido (também pode virar `contatos.csv`):

| ID | Escritório | Status verificação | Telefone confirmado | E-mail confirmado | Site | Área/nicho | Gancho | Fonte (URL) | Nota | Canal | Data envio | Resposta | Próximo passo | Valor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | |

**Status comerciais:** A PESQUISAR → PRONTO P/ ENVIO → ENVIADO → FOLLOW-UP 1 → FOLLOW-UP 2 → CONVERSA → ORÇAMENTO → FECHADO (50% pago) → ENTREGUE (100% pago) · ou NÃO CONTATAR / SEM RESPOSTA.

---

## 9. Status atual

- **21/12, manhã:** lote 1 (IDs 1–10) pesquisado só por busca web, nenhum confirmado.
- **21/12, sessão 2:** IDs 1–10 conferidos no Google Maps (+ site de Melos). Todos existem e têm ficha; telefones da base confirmados em 1, 2, 6, 7, 8, 10; divergentes em 3, 4, 5, 9 (ver `contatos.csv`). CNPJ consultado (via cnpj.biz/Serasa): 1, 2, 4, 9, 10 ativos; **7 (Consil) INAPTA → não contatar**. Instagram/LinkedIn não vistos. Top 5 e mensagens em `mensagens-lote1.md`. Próximo: enviar top 5 e pesquisar lote 2 (IDs 11–20).
- **21/12, sessão 2 (lote 2, IDs 11–20):** pesquisados no Maps; CNPJ ativo em 11, 12, 14 (13, 19, 20 pendentes). Top 5 em `mensagens-lote2.md`. 15–18 com telefone divergente/baixa atividade. Próximo: lote 3 (IDs 21–30).
- **21/12, sessão 2 (lote 3, IDs 21–30):** Maps feito; CNPJ ativo em 21, 22, 30. ID 24 fechado (descartado); 23 e 25 não confirmados (pular). Poucos ganchos neste lote. Ver `mensagens-lote3.md`. Próximo: lote 4 (IDs 31–40) ou enviar os 15 já prontos.
- **21/12, lotes 4–5 (IDs 31–50) + 3 candidatos:** pesquisados no Maps; CNPJ conferido nos principais. **Base completa em `contatos-whatsapp.md` / `enviar.html` (45 contatos prontos, gerados por `gerar.py` a partir de `dados_envio.json`)**: 16 com gancho (A), 16 neutros (B), 12 a revisar (C), 1 aguardar (Conmax, recesso até 04/01). Descartados: 7 (Consil inapta), 23, 24, 25, 29, 31, 34. NADA enviado ainda.
- **Vendas fechadas:** 0 / 4
- **Recebido:** R$ 0 / R$ 1.000

## 10. Instrução de saída para cada sessão

Ao terminar um lote, entregar ao Vinicius:
1. Tabela atualizada (seção 8) com URLs de evidência.
2. Top 5 escritórios por pontuação, com a mensagem pronta para copiar e enviar.
3. Lista do que ficou pendente de confirmação.
