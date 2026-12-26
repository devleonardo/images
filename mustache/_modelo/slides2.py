import json, os
OUT='/home/user/work/html'; os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT): os.remove(f'{OUT}/{f}')
LOGO='<div class="logo"><svg viewBox="0 0 40 16"><path d="M20 5.5C17.5 2.5 13 2 9.5 4.2 7 5.8 5 8.5 2.5 8.2 1.3 8 .6 7 .8 6 0 8.8 1.6 12 5.2 12.6c4.3.7 8.3-1.1 11.3-3 1.5-1 2.7-1.6 3.5-1.6s2 .6 3.5 1.6c3 1.9 7 3.7 11.3 3 3.6-.6 5.2-3.8 4.4-6.6.2 1-.5 2-1.7 2.2-2.5.3-4.5-2.4-7-4C27 2 22.5 2.5 20 5.5Z"/></svg>mustache</div>'
def page(name,kind,inner):
    open(f'{OUT}/{name}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="/home/user/work/gen/base.css"></head><body><div class="page {kind}">{inner}</div></body></html>')
jobs=[];N=7
def feed(i,inner,glow=False):
    page(f'num-{i}','feed',LOGO+f'<div class="count">{i}/{N}</div>'+('<div class="glow"></div>' if glow else '')+inner); jobs.append([f'num-{i}',1080,1350])
feed(1,'''<div style="margin-top:250px"><h1 class="big">5 números para acompanhar na barbearia <span class="acc">em 2027.</span></h1>
<p class="body" style="margin-top:44px;max-width:800px">Quem mede sabe onde está o dinheiro. E onde ele está escapando.</p></div>
<div class="foot"><span class="chip"><svg width="26" height="30" viewBox="0 0 24 24" fill="none" stroke="#34d399" stroke-width="2.4"><path d="M6 3h12v18l-6-4-6 4z"/></svg>Salve para conferir todo mês</span><span class="acc" style="font-weight:600">arraste →</span></div>''')
M=[('01','Faltas','Quantos clientes marcaram e não apareceram.','faltas ÷ agendamentos do mês','abaixo de 5%'),
   ('02','Ticket médio','Quanto cada cliente deixa, em média, por visita.','faturamento ÷ atendimentos','subir a cada 3 meses'),
   ('03','Retorno','Quantos clientes voltam antes de o corte crescer.','clientes que voltaram em até 45 dias ÷ clientes do mês','mais da metade'),
   ('04','Ocupação','Quanto da sua agenda virou atendimento de verdade.','horas atendidas ÷ horas abertas','70% a 85%'),
   ('05','Receita recorrente','Quanto entra com planos mensais antes do primeiro corte do mês.','pagamentos de planos ÷ faturamento','20% do mês')]
for k,(n,t,d,how,goal) in enumerate(M):
    feed(k+2,f'''<div style="margin-top:170px"><div class="kicker">{n}</div><h1 class="mid" style="margin-top:22px">{t}</h1>
<p class="body" style="margin-top:28px;max-width:860px">{d}</p>
<div class="metric"><div class="row"><span class="lb">como medir</span><span class="vl">{how}</span></div>
<div class="row"><span class="lb">meta</span><span class="goal">{goal}</span></div></div></div>
<div class="foot"><span style="color:var(--subtle);font-family:Plex;font-size:26px">5 números para 2027</span><span class="acc" style="font-weight:600">→</span></div>''')
feed(7,'''<div style="margin-top:210px"><h1 class="big">No Mustache, o Painel <span class="acc">faz a conta.</span></h1>
<p class="body" style="margin-top:44px;max-width:860px">Faturamento, ocupação da agenda, serviços mais feitos, comissões e planos num lugar só, atualizados a cada atendimento.</p>
<div style="margin-top:64px"><span class="btn">Teste grátis por 30 dias</span></div>
<p style="margin-top:30px;font-family:Plex;font-size:28px;color:var(--subtle)">mustache.app.br · link na bio</p></div>''',glow=True)
def story(n,inner):
    page(f'story-{n:02d}','story','<div class="glow"></div>'+LOGO+inner); jobs.append([f'story-{n:02d}',1080,1920])
S=[('Sábado depois do Natal. <span class="acc">Agenda cheia de novo.</span>','Quem deixou o corte para depois do Natal vem hoje. Bom trabalho, barbeiro.',None),
 ('Janeiro começa <span class="acc">em 5 dias.</span>','Sua agenda de janeiro já está aberta? Quem marca cedo garante o horário, e você começa o ano com a semana cheia.',None),
 ('Hoje às 19h30, <span class="acc">no Reels.</span>','<b>As 5 frases que todo barbeiro ouve no fim de ano.</b> Aposto que você já ouviu todas esta semana.',None),
 ('Marcou para o dia 31 <span class="acc">e não veio?</span>','Na véspera do Réveillon, cada horário vale ouro. Com o Pix antecipado do Mustache, o horário só confirma quando o pagamento cai.',None),
 ('Cliente na cadeira hoje? <span class="acc">Já marca o de janeiro.</span>','Antes de ele levantar, mostre o link da agenda. Quem sai com o próximo horário marcado volta, e janeiro começa cheio.',None),
 ('Hoje ao meio-dia, <span class="acc">no feed.</span>','<b>5 números para acompanhar na barbearia em 2027.</b> Salve para começar o ano sabendo onde está o dinheiro.',None),
 ('Último dia <span class="acc">de 2026.</span>','Bom trabalho hoje, barbeiro. Que a última cadeira do ano seja a mais tranquila.',None),
 ('Feliz <span class="acc">2027.</span>','Que o ano venha com agenda cheia, cliente pontual e comissão certa. Obrigado por fazer parte do primeiro ano do Mustache.',None)]
for n,(t,b,cta) in enumerate(S,1):
    story(n,f'<h1 class="{"big" if len(t)<70 else "mid"}">{t}</h1><p class="body" style="margin-top:44px;font-size:42px">{b}</p>'+(f'<div style="margin-top:64px"><span class="btn">{cta}</span></div>' if cta else ''))
json.dump(jobs,open(f'{OUT}/jobs.json','w'));print(len(jobs))
