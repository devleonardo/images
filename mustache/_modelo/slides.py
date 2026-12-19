import json, os
OUT='/home/user/work/html'; os.makedirs(OUT,exist_ok=True)
LOGO='<div class="logo"><svg viewBox="0 0 40 16"><path d="M20 5.5C17.5 2.5 13 2 9.5 4.2 7 5.8 5 8.5 2.5 8.2 1.3 8 .6 7 .8 6 0 8.8 1.6 12 5.2 12.6c4.3.7 8.3-1.1 11.3-3 1.5-1 2.7-1.6 3.5-1.6s2 .6 3.5 1.6c3 1.9 7 3.7 11.3 3 3.6-.6 5.2-3.8 4.4-6.6.2 1-.5 2-1.7 2.2-2.5.3-4.5-2.4-7-4C27 2 22.5 2.5 20 5.5Z"/></svg>mustache</div>'
def page(name,kind,inner):
    html=f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="/home/user/work/gen/base.css"></head><body><div class="page {kind}">{inner}</div></body></html>'
    open(f'{OUT}/{name}.html','w').write(html)
jobs=[]
# ---------- Carrossel: 5 mensagens ----------
N=7
def feed(i,inner,glow=False):
    page(f'msg-{i}','feed',LOGO+f'<div class="count">{i}/{N}</div>'+('<div class="glow"></div>' if glow else '')+inner)
    jobs.append([f'msg-{i}',1080,1350])
feed(1,'''<div style="margin-top:250px"><h1 class="big">5 mensagens para mandar aos clientes <span class="acc">antes do Ano-Novo.</span></h1>
<p class="body" style="margin-top:44px;max-width:780px">Prontas para copiar no WhatsApp. É só trocar o que está em verde.</p></div>
<div class="foot"><span class="chip"><svg width="26" height="30" viewBox="0 0 24 24" fill="none" stroke="#34d399" stroke-width="2.4"><path d="M6 3h12v18l-6-4-6 4z"/></svg>Salve para usar esta semana</span><span class="acc" style="font-weight:600">arraste →</span></div>''')
msgs=[
 ('01','A agenda especial','Abriu horário extra? Avise antes que o cliente procure outro lugar.',
  'Fala, <span class="v">[nome]</span>. Dezembro aqui tá corrido, então abri horários extras de <span class="v">26 a 31</span>, das <span class="v">8h às 21h</span>. Garante o seu pelo link: <span class="v">[link da agenda]</span>'),
 ('02','O aviso de folga','Quem sabe que você fecha no dia 25 marca antes.',
  'Oi, <span class="v">[nome]</span>. A barbearia fecha nos dias <span class="v">25 e 1º</span>. Quer deixar o corte da virada marcado? Os horários livres estão aqui: <span class="v">[link da agenda]</span>'),
 ('03','O cliente sumido','Fim de ano é a melhor hora para chamar quem não volta faz tempo.',
  'E aí, <span class="v">[nome]</span>, quanto tempo. Seu último corte foi em <span class="v">[mês]</span>. Bora ficar na régua pra virada? Separei uns horários pra você: <span class="v">[link da agenda]</span>'),
 ('04','O plano de janeiro','Cliente de plano volta todo mês. Janeiro é o mês certo para começar.',
  '<span class="v">[nome]</span>, em janeiro começa o nosso plano mensal: <span class="v">2 cortes + 2 barbas</span> por <span class="v">R$ [valor]</span>. Quem fechar até dia 31 garante esse preço. Quer que eu te explique?'),
 ('05','O obrigado','Não vende nada. E é a que o cliente mais lembra.',
  '<span class="v">[nome]</span>, obrigado por cortar com a gente em 2026. Que 2027 venha com saúde e muito corte bom. Até a próxima, tamo junto.'),
]
for k,(num,title,why,text) in enumerate(msgs):
    feed(k+2,f'''<div style="margin-top:190px"><div class="kicker">{num}</div>
<h1 class="mid" style="margin-top:22px">{title}</h1>
<p class="body" style="margin-top:28px;max-width:860px">{why}</p>
<div class="msg" style="margin-top:56px">{text}</div></div>
<div class="foot"><span style="color:var(--subtle);font-family:Plex;font-size:26px">copie e troque o que está em verde</span><span class="acc" style="font-weight:600">→</span></div>''')
feed(7,'''<div style="margin-top:210px"><h1 class="big">O link da agenda <span class="acc">faz o resto.</span></h1>
<p class="body" style="margin-top:44px;max-width:840px">No Mustache, o cliente abre o link, vê os horários livres e marca sozinho. Recebe lembrete no dia e 1 hora antes, e pode pagar no Pix na hora de agendar.</p>
<div style="margin-top:64px"><span class="btn">Teste grátis por 30 dias</span></div>
<p style="margin-top:30px;font-family:Plex;font-size:28px;color:var(--subtle)">mustache.app.br · link na bio</p></div>''',glow=True)
# ---------- Stories ----------
def story(n,inner):
    page(f'story-{n:02d}','story','<div class="glow"></div>'+LOGO+inner)
    jobs.append([f'story-{n:02d}',1080,1920])
S=[
 ('A semana mais cheia <span class="acc">do ano começou.</span>','Até o Natal, cada "tem horário?" no WhatsApp é um corte parado. Com agenda online, o cliente vê o horário livre e marca sozinho, 24 horas por dia.',None),
 ('Sábado antes do Natal. <span class="acc">Casa cheia.</span>','Bom trabalho hoje, barbeiro. Que a cadeira não esfrie e o café não acabe.',None),
 ('Vai fechar no dia 25 <span class="acc">e no dia 1º?</span>','No Mustache, cadastre a folga em <b>Horários e folgas</b> e o dia some da agenda online. Vai parar tudo? <b>Configurações › Regras de agendamento › Pausar agendamentos online.</b>',None),
 ('Domingo de folga? <span class="acc">A agenda trabalha.</span>','Enquanto você descansa, o cliente escolhe o horário da semana do Natal sozinho. Amanhã você só confere quem vem.',None),
 ('Comece 2027 com a agenda <span class="acc">no automático.</span>','Sua barbearia com página própria, agenda online e lembrete automático, pronta em 20 minutos. Os primeiros 30 dias são grátis.','Teste grátis · link na bio'),
 ('Hoje às 19h30 <span class="acc">no feed.</span>','<b>5 mensagens para mandar aos clientes antes do Ano-Novo</b>, prontas para copiar no WhatsApp. Ativa as notificações para não perder.',None),
 ('Cliente que pagou <span class="acc">não falta.</span>','Na semana do Natal, horário vazio dói em dobro. Com o Pix antecipado do Mustache, o horário só confirma quando o pagamento cai. Cancelou no prazo, o valor volta sozinho.',None),
 ('Já mandou as mensagens <span class="acc">de fim de ano?</span>','O post de ontem tem 5 prontas para copiar: agenda especial, folga, cliente sumido, plano de janeiro e o obrigado. Tá no feed.','Ver no feed'),
 ('Véspera de Natal. <span class="acc">Último corte do ano</span> para muita gente.','Bom trabalho hoje. Vai fechar amanhã? Confere se a folga do dia 25 está cadastrada, para ninguém marcar sem querer.',None),
 ('Feliz <span class="acc">Natal.</span>','Para cada barbeiro, dono e cliente que fez parte do primeiro ano do Mustache: obrigado. Bom descanso hoje.',None),
]
for n,(t,b,cta) in enumerate(S,1):
    story(n,f'''<h1 class="{'big' if len(t)<70 else 'mid'}" >{t}</h1>
<p class="body" style="margin-top:44px;font-size:42px">{b}</p>'''+(f'<div style="margin-top:64px"><span class="btn">{cta}</span></div>' if cta else ''))
json.dump(jobs,open('/home/user/work/html/jobs.json','w'))
print(len(jobs))
