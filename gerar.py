import re, json, html, urllib.parse
GREET="Olá, tudo bem? Sou o Vinicius, desenvolvedor focado em organização de dados para escritórios contábeis."
NEUTRAL=[
"Trabalho com escritórios de pequeno porte e costumo encontrar os mesmos gargalos em planilhas de controle. Uma pergunta rápida: hoje vocês controlam alguma rotina (clientes, pendências, prazos, honorários) em planilha que dá mais trabalho do que deveria?",
"Ajudo escritórios a padronizar e organizar planilhas (duplicidades, fórmulas, validações). Queria entender: como vocês sabem hoje quais clientes estão com documentos pendentes no mês?",
"Faço organização de planilhas e bases de dados para escritórios contábeis. Uma pergunta rápida: existe alguma planilha que vocês abrem todo dia e que dá trabalho para manter?",
"Trabalho com padronização de dados e planilhas para contabilidades. Curiosidade: a mesma informação de um cliente costuma ser digitada em mais de um lugar aí no escritório?",
]
# (id, nome, cidade, fone, tier, hook, pergunta, nota)
A,B,C,W="A","B","C","W"
D=[
(14,"Contas Contabilidade","Feira de Santana-BA","(75) 3199-2999",A,"Vi o post de vocês (03/12) sobre o fim do regime de caixa no Simples em 2027.","Vocês já estão levantando quais clientes serão mais impactados? Isso está em planilha?","CNPJ ativo (aberto 2001). Fixo com WhatsApp linkado no Maps."),
(48,"Lift Contabilidade","Fortaleza-CE","(85) 3063-3607",A,"Vi o conteúdo de vocês sobre o que muda para MEI, nanoempreendedor e Simples Nacional em 2027.","Como vocês acompanham, cliente a cliente, quem precisa ser avisado dessas mudanças? Fica em planilha?","CNPJ ativo EPP. 516 avaliações = carteira grande. WhatsApp linkado no Maps."),
(50,"Controlpax Contabilidade","Fortaleza-CE","(85) 3036-6246",A,"Vi o artigo de vocês (14/12) sobre o salário mínimo de 2027 e o impacto na folha.","Vocês já estão levantando o impacto nos clientes que têm folha? Isso fica em planilha?","CNPJ ativo. 315 avaliações. Confirme se o fixo tem WhatsApp."),
(40,"Contarf Contabilidade","Fortaleza-CE","(85) 98849-3368",A,"Vi que a Contarf tem 28 anos de experiência e atende mais de 260 clientes em vários estados.","Com uma carteira desse tamanho, como vocês controlam as pendências de documentos e prazos de cada cliente? Passa por planilha?","CNPJ ativo. Celular."),
(12,"Castelo Branco Contabilidade","Feira de Santana-BA","(75) 3199-0707",A,"Vi o conteúdo de vocês sobre precificação e os tributos que ficam fora da conta.","Hoje vocês controlam alguma rotina (clientes, pendências, prazos, honorários) em planilha que dá mais trabalho do que deveria?","CNPJ ativo EPP (porte maior). WhatsApp linkado no Maps."),
(11,"FR Contabilidade","Feira de Santana-BA","(75) 98148-2596",A,"Vi o conteúdo de vocês sobre o sublimite de R$ 3,6 milhões do Simples.","Vocês acompanham quais clientes estão perto desse limite? Isso fica em planilha?","CNPJ ativo. Celular. 308 avaliações."),
(2,"Contty (Grupo Contty)","Salvador-BA","(71) 98822-1010",A,"Vi o conteúdo de vocês sobre planejamento 2027 e indicadores como fluxo de caixa e margem.","Hoje vocês controlam alguma rotina (clientes, pendências, prazos, honorários) em planilha que dá mais trabalho do que deveria?","CNPJ ativo. Celular. Porte maior (140 avaliações)."),
(10,"SAM Assessoria Contábil","Feira de Santana-BA","(75) 3603-8530",A,"Vi que a SAM trabalha com contabilidade consultiva, inclusive atendendo clientes de outros estados.","Nessa rotina consultiva, existe alguma planilha de controle (carteira, pendências, honorários) que dá mais trabalho do que deveria?","CNPJ ativo. Fixo: confirme WhatsApp (ou e-mail atendimento@samcontabil.com.br, vindo da base)."),
(20,"Diretriz Contabilidade","Recife-PE","(81) 3097-4549",A,"Vi o post de vocês (07/12) sobre CNPJ técnico e SCP.","Nos casos que exigem cadastros específicos, como vocês acompanham o andamento de cada um? Passa por planilha?","CNPJ existe; situação não lida. WhatsApp linkado no Maps."),
(4,"Escrita Digital Contabilidade","Salvador-BA","(71) 3248-9290",A,"Vi o passo a passo que vocês gravaram sobre NFS-e no Emissor Nacional.","Com tantos clientes mudando de emissão, vocês controlam em planilha quem já migrou e quem falta?","CNPJ ativo. Fixo: confirme WhatsApp."),
(1,"Melos Escritório Contábil","Salvador-BA","(71) 99997-9615",A,"Vi que vocês atendem condomínios com auditoria preventiva e também a classe médica.","Os dados que chegam desses clientes vêm em formatos diferentes e precisam ser padronizados em planilha antes de ir para o sistema?","CNPJ ativo. Celular (setor Contabilidade) confirmado no site."),
(22,"4Hands Auditoria & Consultoria","Recife-PE","(81) 98934-7501",A,"Vi que a 4Hands atua com contabilidade e também com gestão condominial.","Os dados que chegam dos condomínios vêm em formatos diferentes e precisam ser padronizados em planilha antes de ir para o sistema?","CNPJ ativo. Celular."),
(30,"Agir Assessoria Empresarial","Recife-PE","(81) 3221-8535",A,"Vi que a Agir está no mercado desde 1996.","Existe algum controle antigo em planilha que todo mundo usa, mas que só uma pessoa entende bem?","CNPJ ativo EPP. Fixo: confirme WhatsApp."),
(32,"Alec Contábil","Recife-PE","(81) 2101-5800",A,"Vi que a Alec está no mercado desde 1992.","Existe algum controle antigo em planilha que todo mundo usa, mas que só uma pessoa entende bem?","CNPJ ativo (aberto em 1992). Fixo: confirme WhatsApp."),
(13,"Vereda Contabilidade Consultiva","Feira de Santana-BA","(75) 99841-1105",A,"Vi o conteúdo de vocês sobre a entrega do ITR 2026.","Com vários clientes e prazos de declaração, vocês controlam o que já foi entregue e o que está pendente em planilha?","CNPJ NÃO conferido. Celular. O post cita também (75) 98845-8212."),
(26,"Absoluta Contabilidade","Recife-PE","(81) 3228-9080",A,"Vi que a Absoluta oferece BPO financeiro.","As conciliações e contas a pagar dos clientes passam por planilha antes de ir para o sistema?","Escritório GRANDE (60+ pessoas): decisão pode ser lenta. CNPJ não conferido. Fixo."),
# B neutras
(9,"Horizontes Contábil","Feira de Santana-BA","(75) 3226-2116",B,None,None,"CNPJ ativo. Fixo. Fecha 12–14h."),
(21,"Monte Contabilidade","Recife-PE","(81) 3033-0571",B,None,None,"CNPJ ativo. Fixo."),
(19,"Correria Serviços Contábeis","Recife-PE","(81) 98466-6957",B,None,None,"452 avaliações = carteira grande. CNPJ não conferido. Celular."),
(35,"Aquino e Vasconcelos Contabilidade","Caruaru-PE","(81) 3701-1828",B,None,None,"CNPJ ativo EPP. 279 avaliações. Fixo."),
(46,"Betel Contabilidade","Fortaleza-CE","(85) 3223-2272",B,None,None,"CNPJ ativo (2007). Fixo."),
(47,"P&P Contabilidade","Fortaleza-CE","(85) 3477-2977",B,None,None,"CNPJ ativo. 233 avaliações. Fixo."),
(49,"Mathias Contabilidade e Finanças","Fortaleza-CE","(85) 99910-3635",B,None,None,"CNPJ ativo EPP. 225 avaliações. Celular."),
(44,"Monteiro & Albuquerque Contabilidade","Fortaleza-CE","(85) 3236-3752",B,None,None,"CNPJ ativo (2009). Fixo (o celular da base não foi confirmado)."),
(39,"Formma Contábil","Fortaleza-CE","(85) 3486-0070",B,None,None,"CNPJ ativo. Fixo. Uma avaliação reclama de contato difícil: tente o horário comercial."),
(18,"Emecinco Contabilidade","Recife-PE","(81) 3231-4708",B,None,None,"CNPJ não conferido. Fixo."),
(27,"AC Consult Contadores","Recife-PE","(81) 98221-3570",B,None,None,"CNPJ não conferido. Celular."),
(5,"NWK Assessoria Contábil","Salvador-BA","(71) 3412-0122",B,None,None,"CNPJ não conferido. Fixo."),
(8,"Prisma Contabilidade","Feira de Santana-BA","(75) 98117-4699",B,None,None,"CNPJ não conferido. Celular. 1 avaliação."),
(42,"LS Gestão Contábil","Fortaleza-CE","(85) 99602-1384",B,None,None,"CNPJ não conferido. Celular. 1 avaliação."),
(43,"Leitte Contabilidade","Juazeiro do Norte-CE","(88) 3511-4087",B,None,None,"CNPJ não conferido. Fixo."),
(33,"Amo Consultoria Contábil","Recife-PE","(81) 99623-1178",B,None,None,"CNPJ não conferido. Celular (wa.me no Maps). 2 avaliações."),
# C revisar
(36,"Aragão Assessoria Contábil (?)","Santa Cruz do Capibaribe-PE","(81) 3731-3991",C,None,None,"IDENTIDADE INCERTA: o nome da base era 'Aragão Negócios Empresariais'. Confirme que é o mesmo escritório."),
(17,"Office Assessoria Contábil (?)","Recife-PE","(81) 98270-6114",C,None,None,"IDENTIDADE INCERTA: existem 2 fichas parecidas. Sem avaliações."),
(37,"Asconcil Gestão Contábil","Olinda-PE","(81) 3492-9744",C,None,None,"Ficha sem avaliações e não reivindicada. CNPJ não conferido."),
(38,"Assconta Assessoria Contábil e Fiscal","Recife-PE","(81) 3972-4964",C,None,None,"Só 2 avaliações de 8 anos atrás: pode estar inativa."),
(41,"Conplus Contabilidade","Fortaleza-CE","(85) 3244-1199",C,None,None,"3 avaliações antigas, nota 3,7. Pouca atividade."),
(16,"Calado Assessoria Contábil","Recife-PE","(81) 3274-1010",C,None,None,"2 avaliações antigas. Pouca atividade."),
(15,"Ativa Gestão Contábil","Recife-PE","(81) 3974-2770",C,None,None,"Telefone da base não confirmado; este é o do Maps. Não confundir com 'Ativa Gestão Imobiliária'."),
(3,"Publoffice (Grupo Publoffice)","Salvador-BA","(71) 3483-4319",C,None,None,"Maps: perito em contabilidade. 1 avaliação de 9 anos atrás."),
(6,"PH Contabilidade","Salvador-BA","(71) 3389-3207",C,None,None,"Avaliações de 4–8 anos atrás. Ficha não reivindicada."),
(28,"Acene Contabilidade","Recife-PE","(81) 2125-0300",C,None,None,"Site não abriu. Avaliações de 3 anos atrás."),
("N1","Compliance Contabilidade","Feira de Santana-BA","(75) 3021-0573",C,None,None,"Candidato novo (diretório Conta Azul). Ficha sem avaliações nem site."),
("N2","Geficon Gestão Financeira e Contabilidade","Feira de Santana-BA","(75) 3022-9928",C,None,None,"Candidato novo. Maps: consultor financeiro (não contabilidade)."),
# W aguardar
(45,"Conmax Contabilidade Empresarial","Fortaleza-CE","(85) 3388-8000",W,None,None,"EM RECESSO de 21/12 a 04/01 (aviso no Maps). Envie a partir de 05/01. Porte pode ser maior."),
]
EXCL=[
(7,"Consil Soluções em Contabilidade","CNPJ INAPTA desde 15/05/2026 (cnpj.biz). Não contatar por ora."),
(23,"A R de Macedo Serviços Contábeis","Ficha não encontrada; vários 'Macedo'. Sem telefone."),
(24,"A. P. Albuquerque Assessoria Contábil","Maps: permanentemente fechado."),
(25,"A/C Assessoria Empresarial","Ficha sem telefone; domínio do e-mail não bate."),
(29,"Agenda Empresarial","Maps: consultoria empresarial (não contabilidade); sem avaliações."),
(31,"AJSF Consultoria Contábil","Não encontrada no Maps (e-mail da base é pessoal gmail)."),
(34,"AMP Consultoria Contábil","Maps não carregou; domínio do e-mail não bate. Não verificado."),
("N3","Turin Contabilidade Consultiva","Maps indica mudança para 'Innovalle Consultoria Financeira'; sem contato."),
]
rows=[];ni=0
for (i,n,c,f,t,h,q,note) in D:
    if h: msg=f"{GREET} {h} Uma pergunta rápida: {q[0].lower()+q[1:]}"
    else:
        msg=f"{GREET} {NEUTRAL[ni%4]}"; ni+=1
    digits="55"+re.sub(r"\D","",f)
    link=f"https://wa.me/{digits}?text="+urllib.parse.quote(msg)
    rows.append(dict(id=str(i),nome=n,cidade=c,fone=f,tier=t,msg=msg,link=link,nota=note,celular=bool(re.search(r"\) 9",f))))
json.dump(rows,open("dados_envio.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# markdown
L=["# Contatos prontos para WhatsApp (copiar e colar)\n",
"Gerado em 21/12/2026. **Nada foi enviado.** Envie uma por vez, 9h–11h ou 14h–16h. Cada mensagem tem ganchos/perguntas diferentes (regra 9). Telefone fixo: confirme se tem WhatsApp antes.\n",
"Versão clicável com botão Copiar: abra `enviar.html` no navegador.\n"]
titles={A:"A — Com gancho verificado (priorize estes)",B:"B — Mensagem neutra (sem gancho verificado)",C:"C — Revisar antes de enviar (identidade/atividade incertas)",W:"Aguardar"}
for t in (A,B,C,W):
    L.append(f"\n## {titles[t]}\n")
    for r in [r for r in rows if r['tier']==t]:
        L.append(f"### {r['nome']} (ID {r['id']}) — {r['cidade']}\n- Telefone: **{r['fone']}** {'(celular)' if r['celular'] else '(fixo — confirmar WhatsApp)'}\n- Abrir no WhatsApp: {r['link']}\n- Obs.: {r['nota']}\n\n```\n{r['msg']}\n```\n")
L.append("\n## Não contatar / descartados\n")
for i,n,m in EXCL: L.append(f"- ID {i} {n}: {m}")
open("contatos-whatsapp.md","w",encoding="utf-8").write("\n".join(L)+"\n")
# html
cards=[]
for t in (A,B,C,W):
    cards.append(f"<h2>{html.escape(titles[t])}</h2>")
    for r in [r for r in rows if r['tier']==t]:
        k=f"s{r['id']}"
        cards.append(f"""<div class="c" id="{k}"><label><input type="checkbox" onchange="mark('{k}',this.checked)"> enviado</label>
<h3>{html.escape(r['nome'])} <small>ID {r['id']} · {html.escape(r['cidade'])}</small></h3>
<div class="f">{html.escape(r['fone'])} {'<span class=cel>celular</span>' if r['celular'] else '<span class=fix>fixo: confirmar WhatsApp</span>'}</div>
<div class="n">{html.escape(r['nota'])}</div>
<textarea readonly rows="5">{html.escape(r['msg'])}</textarea>
<button onclick="cp(this)">Copiar mensagem</button> <a href="{html.escape(r['link'])}" target="_blank" rel="noopener">Abrir WhatsApp com a mensagem</a></div>""")
cards.append("<h2>Não contatar / descartados</h2><ul>"+"".join(f"<li>ID {i} {html.escape(n)}: {html.escape(m)}</li>" for i,n,m in EXCL)+"</ul>")
page=f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prospecção — mensagens WhatsApp</title>
<style>body{{font:15px system-ui,sans-serif;max-width:820px;margin:20px auto;padding:0 12px;color:#222}}h2{{margin-top:32px;border-bottom:2px solid #ddd}}.c{{border:1px solid #ddd;border-radius:8px;padding:10px 14px;margin:12px 0}}.c.done{{opacity:.45}}h3{{margin:4px 0}}small{{color:#777;font-weight:400}}.f{{font-weight:600}}.cel{{color:#0a7d2c;font-weight:400}}.fix{{color:#b45309;font-weight:400}}.n{{color:#666;font-size:13px;margin:4px 0}}textarea{{width:100%;box-sizing:border-box;font:inherit;margin:6px 0}}button{{padding:6px 12px;cursor:pointer}}a{{margin-left:10px}}</style></head><body>
<h1>Prospecção contábil — copiar e colar</h1><p>Nada foi enviado. Envie uma por vez (9h–11h / 14h–16h). Marque "enviado" ao terminar (fica salvo neste navegador).</p>
{''.join(cards)}
<script>function cp(b){{const t=b.parentNode.querySelector('textarea');navigator.clipboard.writeText(t.value).then(()=>{{b.textContent='Copiado!';setTimeout(()=>b.textContent='Copiar mensagem',1500)}})}}
function mark(k,v){{document.getElementById(k).classList.toggle('done',v);localStorage.setItem(k,v?'1':'')}}
document.querySelectorAll('.c').forEach(e=>{{if(localStorage.getItem(e.id)){{e.classList.add('done');e.querySelector('input').checked=true}}}})</script></body></html>"""
open("enviar.html","w",encoding="utf-8").write(page)
print(len(rows),"contatos;",{t:sum(1 for r in rows if r['tier']==t) for t in (A,B,C,W)})
