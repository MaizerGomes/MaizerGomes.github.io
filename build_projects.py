"""Writes projects/<slug>/index.html. Text is (Portuguese, English) pairs. Run: python3 build_projects.py"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent / 'projects'
TDFS = ('Projecto da Thembani Digital Financial Services, onde sou Director de Tecnologia.',
        'A Thembani Digital Financial Services project, where I am Chief Technology Officer.')
NEW = 'target="_blank" rel="noopener"'

PAGES = [
  {'slug': 'interbank-payments', 'title': ('Integração de Pagamentos Interbancários', 'Interbank Payments Integration'),
   'lead': ('Transferências entre bancos sem digitação manual: o banco de base fala directamente com o sistema de liquidação do Banco de Moçambique.',
            'Interbank transfers without manual re-typing: the core banking system talks directly to the Banco de Moçambique settlement system.'),
   'features': [(('Envio e recepção', 'Outbound and inbound'), ('Mensagens de pagamento nos dois sentidos, no padrão internacional ISO 20022.', 'Payment messages in both directions, using the ISO 20022 international standard.')),
                (('Processamento automático', 'Straight-through processing'), ('Um pagamento recebido segue até à conta certa sem intervenção, quando os dados permitem.', 'An incoming payment reaches the right account without intervention when the data allows.')),
                (('Excepções visíveis', 'Visible exceptions'), ('O que não pode ser processado automaticamente fica à vista da equipa de operações para decidir.', 'What cannot be processed automatically is surfaced to the operations team to decide.')),
                (('Rasto completo', 'Full trail'), ('Cada mensagem e cada estado ficam registados, para reconciliação e auditoria.', 'Every message and state is recorded for reconciliation and audit.'))],
   'note': TDFS},
  {'slug': 'fraud-aml-monitoring', 'title': ('Monitorização de Fraude e Branqueamento de Capitais', 'Fraud & AML Monitoring'),
   'lead': ('Um serviço que observa a actividade de clientes e agentes, assinala o que merece atenção e guarda a prova para a equipa de conformidade decidir.',
            'A service that watches customer and agent activity, flags what deserves attention and keeps the evidence for the compliance team to decide.'),
   'features': [(('Fraude e branqueamento', 'Fraud and money laundering'), ('Regras para os dois riscos, ligadas às obrigações legais aplicáveis.', 'Rules for both risks, tied to the applicable legal obligations.')),
                (('Listas de sanções e PEP', 'Sanctions and PEP screening'), ('Nomes verificados contra listas de sanções e de pessoas politicamente expostas.', 'Names screened against sanctions and politically exposed person lists.')),
                (('Mudanças com aprovação', 'Changes need approval'), ('Uma regra nova é testada antes de actuar e aprovada por outra pessoa.', 'A new rule is tested before it acts and approved by a second person.')),
                (('Prova que não se altera', 'Tamper-resistant evidence'), ('Alertas e decisões só se acrescentam, nunca se apagam.', 'Alerts and decisions are append-only and never deleted.'))],
   'note': TDFS},
  {'slug': 'operations-monitor', 'title': ('Monitor de Operações', 'Operations Monitor'),
   'lead': ('A equipa de operações acompanha a plataforma bancária a partir do telemóvel e age sobre o que ficou preso.',
            'The operations team follows the banking platform from a phone and acts on what is stuck.'),
   'features': [(('Saúde da plataforma', 'Platform health'), ('Vê-se de imediato o que está a funcionar e o que falhou. Um erro nunca aparece disfarçado de normalidade.', 'What is working and what failed is visible at once. An error is never shown as healthy.')),
                (('Acção em itens pendentes', 'Act on pending items'), ('Pagamentos interbancários pendentes, reenvio de mensagens e revisão de fluxos de trabalho.', 'Pending interbank items, message resends and workflow review.')),
                (('As mesmas permissões', 'Same permissions'), ('Cada utilizador só vê e faz o que já podia no back office.', 'Each user sees and does only what they already could in the back office.')),
                (('Acesso protegido', 'Protected access'), ('Sessão segura no dispositivo, com suporte a chaves de acesso.', 'Secure session on the device, with passkey support.'))],
   'note': TDFS},
  {'slug': 'kyc-verification', 'title': ('Verificação de Clientes por Rosto e Documento', 'KYC Face & Document Service'),
   'lead': ('Abrir uma conta à distância, confirmando que a pessoa é quem o documento diz.',
            'Open an account remotely, confirming the person is who the document says.'),
   'features': [(('Comparação facial', 'Face matching'), ('A fotografia da pessoa é comparada com a do documento.', 'The person\'s photo is compared with the one on the document.')),
                (('Leitura de documentos', 'Document reading'), ('Extracção de dados de documentos moçambicanos: BI, DIRE, NUIT, passaporte, carta de condução e comprovativo de residência.', 'Data extraction from Mozambican documents: ID card, residence permit, tax number, passport, driving licence and proof of address.')),
                (('Verificações cruzadas', 'Cross-checks'), ('Os dados declarados são confrontados com os do documento.', 'Declared details are checked against the document.')),
                (('Revisão humana', 'Human review'), ('Os casos duvidosos vão para uma fila de revisão.', 'Doubtful cases go to a review queue.'))],
   'note': TDFS},
  {'slug': 'field-force', 'title': ('Plataforma de Força de Campo', 'Field Force Platform'),
   'lead': ('Uma aplicação para os promotores no terreno e um painel para quem os gere, pensada para redes de agentes de dinheiro móvel.',
            'An app for promoters in the field and a panel for the people who manage them, designed for mobile-money agent networks.'),
   'features': [(('Plano do dia', 'Daily plan'), ('Visitas, aberturas de conta e metas, por promotor.', 'Visits, account openings and targets for each promoter.')),
                (('Visitas com evidência', 'Visits with evidence'), ('Lista de verificação, fotografias, localização e seguimento.', 'Checklist, photos, location and follow-up.')),
                (('Funciona sem rede', 'Works offline'), ('O trabalho é guardado no telefone e sincronizado quando houver ligação.', 'Work is saved on the phone and synchronised when there is a connection.')),
                (('Supervisão', 'Supervision'), ('Indicadores, mapa da rede, agentes inactivos, campanhas e revisão de clientes.', 'Indicators, network map, dormant agents, campaigns and customer review.'))],
   'note': ('Disponível em português e inglês.', 'Available in Portuguese and English.'), 'stores': True},
  {'slug': 'parcel-tracking', 'title': ('Sistema de Rastreio de Encomendas', 'Parcel Tracking System'),
   'lead': ('Cada encomenda com um número e um código QR: a empresa gere, o cliente acompanha.',
            'Every parcel with a number and a QR code: the company manages it, the customer follows it.'),
   'features': [(('Registo e etiquetas', 'Registration and labels'), ('Número de rastreio automático, código QR e etiquetas em PDF.', 'Automatic tracking number, QR code and PDF labels.')),
                (('Histórico completo', 'Full history'), ('Cada mudança de estado com data, responsável e local.', 'Every status change with time, person and place.')),
                (('Página pública', 'Public tracking page'), ('O cliente consulta o percurso com o número da encomenda.', 'Customers follow the journey with their tracking number.')),
                (('Prova de entrega', 'Proof of delivery'), ('Assinatura ou fotografia na entrega.', 'Signature or photo on delivery.'))],
   'note': ('Construído pela Thembani Technology Solutions para a Robustus.', 'Built by Thembani Technology Solutions for Robustus.'),
   'link': ('https://robustus.co.mz', ('Visitar a Robustus', 'Visit Robustus'))},
  {'slug': 'ops-ai-scripts', 'title': ('Scripts de Operações e IA', 'Ops & AI Scripts'),
   'lead': ('Uma caixa de ferramentas de terminal para operar infra-estrutura e trabalhar com assistentes de IA.',
            'A terminal toolbox for running infrastructure and working with AI assistants.'),
   'features': [(('Escolher o assistente', 'Pick an assistant'), ('Um menu que detecta as ferramentas de IA instaladas e lembra a preferida de cada pasta.', 'A menu that detects installed AI tools and remembers your favourite per folder.')),
                (('Uso e custo', 'Usage and cost'), ('Um painel de terminal com o consumo e o custo.', 'A terminal dashboard of consumption and cost.')),
                (('Comutação de DNS', 'DNS failover'), ('Muda o tráfego na Cloudflare quando uma ligação falha, sem tocar nos registos protegidos.', 'Moves traffic on Cloudflare when a link fails, leaving protected records alone.')),
                (('Disponibilidade', 'Uptime'), ('Um monitor simples que avisa quando um serviço deixa de responder.', 'A simple monitor that tells you when a service stops answering.'))],
   'note': ('Projecto pessoal de código aberto.', 'A personal open-source project.'),
   'link': ('https://github.com/MaizerGomes/ai-scripts', ('Ver o código no GitHub', 'See the code on GitHub'))},
]

def t(tag, pair, attrs=''):
    pt, en = pair
    return f'<{tag}{" " + attrs if attrs else ""} data-en="{escape(en)}">{escape(pt, quote=False)}</{tag}>'

CSS = '''*{box-sizing:border-box}body{margin:0;background:#f4f4f1;color:#111;font:17px/1.6 system-ui,sans-serif}
.wrap{max-width:900px;margin:0 auto;padding:0 20px}header{background:#0000a8;color:#fff}
header .wrap{display:flex;justify-content:space-between;align-items:center;min-height:60px;gap:12px}header a{color:#fff}
button{font:inherit;border:2px solid #fff;background:none;color:#fff;padding:2px 12px;cursor:pointer}
h1{font-size:clamp(32px,6vw,52px);line-height:1.1;margin:56px 0 16px}.lead{font-size:21px;color:#444;max-width:700px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin:36px 0}
.box{background:#fff;border:2px solid #111;border-top:8px solid #0000a8;padding:20px}.box h2{font-size:20px;margin:0 0 8px}.box p{margin:0}
.note{color:#555}.button{display:inline-block;background:#111;color:#fff;padding:12px 22px;margin:8px 12px 8px 0;font-weight:700;text-decoration:none}
.button.soon{background:#fff;color:#555;border:2px dashed #777}footer{margin-top:56px;padding:28px 0;border-top:2px solid #111}'''

JS = '''const n=[...document.querySelectorAll('[data-en]')];n.forEach(e=>e.dataset.pt=e.textContent);
const b=document.getElementById('lang');function show(l){document.documentElement.lang=l;n.forEach(e=>e.textContent=e.dataset[l]);b.textContent=l==='pt'?'English':'Português'}
b.onclick=()=>{const l=document.documentElement.lang==='pt'?'en':'pt';localStorage.setItem('lang',l);show(l)};
if(localStorage.getItem('lang')==='en')show('en');'''

for p in PAGES:
    boxes = ''.join(f'<div class="box">{t("h2", h)}{t("p", d)}</div>' for h, d in p['features'])
    extra = ''
    if 'link' in p:
        url, label = p['link']
        extra += t('a', label, f'class="button" href="{url}" {NEW}')
    if p.get('stores'):
        extra += ''.join(t('span', (f'{s}: em breve', f'{s}: coming soon'), 'class="button soon"') for s in ('Google Play', 'App Store'))
    page = f'''<!doctype html>
<html lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(p['title'][0])} · Maizer Gomes</title>
<meta name="description" content="{escape(p['lead'][0])}">
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap"><a href="../../#projects" data-en="&larr; Maizer Gomes">&larr; Maizer Gomes</a><button id="lang" type="button">English</button></div></header>
<main class="wrap">
{t("h1", p["title"])}
{t("p", p["lead"], 'class="lead"')}
<div class="grid">{boxes}</div>
{t("p", p["note"], 'class="note"')}
{extra}
</main>
<footer><div class="wrap">© 2026 Maizer Gomes · <a href="https://www.linkedin.com/in/maizergomes" {NEW}>LinkedIn</a></div></footer>
<script>{JS}</script>
</body>
</html>
'''.replace('data-en="&larr; Maizer Gomes">&larr; Maizer Gomes', 'data-en="← Maizer Gomes">← Maizer Gomes')
    out = ROOT / p['slug']
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(page)
    print(p['slug'])
