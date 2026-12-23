import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
WA = 'https://wa.me/5561992426050?text=Ol%C3%A1%2C%20gostaria%20de%20agendar%20uma%20consulta.'
IG = 'https://www.instagram.com/borbamangabeiradvocacia/'

ICON = {
 'crim':'<path d="M12 3v18M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/>',
 'fam':'<circle cx="8" cy="7" r="3"/><circle cx="16" cy="9" r="2.5"/><path d="M2 21c0-4 3-7 6-7s6 3 6 7M13 21c0-3 1.5-5.5 3-5.5s5 1.5 5 5.5"/>',
 'dh':'<circle cx="12" cy="8.2" r="2.6"/><g transform="translate(-0.8 8.6) scale(.56)" stroke-width="2.5"><path d="M11 12h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 14"/><path d="m7 18 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9"/><path d="m2 13 6 6"/></g><g transform="translate(24.8 8.6) scale(-.56 .56)" stroke-width="2.5"><path d="M11 12h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 14"/><path d="m7 18 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9"/><path d="m2 13 6 6"/></g>',
 'leg':'<path d="M4 21h16M6 18V10M10 18V10M14 18V10M18 18V10M3 10l9-6 9 6z"/>',
 'anti':'<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 'dig':'<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4M9 9l-2 1.5L9 12M15 9l2 1.5L15 12"/>',
 'ent':'<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'

GAB = dict(tel='5561992426050', trat='Dr. Gabriel', slug='gabriel', nome='Gabriel Borba', foto='gabriel.webp', oab='OAB/DF 70.630', areas='Criminal, execução penal, direitos humanos e antidiscriminatório')
ALV = dict(tel='5561992066060', trat='Dr. Álvaro', slug='alvaro', nome='Álvaro Mangabeira', foto='alvaro.webp', oab='OAB/DF 52.760', areas='Cível, constitucional e legislativo, entretenimento, direitos humanos e direito digital')

AREAS = [
 dict(slug='direito-criminal', ic='crim', t='Direito Criminal e Execução Penal', curto='Criminal e execução penal',
  resumo='Defesa técnica em todas as fases da persecução penal, da investigação à execução da pena, e representação de vítimas.',
  intro=['Atuamos na defesa de pessoas investigadas ou acusadas desde o primeiro momento, inclusive em prisões em flagrante e audiências de custódia, com plantão 24 horas para situações urgentes.',
         'Acompanhamos também a fase de execução da pena, buscando assegurar os direitos de quem cumpre pena, e representamos vítimas que desejam participar ativamente do processo como assistentes de acusação.'],
  serv=['Defesa em inquéritos e investigações','Acompanhamento de depoimentos e interrogatórios','Prisões em flagrante e audiências de custódia','Liberdade provisória e revogação de prisão preventiva','Ações penais e Juizados Especiais Criminais','Crimes contra a pessoa, o patrimônio, a honra e a dignidade sexual','Lei de Drogas','Habeas corpus e recursos criminais','Assistência à acusação e representação de vítimas','Violência doméstica e familiar','Execução penal, progressão de regime e livramento condicional','Revisão criminal'],
  socios=[GAB]),
 dict(slug='direito-civel-familia', ic='fam', t='Direito Cível, Família e Sucessões', curto='Cível, família e sucessões',
  resumo='Contratos, responsabilidade civil, relações familiares e planejamento sucessório, com atenção a todas as configurações de família.',
  intro=['No campo cível, atuamos de forma preventiva e contenciosa: da análise de contratos à cobrança e à reparação de danos, sempre buscando a solução mais segura e eficiente para cada situação.',
         'Em família e sucessões, conduzimos com cuidado e discrição questões que envolvem afeto e patrimônio, respeitando todas as configurações familiares, inclusive as famílias LGBTQIA+.'],
  serv=['Análise e revisão de contratos','Cobrança, indenização e responsabilidade civil','Relações de consumo','Conflitos contratuais e patrimoniais','Obrigações de fazer e de não fazer','Divórcio','União estável','Guarda, convivência e alimentos','Reconhecimento de filiação e estado civil','Inventários e partilhas','Planejamento sucessório','Testamentos e doações','Interdição e curatela','Conflitos familiares e sucessórios'],
  socios=[ALV]),
 dict(slug='direitos-humanos', ic='dh', t='Direitos Humanos', curto='Direitos humanos',
  resumo='Representação de vítimas, defesa de grupos vulnerabilizados e atuação perante mecanismos nacionais e internacionais de proteção.',
  intro=['Os direitos humanos são o eixo que orienta toda a nossa atuação. Representamos pessoas e coletivos que tiveram direitos violados, inclusive por agentes do Estado, buscando proteção, reparação e responsabilização.',
         'Assessoramos organizações e movimentos sociais, elaboramos pareceres e notas técnicas e atuamos perante órgãos públicos e sistemas internacionais de proteção.'],
  serv=['Representação de vítimas de violações','Ações de proteção e reparação de direitos fundamentais','Violência institucional e abuso de autoridade','Direitos da população LGBTQIA+ e de grupos vulnerabilizados','Violência por preconceito','Direito à identidade e à dignidade','Assessoria a organizações e movimentos sociais','Pareceres, notas técnicas e manifestações jurídicas','Litígios de interesse coletivo','Incidência perante órgãos públicos','Compatibilidade com tratados internacionais','Mecanismos nacionais e internacionais de proteção'],
  socios=[GAB, ALV]),
 dict(slug='direito-constitucional-legislativo', ic='leg', t='Direito Constitucional e Legislativo', curto='Constitucional e legislativo',
  resumo='Consultoria constitucional, ações para a defesa de direitos fundamentais e assessoria técnica no processo legislativo.',
  intro=['Unimos a advocacia constitucional à experiência prática no Congresso Nacional. Elaboramos pareceres e propomos as ações cabíveis para a defesa de direitos fundamentais.',
         'No processo legislativo, acompanhamos proposições, produzimos notas técnicas e assessoramos entidades da sociedade civil na incidência sobre leis e políticas públicas.'],
  serv=['Consultoria e pareceres constitucionais','Defesa judicial de direitos fundamentais','Mandados de segurança e ações constitucionais','Análise de constitucionalidade de leis','Notas técnicas sobre projetos de lei','Assessoria em processos legislativos','Análise de legalidade e técnica legislativa','Acompanhamento de proposições legislativas','Consultoria em políticas públicas','Litígios constitucionais estratégicos','Manifestações para audiências públicas','Assessoria a entidades civis em temas constitucionais'],
  socios=[ALV, GAB]),
 dict(slug='direito-antidiscriminatorio', ic='anti', t='Direito Antidiscriminatório', curto='Antidiscriminatório',
  resumo='Responsabilização por LGBTfobia, racismo e outras formas de discriminação, e prevenção em empresas e instituições.',
  intro=['Atuamos para que a discriminação tenha consequências. Representamos vítimas de LGBTfobia, racismo e outras formas de preconceito nas esferas criminal, cível e administrativa.',
         'Também trabalhamos na prevenção: orientamos empresas e instituições na construção de políticas de diversidade, igualdade e não discriminação.'],
  serv=['Representação de vítimas de discriminação','Crimes de ódio e discriminação','Indenizações por danos morais e materiais','Nome social e identidade de gênero','Retificação de registro civil','Discriminação em estabelecimentos e serviços','Discriminação institucional','Direitos LGBTQIA+ em relações familiares e patrimoniais','Prevenção de discriminação para empresas','Políticas de diversidade e não discriminação','Consultoria em igualdade e inclusão','Litígios estratégicos de grupos vulnerabilizados'],
  socios=[GAB]),
 dict(slug='direito-digital', ic='dig', t='Direito Digital', curto='Direito digital',
  resumo='Proteção de dados, combate ao discurso de ódio e a ataques on-line, responsabilidade de plataformas e segurança jurídica no ambiente digital.',
  intro=['A vida acontece cada vez mais no ambiente digital, e os direitos também precisam ser defendidos ali. Atuamos na proteção de pessoas contra ataques, exposição indevida, discurso de ódio e fraudes na internet.',
         'Também orientamos empresas e profissionais na adequação à Lei Geral de Proteção de Dados, na elaboração de políticas e contratos e na prevenção de riscos nas suas atividades on-line.'],
  serv=['Remoção de conteúdos ofensivos ou ilícitos da internet','Discurso de ódio e ataques nas redes sociais','Perfis falsos e uso indevido de nome e imagem','Divulgação não consentida de imagens íntimas','Identificação de autores de ilícitos on-line','Representação de vítimas de crimes cibernéticos','Golpes e fraudes digitais','Responsabilidade civil de plataformas e provedores','Vazamento de dados e incidentes de segurança','Adequação à LGPD e proteção de dados pessoais','Políticas de privacidade e termos de uso','Contratos digitais, de tecnologia e de publicidade com influenciadores'],
  socios=[ALV]),
 dict(slug='direito-do-entretenimento', ic='ent', t='Direito do Entretenimento', curto='Entretenimento',
  resumo='Assessoria jurídica para bares, casas noturnas, produtores e artistas: contratos, eventos e prevenção de riscos.',
  intro=['Assessoramos bares, casas noturnas, produtoras e profissionais do entretenimento para que possam trabalhar com segurança jurídica, prevenindo litígios antes que eles aconteçam.',
         'Cuidamos de contratos, licenças, direitos autorais e de imagem, relações de consumo e da responsabilidade de estabelecimentos e organizadores de eventos.'],
  serv=['Assessoria a bares e casas noturnas','Contratos de prestação de serviços','Contratos com artistas, DJs, produtores e fornecedores','Consultoria para eventos','Direitos autorais, uso de imagem e propriedade intelectual','Relações de consumo com clientes','Processos judiciais e administrativos da atividade','Responsabilidade civil de estabelecimentos e organizadores','Licenciamento e exigências legais para eventos','Termos de responsabilidade e contratos','Prevenção de discriminação em estabelecimentos','Conflitos envolvendo artistas e contratantes'],
  socios=[ALV]),
]


GMAPS = 'https://www.google.com/maps/search/?api=1&query=Borba+%26+Mangabeira+Advocacia'
# Avaliações do Google: texto exatamente como o cliente publicou; só o primeiro nome
REVIEWS = [
 dict(nome='Lucci', data='nov. 2026', nota=5, texto='Atendimento humano, sensível às particularidades do caso e com muita competência técnica! Me sinto realmente defendida pelo escritório!'),
]
def reviews_section():
    cards = ''.join(f'''<figure class="rv"><div class="st" aria-label="{r['nota']} de 5 estrelas">{'★'*r['nota']}{'☆'*(5-r['nota'])}</div><blockquote>{html.escape(r['texto'])}</blockquote><figcaption><b>{html.escape(r['nome'])}</b><span>Avaliação no Google · {r['data']}</span></figcaption></figure>''' for r in REVIEWS)
    one = len(REVIEWS)==1
    ctrl = '' if one else '<div class="igc"><span></span><div><button type="button" id="rvPrev" aria-label="Avaliação anterior">‹</button><button type="button" id="rvNext" aria-label="Próxima avaliação">›</button></div></div>'
    return f'''<section class="alt"><div class="w"><div class="ig-top"><div><span class="lab">Avaliações</span><h2>O que dizem nossos clientes.</h2></div><a class="btn o" href="{GMAPS}" target="_blank" rel="noopener">Ver avaliações no Google</a></div><div class="rvs{' one' if one else ''}" id="rvTrack" tabindex="0" aria-label="Avaliações de clientes">{cards}</div>{ctrl}</div></section>'''


from urllib.parse import quote
def wa_link(soc, area):
    msg = f"Olá, {soc['trat']}! Gostaria de agendar uma consulta sobre {area}."
    return f"https://wa.me/{soc['tel']}?text={quote(msg)}"
def wa_buttons(a):
    socs = a['socios'] or [GAB]
    if len(socs) == 1:
        return f'<a class="btn d" style="width:100%" href="{wa_link(socs[0], a["t"])}" target="_blank" rel="noopener">Agendar consulta</a>'
    return '<div style="display:grid;gap:10px">' + ''.join(f'<a class="btn d" style="width:100%" href="{wa_link(x, a["t"])}" target="_blank" rel="noopener">Agendar com {x["trat"]}</a>' for x in socs) + '</div>'

NAV = [('index.html','Início'),('o-escritorio.html','O escritório'),('areas-de-atuacao.html','Áreas de atuação'),('socios.html','Sócios'),('blog.html','Blog'),('contato.html','Contato')]

def page(fn, title, desc, active, body, search, head='', full=None):
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="{h}"{cur if h==active else ""}>{t}</a>' for h,t in NAV)
    full = full or (f'{title} | Borba & Mangabeira Advocacia' if fn!='index.html' else 'Borba & Mangabeira Advocacia | Advogados em Brasília')
    areas_f = ''.join(f'<li><a href="{a["slug"]}.html">{a["curto"]}</a></li>' for a in AREAS)
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full)}</title>
<meta name="claude:search" content="{html.escape(search)}">
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="simbolo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fahkwang:wght@300;400;500&family=Gantari:wght@300;400;500;600&family=Zalando+Sans+Expanded:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
{head}</head>
<body>
<header>
  <div class="w">
    <a class="logo" href="index.html" aria-label="Borba & Mangabeira Advocacia — início"><img src="logo.webp" alt="Borba & Mangabeira Advocacia" width="215" height="30"></a>
    <nav aria-label="Principal">{nav}</nav>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="w">
    <div class="cols">
      <div>
        <img src="logo.webp" alt="Borba & Mangabeira Advocacia" width="244" height="34">
        <p>Atendimento presencial em Brasília/DF e on-line em todo o Brasil.</p>
        <p><a href="{WA}" target="_blank" rel="noopener">(61) 99242-6050</a> · <a href="https://wa.me/5561992066060" target="_blank" rel="noopener">(61) 99206-6060</a></p>
        <p><a href="{IG}" target="_blank" rel="noopener">@borbamangabeiradvocacia</a></p>
      </div>
      <div><h4>Áreas de atuação</h4><ul>{areas_f}</ul></div>
      <div><h4>O escritório</h4><ul><li><a href="o-escritorio.html">Quem somos</a></li><li><a href="socios.html">Sócios</a></li><li><a href="blog.html">Blog</a></li><li><a href="contato.html">Contato</a></li></ul></div>
    </div>
    <div class="legal">
      <div><p>Sociedade de advogados · registro na OAB/DF a preencher</p><p>Dr. Gabriel V. Borba · OAB/DF 70.630 &nbsp;|&nbsp; Dr. Álvaro A. C. Mangabeira · OAB/DF 52.760</p></div>
      <div><p>© 2026 Borba &amp; Mangabeira Advocacia</p><p>Conteúdo informativo, conforme o Provimento 205/2021 do CFOAB.</p></div>
    </div>
  </div>
</footer>
<script src="site.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(doc)

def ph(lab, h1, lead, crumbs):
    c = ' / '.join(f'<a href="{h}">{t}</a>' for h,t in crumbs[:-1]) + (' / ' if len(crumbs)>1 else '') + crumbs[-1][1]
    return f'''<section class="ph"><div class="w"><div class="crumb"><a href="index.html">Início</a> / {c}</div><span class="lab">{lab}</span><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'''

def area_cards():
    def btn(a):
        socs = a['socios'] or [GAB]
        if len(socs) == 1:
            return f'<a class="wa" href="{wa_link(socs[0], a["t"])}" target="_blank" rel="noopener">Agendar consulta</a>'
        return ''.join(f'<a class="wa" href="{wa_link(x, a["t"])}" target="_blank" rel="noopener">Agendar com {x["trat"]}</a>' for x in socs)
    return '<div class="areas">' + ''.join(f'<article>{icon(a["ic"])}<h3><a href="{a["slug"]}.html">{a["curto"]}</a></h3><p>{a["resumo"]}</p><div class="acts"><a class="more" href="{a["slug"]}.html">Ver serviços →</a>{btn(a)}</div></article>' for a in AREAS) + '</div>'

STEPS = '''<ol class="steps">
      <li><h3>Primeiro contato</h3><p>Você nos procura pelo WhatsApp ou por e-mail e relata brevemente a sua demanda.</p></li>
      <li><h3>Consulta</h3><p>Em uma conversa de cerca de uma hora, entendemos o caso em detalhes e esclarecemos suas dúvidas.</p></li>
      <li><h3>Proposta</h3><p>Enviamos a proposta de honorários em até 5 dias úteis. Em urgências, como prisões em flagrante, de imediato.</p></li>
      <li><h3>Início do trabalho</h3><p>Com o aceite, iniciamos a atuação e mantemos você informado sobre cada etapa.</p></li>
    </ol>'''
PLANTAO = f'''<div class="plantao"><div><h3>Plantão 24 horas</h3><p>Em casos de prisão em flagrante ou de violação de direitos humanos, atendemos a qualquer hora, todos os dias.</p></div><a class="btn" href="https://wa.me/5561992426050" target="_blank" rel="noopener">Acionar o plantão</a></div>'''
BAND = f'''<section class="band"><div class="w"><h2>Precisa de orientação jurídica? Converse com a gente.</h2><div class="cta"><a class="btn d" href="{WA}" target="_blank" rel="noopener">Agendar consulta</a><a class="btn o" href="contato.html">Ver contatos</a></div></div></section>'''
GALLERY = f'''<section id="instagram"><div class="w">
    <div class="ig-top"><div><span class="lab">Instagram</span><h2>Acompanhe nosso trabalho.</h2><p class="lead">Conteúdos sobre direitos, novidades do escritório e a nossa atuação.</p></div>
    <a class="btn o" href="{IG}" target="_blank" rel="noopener">Seguir @borbamangabeiradvocacia</a></div>
    <!-- Feed do Instagram: os posts reais entram pelo site.js quando o site estiver hospedado -->
    <div class="ig" id="igFeed" tabindex="0" aria-label="Posts recentes do Instagram"></div>
    <div class="igc"><span id="igPos">1 de 3</span><div><button type="button" id="igPrev" aria-label="Posts anteriores">‹</button><button type="button" id="igNext" aria-label="Próximos posts">›</button></div></div>
    <p class="note">Os posts do perfil aparecem aqui quando o site estiver no ar. Por enquanto, os quadros mostram só o símbolo.</p>
  </div></section>'''
POST = '''<article class="post"><div><span class="lab">23 dez. 2026 · Execução penal</span><h3><a href="indulto-de-natal-2026-quem-pode-pedir.html">Saiu o indulto de Natal: quem pode pedir?</a></h3><p>O decreto do indulto de Natal de 2026 já está em vigor. Entenda quem tem direito, quem fica de fora e como apresentar o pedido.</p></div><a class="btn o" href="indulto-de-natal-2026-quem-pode-pedir.html">Ler o post</a></article>
<article class="post"><div><span class="lab">15 dez. 2026 · Direitos LGBTQIA+</span><h3><a href="homem-trans-gestante-salario-maternidade.html">Homens trans que gestam têm direito ao salário-maternidade?</a></h3><p>O fundamento do direito, os requisitos, o que fazer se o INSS exigir mudança de gênero no cadastro e quais caminhos existem.</p></div><a class="btn o" href="homem-trans-gestante-salario-maternidade.html">Ler o post</a></article>'''

def socio_card(s, lines):
    return f'''<div class="socio"><img class="foto" src="{s["foto"]}" alt="Retrato de {s["nome"]}" width="480" height="600" loading="lazy"><div><h3>{s["nome"]}</h3><div class="r">{s["oab"]}</div><p>{lines}</p><a class="more" href="socios.html#{s["slug"]}">Conhecer trajetória →</a></div></div>'''

# ---------- Início ----------
home = f'''<section class="hero"><div class="w">
    <div>
      <span class="lab">Advocacia em Brasília · atuação em todo o Brasil</span>
      <h1>Direito com consciência, técnica e coragem para transformar realidades.</h1>
      <p>Assessoria jurídica para pessoas, famílias, empresas e organizações. Atuamos de forma consultiva e contenciosa em diversas áreas, como direito criminal, cível, de família, digital e do entretenimento, com atendimento próximo e estratégias pensadas para cada caso.</p>
      <div class="cta"><a class="btn" href="{WA}" target="_blank" rel="noopener">Agendar consulta</a><a class="btn o" href="areas-de-atuacao.html">Áreas de atuação</a></div>
    </div>
    <div class="arte"><img src="hero.webp" alt="Recepção de escritório com a logo da Borba &amp; Mangabeira Advocacia na parede" width="1500" height="1200"></div>
  </div></section>
<section><div class="w split">
    <div><span class="lab">O escritório</span><h2>Rigor técnico e sensibilidade humana, lado a lado.</h2>
      <p class="lead">A Borba &amp; Mangabeira Advocacia nasce do encontro entre técnica jurídica, consciência social e posicionamento claro. Para nós, advogar é um exercício técnico, mas também ético, político e humano.</p>
      <a class="more" href="o-escritorio.html">Conheça o escritório →</a></div>
    <div class="rows">
      <div><h3>Atendimento humanizado</h3><p>Escuta atenta, linguagem clara e respeito à história e à identidade de cada pessoa, sem julgamentos.</p></div>
      <div><h3>Técnica e estratégia</h3><p>Formação especializada e experiência prática a serviço de estratégias pensadas para cada caso.</p></div>
      <div><h3>Defesa intransigente de direitos</h3><p>Atuação junto a movimentos sociais, comissões da OAB e ao Congresso Nacional na defesa de grupos vulnerabilizados.</p></div>
    </div>
  </div></section>
<section class="alt"><div class="w"><span class="lab">Áreas de atuação</span><h2>Atuação consultiva e contenciosa, em todas as instâncias.</h2>{area_cards()}</div></section>
<section><div class="w"><span class="lab">Sócios</span><h2>Quem conduz o seu caso.</h2>
  <div class="socios">{socio_card(GAB, 'Atua em direito criminal, execução penal, direitos humanos e direito antidiscriminatório. Preside a Comissão de Diversidade Sexual e de Gênero da OAB/DF.')}{socio_card(ALV, 'Atua em direito cível, constitucional e legislativo, direito do entretenimento, direitos humanos e direito digital. Mestre em Direitos Sociais e assessor parlamentar há mais de oito anos.')}</div></div></section>
<section class="dark"><div class="w"><span class="lab">Atendimento</span><h2>Como funciona</h2><p class="lead">Atendimento presencial em Brasília e on-line para todo o país, sempre com hora marcada.</p>{STEPS}{PLANTAO}</div></section>
{reviews_section()}
<section><div class="w"><span class="lab">Blog</span><h2>Conheça e defenda seus direitos.</h2>{POST}<a class="more" href="blog.html">Ir para o blog →</a></div></section>
{GALLERY}
{BAND}'''
page('index.html','Início','Borba & Mangabeira Advocacia — Brasília/DF. Direito criminal e execução penal, direitos humanos, antidiscriminatório, cível, família, constitucional, legislativo, digital e entretenimento. Plantão 24h.','index.html',home,
 'Página inicial do site institucional de um escritório de advocacia em Brasília, com áreas de atuação, sócios, como funciona o atendimento, plantão 24 horas, blog e galeria do Instagram. Visual sóbrio em azul quase preto, off-white, marrom e bege. Site de escritório de advocacia.')

# ---------- O escritório ----------
esc = ph('O escritório','Advocacia ética, estratégica e humanizada.','Unimos excelência técnica, consciência social e compromisso com a justiça para defender direitos e transformar realidades.',[('o-escritorio.html','O escritório')]) + f'''
<section><div class="w split">
  <div><span class="lab">Quem somos</span><h2>O Direito como instrumento de proteção e transformação.</h2></div>
  <div class="prose">
    <p>A Borba &amp; Mangabeira Advocacia nasce da união de trajetórias e de uma visão compartilhada do Direito: um instrumento de proteção de pessoas e de transformação social.</p>
    <p>Nossos sócios trazem experiência na advocacia criminal e cível, na assessoria parlamentar no Congresso Nacional, na Comissão de Anistia do Ministério dos Direitos Humanos e na atuação institucional junto à OAB e a movimentos sociais.</p>
    <p>Cada caso é conduzido diretamente pelos sócios, com soluções jurídicas individualizadas, firmes e transparentes. Acreditamos que uma boa defesa começa pela escuta e se sustenta no rigor técnico.</p>
  </div>
</div></section>
<section class="alt"><div class="w"><span class="lab">Missão, visão e valores</span><h2>O que nos orienta.</h2>
  <div class="mvv">
    <article><h3>Missão</h3><p>Exercer uma advocacia ética, estratégica e humanizada, que une excelência técnica, consciência social e compromisso com a justiça.</p></article>
    <article><h3>Visão</h3><p>Ser referência nacional na defesa dos direitos humanos e da cidadania.</p></article>
    <article><h3>Valores</h3><ul><li>Excelência técnica</li><li>Ética profissional</li><li>Sensibilidade social</li><li>Compromisso com os direitos fundamentais de todas as pessoas</li></ul></article>
  </div></div></section>
<section class="dark"><div class="w"><span class="lab">Atendimento</span><h2>Como funciona</h2><p class="lead">Atendimento presencial em Brasília e on-line para todo o país, sempre com hora marcada.</p>{STEPS}{PLANTAO}</div></section>
{BAND}'''
page('o-escritorio.html','O escritório','Conheça a Borba & Mangabeira Advocacia: quem somos, missão, visão, valores e como funciona o atendimento.','o-escritorio.html',esc,
 'Página institucional sobre um escritório de advocacia em Brasília: quem somos, missão, visão, valores e etapas do atendimento com plantão 24 horas. Visual sóbrio em azul quase preto, off-white e bege.')

# ---------- Áreas (índice) ----------
ar = ph('Áreas de atuação','Atuação consultiva e contenciosa, em todas as instâncias.','Conheça as áreas em que atuamos e os serviços que oferecemos em cada uma delas.',[('areas-de-atuacao.html','Áreas de atuação')]) + f'''
<section class="alt"><div class="w">{area_cards().replace('<div class="areas">','<div class="areas" style="margin-top:0">')}</div></section>{BAND}'''
page('areas-de-atuacao.html','Áreas de atuação','Áreas de atuação da Borba & Mangabeira Advocacia: criminal e execução penal, cível, família e sucessões, direitos humanos, constitucional e legislativo, antidiscriminatório, digital e entretenimento.','areas-de-atuacao.html',ar,
 'Índice das áreas de atuação de um escritório de advocacia, em cartões que levam a uma página por área com a lista de serviços. Visual sóbrio em azul quase preto, off-white e bege.')

# ---------- Página de cada área ----------
for a in AREAS:
    who = ''
    if a['socios']:
        who = '<h3>Quem atua</h3>' + ''.join(f'<a class="who" href="socios.html#{s["slug"]}"><img src="{s["foto"]}" alt="" width="64" height="80"><div><b>{s["nome"]}</b><span>{s["oab"]}</span></div></a>' for s in a['socios'])
    others = ''.join(f'<a href="{o["slug"]}.html">{o["curto"]}</a>' for o in AREAS if o is not a)
    body = ph('Áreas de atuação', a['t'], a['intro'][0], [('areas-de-atuacao.html','Áreas de atuação'),(a['slug']+'.html',a['curto'])]) + f'''
<section><div class="w two">
  <div><p class="lead" style="margin:0 0 36px">{a['intro'][1]}</p><span class="lab">Serviços</span><ul class="serv">{''.join(f'<li>{s}</li>' for s in a['serv'])}</ul></div>
  <aside class="side">{who}<h3{' style="margin-top:26px"' if who else ''}>Agende uma consulta</h3><p style="margin:0 0 18px;color:var(--mut)">Converse diretamente com {'o sócio responsável' if len(a['socios'])==1 else 'um dos sócios'} pelo WhatsApp.</p>{wa_buttons(a)}</aside>
</div></section>
<section class="alt" style="padding:56px 0"><div class="w"><span class="lab">Outras áreas</span><div class="others">{others}</div></div></section>'''
    page(a['slug']+'.html', a['t'], f'{a["t"]} em Brasília/DF e em todo o Brasil — {a["resumo"]}', 'areas-de-atuacao.html', body,
         f'Página da área de {a["t"]} de um escritório de advocacia, com apresentação, lista de serviços, sócio responsável e botão para agendar consulta. Visual sóbrio em azul quase preto, off-white e bege.')

# ---------- Sócios ----------
soc = ph('Sócios','Quem conduz o seu caso.','Cada caso é acompanhado diretamente pelos sócios, do primeiro contato à decisão final.',[('socios.html','Sócios')]) + f'''
<section><div class="w">
  <article class="bio" id="gabriel">
    <img src="gabriel.webp" alt="Retrato de Gabriel Borba" width="480" height="600" loading="lazy">
    <div>
      <h2>Gabriel Borba</h2><div class="r">Sócio · OAB/DF 70.630</div>
      <p>Advogado com atuação em direito criminal, execução penal, direitos humanos e direito antidiscriminatório. Concilia a advocacia com uma trajetória institucional dedicada à defesa de grupos vulnerabilizados, especialmente da população LGBTQIA+.</p>
      <h3>Formação</h3><ul><li>Bacharel em Direito pelo UniCEUB</li><li>Especialista em Direito Penal e Processo Penal</li><li>Especialista em Direitos Humanos</li><li>Especialista em Execução Penal</li></ul>
      <h3>Atuação institucional</h3><ul><li>Presidente da Comissão de Diversidade Sexual e de Gênero da OAB/DF</li><li>Secretário-Geral da Comissão Especial da Diversidade Sexual e Gênero do Conselho Federal da OAB</li><li>Parecerista da Comissão de Anistia do Ministério dos Direitos Humanos e da Cidadania</li><li>Coordenador de Advocacy no Congresso Nacional da Aliança Nacional LGBTI+</li><li>Advogado parceiro da ANTRA e da TRAFEM</li><li>Professor e palestrante</li></ul>
      <div class="ct2"><a href="https://wa.me/5561992426050" target="_blank" rel="noopener">(61) 99242-6050</a><a href="mailto:gabrielborba.adv@outlook.com">gabrielborba.adv@outlook.com</a></div>
    </div>
  </article>
  <article class="bio" id="alvaro">
    <img src="alvaro.webp" alt="Retrato de Álvaro Mangabeira" width="480" height="600" loading="lazy">
    <div>
      <h2>Álvaro Mangabeira</h2><div class="r">Sócio · OAB/DF 52.760</div>
      <p>Advogado com atuação em direito cível, constitucional e legislativo, direito do entretenimento, direitos humanos e direito digital. Soma cerca de nove anos de advocacia e mais de oito anos de experiência em assessoria parlamentar no Congresso Nacional.</p>
      <h3>Formação</h3><ul><li>Bacharel em Direito pelo IESB, com láurea acadêmica</li><li>Mestre em Direitos Sociais, com pesquisa sobre discurso de ódio nas redes sociais</li></ul>
      <h3>Atuação institucional</h3><ul><li>Secretário-Geral da Comissão de Diversidade Sexual e de Gênero da OAB/DF</li><li>Assessor parlamentar há mais de oito anos</li></ul>
      <div class="ct2"><a href="https://wa.me/5561992066060" target="_blank" rel="noopener">(61) 99206-6060</a><a href="mailto:alvaroadvogado@outlook.com">alvaroadvogado@outlook.com</a></div>
    </div>
  </article>
</div></section>{BAND}'''
page('socios.html','Sócios','Conheça os sócios da Borba & Mangabeira Advocacia: Gabriel Borba e Álvaro Mangabeira.','socios.html',soc,
 'Página com o perfil dos dois sócios de um escritório de advocacia: retrato, áreas, formação, atuação institucional e contatos. Visual sóbrio em azul quase preto, off-white e bege.')

# ---------- Blog ----------
blog = ph('Blog','Conheça e defenda seus direitos.','Conteúdos informativos, em linguagem acessível, sobre direitos e temas que atravessam a nossa atuação.',[('blog.html','Blog')]) + f'''
<section><div class="w"><span class="lab">Publicações</span><h2>Posts recentes</h2>{POST}</div></section>
{GALLERY.replace('<section id="instagram">','<section id="instagram" class="alt">')}'''
page('blog.html','Blog','Blog da Borba & Mangabeira Advocacia: conteúdos informativos sobre direitos.','blog.html',blog,
 'Página de blog de um escritório de advocacia, com lista de posts informativos sobre direitos e galeria paginada do Instagram. Visual sóbrio em azul quase preto, off-white e bege.')

# ---------- Posts do blog ----------
SITE = 'https://borbaemangabeira.com.br'
def post_page(slug, seo_title, desc, h1, lead, tag, data, capa, alt, corpo,
              lateral='Cada caso depende dos documentos e da situação previdenciária de quem faz o pedido. Converse com o escritório.',
              assunto='salário-maternidade de homem trans'):
    url = f'{SITE}/{slug}.html'
    head = f'''<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Borba & Mangabeira Advocacia">
<meta property="og:title" content="{html.escape(seo_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{capa}.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(alt)}">
<meta name="twitter:card" content="summary_large_image">
'''
    body = ph(tag, h1, lead, [('blog.html','Blog'),(slug+'.html','Post')]) + f'''
<section class="artigo-s"><div class="w artigo-g">
  <article class="artigo">
    <p class="meta">Por <a href="socios.html#gabriel">Gabriel V. Borba</a> · Borba &amp; Mangabeira Advocacia<br>{data}</p>
    <img class="capa" src="{capa}.webp" alt="{html.escape(alt)}" width="1600" height="840">
    {corpo}
  </article>
  <aside class="side artigo-side"><h3>Precisa de orientação?</h3><p style="margin:0 0 18px;color:var(--mut)">{lateral}</p><a class="btn d" style="width:100%" href="{wa_link(GAB, assunto)}" target="_blank" rel="noopener">Falar com o Dr. Gabriel</a><a class="more" href="blog.html">← Voltar ao blog</a></aside>
</div></section>{BAND}'''
    page(slug+'.html', seo_title, desc, 'blog.html', body,
         'Post de blog de um escritório de advocacia, com título, autoria, imagem de capa, texto jurídico informativo com subtítulos, lista de passos e chamada para consulta. Visual sóbrio em azul quase preto, off-white e bege.',
         head=head, full=f'{seo_title} | Borba & Mangabeira Advocacia')

L8213 = 'https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm'
ADPF787 = 'https://noticias.stf.jus.br/postsnoticias/declaracao-de-nascimento-deve-ter-termos-inclusivos-para-contemplar-pessoas-trans-decide-stf/'
ADI2110 = 'https://portal.stf.jus.br/processos/detalhe.asp?incidente=1795150'
L15415 = 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/L15415.htm'
def ext(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

D13218 = 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13218.htm'
D12790 = 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12790.htm'
CF88 = 'https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm'
L15358 = 'https://legis.senado.leg.br/norma/42931693/publicacao/42933891'
LEP = 'https://www.planalto.gov.br/ccivil_03/leis/l7210.htm'
TEMA1400 = 'https://noticias.stf.jus.br/postsnoticias/stf-reitera-que-condenados-por-trafico-privilegiado-podem-ser-beneficiados-por-indulto/'
SUM700 = 'https://portal.stf.jus.br/jurisprudencia/sumariosumulas.asp?base=30&amp;sumula=3633'
SUM631 = 'https://scon.stj.jus.br/SCON/sumstj/toc.jsp?sumula=631.num.'
TESES139 = 'https://scon.stj.jus.br/SCON/jt/doc.jsp?livre=%27139%27+INPATH%28TIT%29'

post_page(
 'indulto-de-natal-2026-quem-pode-pedir',
 'Saiu o indulto de Natal 2026: quem pode pedir?',
 'O Decreto 13.218/2026 foi publicado. Veja quem tem direito ao indulto de Natal, quem fica de fora e como fazer o pedido à Justiça.',
 'Saiu o indulto de Natal: quem pode pedir?',
 'Veja as regras de 2026 e como apresentar o pedido.',
 'Execução penal',
 'Publicado em 23 de dezembro de 2026',
 'capa-indulto-de-natal-2026',
 "Capa com o título 'Saiu o indulto de Natal: quem pode pedir?' e o logotipo do escritório Borba & Mangabeira Advocacia.",
 f"""<p class="abre">O indulto de Natal de 2026 foi publicado nesta quarta-feira, 23 de dezembro, em edição extra do Diário Oficial da União. O {ext(D13218,'Decreto nº 13.218/2026')} permite o perdão ou a redução da pena de quem cumprir os requisitos até 25 de dezembro de 2026.</p>
<p>O direito depende do crime, do tamanho da pena, do tempo já cumprido e da situação pessoal. O pedido pode ser feito pela própria pessoa condenada, por familiares, por advogado ou pela Defensoria Pública. A decisão cabe ao juízo da execução penal.</p>

<h2>O que é o indulto de Natal</h2>
<p>O indulto é o perdão da pena concedido pelo Presidente da República, por decreto, a todas as pessoas que se encaixem nas condições fixadas. A competência está no art. 84, XII, da {ext(CF88,'Constituição')}.</p>
<p>O decreto também costuma trazer a <strong>comutação</strong>, que reduz a pena em vez de extingui-la. Quem não alcança o indulto pode ter direito a essa redução.</p>
<p>Nenhum dos dois se confunde com a saída temporária, a chamada “saidinha”. Nela, a pessoa deixa a unidade por alguns dias e volta para continuar cumprindo a pena.</p>

<h2>O que mudou em relação a 2025</h2>
<p>Pouco. As principais frações de pena e os grupos com regras mais favoráveis foram mantidos. A data de referência passou para 25 de dezembro de 2026.</p>
<p>A novidade de maior destaque está na lista de exclusões. Ela agora menciona os crimes de domínio social estruturado e de favorecimento a esse domínio, criados pela {ext(L15358,'Lei nº 15.358/2026')}, conhecida como Lei Antifacção.</p>
<p>O decreto já está em vigor, mas cada caso precisa ser analisado pela Justiça.</p>

<h2>Quem tem direito ao indulto de 2026</h2>
<p>O tempo mínimo de pena deve ter sido cumprido até 25 de dezembro de 2026. Estas são algumas das principais hipóteses do art. 9º do decreto:</p>
<table>
<thead><tr><th scope="col">Situação</th><th scope="col">Não reincidente</th><th scope="col">Reincidente</th></tr></thead>
<tbody>
<tr><td>Pena de até 8 anos, crime sem violência ou grave ameaça</td><td>1/5 da pena</td><td>1/3 da pena</td></tr>
<tr><td>Pena de até 12 anos, crime sem violência ou grave ameaça</td><td>1/3 da pena</td><td>1/2 da pena</td></tr>
<tr><td>Pena de até 4 anos, crime com violência ou grave ameaça</td><td>1/3 da pena</td><td>1/2 da pena</td></tr>
<tr><td>Regime aberto, pena restritiva de direitos ou suspensão condicional da pena</td><td>1/6 da pena</td><td>1/5 da pena</td></tr>
</tbody></table>
<p><strong>Exemplo:</strong> uma pessoa não reincidente, condenada a 5 anos por furto qualificado sem violência, precisa ter cumprido 1 ano até a data de referência. O crime não pode estar na lista de exclusões, e os demais requisitos também são verificados.</p>
<p>Há ainda hipóteses ligadas a estudo, trabalho externo, longos períodos de prisão e crimes patrimoniais de pequeno valor. Quem não alcança o indulto pode ter direito à comutação: em regra, redução de 1/5 da pena restante para quem já cumpriu 1/5, ou 1/4 em caso de reincidência.</p>

<h3>Pessoas idosas, com deficiência e responsáveis por crianças</h3>
<p>Em várias hipóteses, inclusive as da tabela, o tempo exigido cai pela metade. A regra alcança, entre outras pessoas:</p>
<ul>
<li>maiores de 60 anos;</li>
<li>pessoas com deficiência;</li>
<li>gestantes e mães de filhos de até 16 anos;</li>
<li>homens que sejam os únicos responsáveis por filhos nessa condição;</li>
<li>pessoas imprescindíveis aos cuidados de criança de até 12 anos.</li>
</ul>
<p>O decreto restringe essa redução quando o crime envolve violência ou grave ameaça contra filho, criança ou adolescente.</p>

<h3>Mulheres</h3>
<p>Mães de filhos de até 16 anos, avós responsáveis por netos nessa condição, mulheres com 60 anos ou mais e mulheres com menos de 21 anos têm uma regra especial. Em crimes sem violência ou grave ameaça, basta 1/8 da pena, desde que atendidos os demais requisitos. Mulheres com deficiência também são contempladas.</p>

<h3>Pessoas com doença grave</h3>
<p>O decreto alcança casos comprovados por laudo, como deficiências graves, gestação de alto risco, autismo severo e doença grave sem possibilidade de tratamento adequado na prisão. Para essas situações, não fixa tempo mínimo de pena.</p>

<h2>Quem fica de fora</h2>
<p>A Constituição, no art. 5º, XLIII, já proíbe graça e anistia para tortura, tráfico de drogas, terrorismo e crimes hediondos. O decreto aplica a vedação ao indulto e amplia a lista. Entre os excluídos estão condenações por:</p>
<ul>
<li>crimes hediondos ou equiparados, tortura e terrorismo;</li>
<li>racismo;</li>
<li>tráfico de drogas, nas modalidades indicadas no decreto;</li>
<li>organização criminosa, milícia e crimes da Lei Antifacção;</li>
<li>violência contra a mulher e determinados crimes sexuais;</li>
<li>crimes contra o Estado Democrático de Direito;</li>
<li>corrupção, peculato e lavagem de dinheiro, salvo quando a pena não passar de 4 anos.</li>
</ul>
<p>Também não têm direito pessoas que firmaram colaboração premiada, que estão em regime disciplinar diferenciado ou em presídio de segurança máxima, e integrantes de facção com liderança ou participação relevante. Nesse último caso, a negativa deve se basear em elementos objetivos.</p>

<h3>E o tráfico privilegiado?</h3>
<p>É diferente. O art. 33, § 4º, da Lei de Drogas permite reduzir a pena de quem é primário, tem bons antecedentes, não se dedica a atividades criminosas nem integra organização criminosa. O Supremo Tribunal Federal (STF) já decidiu, no {ext(TEMA1400,'Tema 1.400')}, que o indulto é possível nesses casos, porque o crime não é hediondo.</p>
<p>O decreto de 2026 também não inclui essa modalidade entre as exclusões. Os demais requisitos continuam valendo.</p>

<h3>Falta grave impede o indulto?</h3>
<p>Pode impedir. O obstáculo é a punição por falta grave cometida nos 12 meses anteriores a 25 de dezembro de 2026, reconhecida em audiência com direito de defesa. A falta posterior à publicação do decreto não afasta o benefício.</p>

<h2>Como pedir o indulto</h2>
<p>A publicação do decreto não abre a porta da prisão automaticamente. É preciso que o juízo da execução penal reconheça que a pessoa cumpre os requisitos.</p>
<p>Podem pedir a própria pessoa condenada, familiares, a defesa, a Defensoria Pública, a OAB e o Ministério Público, entre outros. O juiz também pode agir por iniciativa própria. <strong>O pedido não exige advogado</strong>, embora a orientação técnica ajude a conferir cálculos e a responder a eventuais objeções.</p>
<ol>
<li><strong>Confira o processo de execução.</strong> Verifique a pena total, os crimes, a data-base e o tempo já cumprido.</li>
<li><strong>Atualize o cálculo.</strong> Prisão provisória e dias remidos por trabalho ou estudo podem fazer diferença.</li>
<li><strong>Reúna os documentos.</strong> Os principais são o atestado de pena, o relatório de conduta e, conforme o caso, laudos médicos, certidões de nascimento dos filhos e certificados de estudo.</li>
<li><strong>Apresente o pedido ao juízo da execução.</strong> Indique o artigo e o inciso do decreto que se aplicam ao caso.</li>
<li><strong>Acompanhe a decisão.</strong> O Ministério Público e a defesa são ouvidos antes de o juiz decidir.</li>
</ol>
<p>Quem não pode pagar por advogado pode procurar gratuitamente a Defensoria Pública.</p>

<h3>Ainda dá para pedir o indulto de 2025?</h3>
<p>Sim, para quem já cumpria todos os requisitos do {ext(D12790,'Decreto nº 12.790/2025')} em 25 de dezembro de 2025. O texto não fixa prazo final para o pedido. Além disso, o {ext(TESES139,'Superior Tribunal de Justiça (STJ) entende')} que a decisão judicial apenas declara o direito de quem preencheu as condições do decreto.</p>
<p>Quem só completou o tempo de pena depois dessa data deve verificar as regras de 2026.</p>

<h3>E se o pedido for negado?</h3>
<p>Cabe agravo em execução, previsto no art. 197 da {ext(LEP,'Lei de Execução Penal')}. O prazo é de 5 dias, conforme a {ext(SUM700,'Súmula 700 do STF')}. Por isso, a decisão deve ser analisada logo após a intimação.</p>

<h2>O indulto limpa a ficha?</h2>
<p>Não. O indulto extingue a pena, mas a condenação continua produzindo outros efeitos, como a possibilidade de caracterizar reincidência e o dever de reparar o dano. É o que decorre da {ext(SUM631,'Súmula 631 do STJ')}.</p>
<p>A multa merece atenção própria. O decreto também permite perdoá-la em certas condições, inclusive quando a pessoa não tem capacidade econômica para pagar. A falta de pagamento não impede o indulto da pena de prisão.</p>

<h2>Cuidado com promessas de liberdade</h2>
<p>Ninguém pode garantir que uma pessoa será beneficiada antes da análise do processo e da decisão judicial. Desconfie de quem cobra para “colocar o nome na lista” do indulto.</p>
<p class="aviso">Conteúdo informativo, atualizado em 23 de dezembro de 2026. Não substitui a análise individual do caso.</p>""",
 lateral='Cada caso depende do processo de execução, do tempo de pena já cumprido e dos documentos. Converse com o escritório.',
 assunto='indulto e execução penal')

post_page(
 'homem-trans-gestante-salario-maternidade',
 'Homem trans que gestou tem direito ao salário-maternidade?',
 'Homem trans que deu à luz pode receber salário-maternidade? Veja o que diz a lei, os requisitos e o que fazer se o INSS criar obstáculos.',
 'Homens trans que gestam têm direito ao salário-maternidade?',
 'Entenda o que diz a lei e como se proteger.',
 'Direito previdenciário · Pessoas trans',
 'Publicado em 15 de dezembro de 2026',
 'capa-homem-trans-salario-maternidade',
 "Capa com o título 'Homens trans que gestam têm direito ao salário-maternidade?' e o logotipo do escritório Borba & Mangabeira Advocacia.",
 f'''<p class="abre">Na nossa avaliação, sim. O homem trans que gestou e deu à luz pode receber o salário-maternidade, desde que cumpra os requisitos previdenciários. O que dá origem ao benefício, nesse caso, é o parto.</p>
<p>Ainda assim, há relatos recentes de dificuldade para registrar o pedido no INSS quando os documentos já estão no gênero masculino. Entenda o que diz a lei e como se proteger.</p>

<h2>Por que esse direito existe?</h2>
<p>A Constituição fala em “licença à gestante” (art. 7º, XVIII). A capacidade de gestar não é exclusiva das mulheres.</p>
<p>É verdade que o art. 71 da {ext(L8213,'Lei nº 8.213/1991')} foi escrito no feminino e menciona a “segurada”. A leitura que defendemos considera a finalidade da norma: proteger quem passa pelo parto e a criança, com igualdade e sem discriminação.</p>
<p>A própria lei mostra que o benefício não é exclusivamente feminino. Desde 2013, o art. 71-A o garante ao “segurado ou segurada” que adota ou obtém guarda para adoção.</p>
<p>O Supremo Tribunal Federal (STF) também tem decisões relevantes. Elas não trataram especificamente do salário-maternidade, mas reforçam esse entendimento:</p>
<ul>
<li><strong>ADI 4.275 (2018):</strong> reconheceu o direito de alterar nome e gênero no registro civil sem cirurgia ou tratamento hormonal.</li>
<li><strong>{ext(ADPF787,'ADPF 787 (2024)')}:</strong> determinou o acesso pleno de pessoas trans à saúde e a adaptação dos sistemas do SUS. Também definiu o termo “parturiente/mãe” na Declaração de Nascido Vivo.</li>
</ul>

<h3>Quais são os requisitos?</h3>
<p>É preciso ter qualidade de segurado, ou seja, estar protegido pelo INSS na data do parto. O salário-maternidade não exige número mínimo de contribuições: a lei já dispensava empregados, domésticos e avulsos, e o STF afastou a exigência para as demais categorias ({ext(ADI2110,'ADI 2.110')}, 2024). Em regra, o benefício dura 120 dias.</p>

<h2>O INSS pode exigir a mudança de gênero no cadastro?</h2>
<p>Não. Nenhuma lei obriga um homem trans a voltar ao gênero feminino, mesmo temporariamente, para receber um benefício. A Administração Pública não pode criar requisitos que a lei não prevê, e limitação de sistema não é justificativa.</p>
<p>Ser pai e ter gestado não são informações incompatíveis. O Estado deve reconhecer as duas.</p>

<h3>Isso pode ser transfobia institucional?</h3>
<p>Pode. Ela ocorre quando normas, práticas ou sistemas de uma instituição restringem direitos de pessoas trans. Não é preciso que um servidor tenha intenção de discriminar.</p>
<p>Um formulário aparentemente neutro, que só admite parto de quem está registrado no feminino, pode produzir discriminação indireta. Quem deve se adaptar é o Estado.</p>

<h2>O que fazer se o INSS criar obstáculos?</h2>
<ol>
<li><strong>Não altere o cadastro sem antes buscar orientação.</strong> Você não é obrigado a abrir mão da sua identidade para exercer um direito.</li>
<li><strong>Peça a exigência por escrito</strong>, com a indicação do fundamento legal.</li>
<li><strong>Guarde as provas:</strong> protocolos, mensagens, telas do sistema e documentos da gestação e do parto.</li>
<li><strong>Registre uma reclamação</strong> na Ouvidoria.</li>
<li><strong>Procure ajuda jurídica</strong> na Defensoria Pública da União, que presta assistência gratuita a quem não pode pagar, ou com a advocacia de sua confiança.</li>
</ol>

<h3>Há prazo para o INSS responder?</h3>
<p>Sim, quando o próprio INSS paga o benefício. A {ext(L15415,'Lei nº 15.415/2026')} fixa até 30 dias a partir do requerimento. Descumprido o prazo, a concessão é automática e provisória, sujeita a análise posterior. Quem tem carteira assinada, em regra, recebe por meio da empresa.</p>

<h3>E se o problema continuar?</h3>
<p>Conforme o caso, é possível acionar a Justiça Federal, inclusive com pedido de urgência, ou impetrar mandado de segurança, que tem prazo de 120 dias. Também pode haver indenização por danos morais, a depender das provas. Quando a falha atinge várias pessoas, o Ministério Público Federal e a Defensoria podem atuar de forma coletiva.</p>
<p>Se você já aceitou alterar o cadastro para garantir o sustento da família, a responsabilidade pela barreira não é sua. Vale buscar orientação sobre como proteger seus direitos.</p>

<h2>Precisa de orientação?</h2>
<p>Cada situação depende dos documentos e da condição previdenciária de quem faz o pedido. Em caso de dúvida, o escritório Borba &amp; Mangabeira Advocacia está à disposição para prestar esclarecimentos.</p>
<p class="aviso">Conteúdo informativo, atualizado em 15 de dezembro de 2026. Não substitui a análise individual do caso.</p>''')

# ---------- Contato ----------
cont = ph('Contato','Fale com a gente.','Atendemos presencialmente em Brasília e on-line em todo o país, sempre com hora marcada.',[('contato.html','Contato')]) + f'''
<section><div class="w ct" style="margin-top:0">
  <dl>
    <div class="pc"><dt>Dr. Gabriel V. Borba</dt><dd><a href="https://wa.me/5561992426050" target="_blank" rel="noopener">(61) 99242-6050</a></dd><dd><a href="mailto:gabrielborba.adv@outlook.com">gabrielborba.adv@outlook.com</a></dd></div>
    <div class="pc"><dt>Dr. Álvaro A. C. Mangabeira</dt><dd><a href="https://wa.me/5561992066060" target="_blank" rel="noopener">(61) 99206-6060</a></dd><dd><a href="mailto:alvaroadvogado@outlook.com">alvaroadvogado@outlook.com</a></dd></div>
    <div><dt>Onde atuamos</dt><dd>Atendimento presencial em Brasília/DF, mediante agendamento, e on-line para clientes de qualquer parte do país. Atuação em todo o território nacional, inclusive perante os tribunais superiores.</dd></div>
    <div><dt>Instagram</dt><dd><a href="{IG}" target="_blank" rel="noopener">@borbamangabeiradvocacia</a></dd></div>
    <div><a class="btn d" href="{WA}" target="_blank" rel="noopener">Agendar consulta</a></div>
  </dl>
  <div>
    <div class="hrs"><h3>Horário de atendimento</h3><div><span>Segunda a quinta</span><strong>10h às 19h</strong></div><div><span>Sexta-feira</span><strong>11h às 16h</strong></div><div><span>Plantão (flagrante e direitos humanos)</span><strong>24h</strong></div></div>
    {PLANTAO.replace('class="plantao"','class="plantao" style="margin-top:24px"')}
  </div>
</div></section>
<section class="dark"><div class="w"><span class="lab">Atendimento</span><h2>Como funciona</h2>{STEPS}</div></section>'''
page('contato.html','Contato','Contatos da Borba & Mangabeira Advocacia: WhatsApp e e-mail dos sócios, horários de atendimento e plantão 24h.','contato.html',cont,
 'Página de contato de um escritório de advocacia com WhatsApp e e-mail dos sócios, horário de atendimento, plantão 24 horas e etapas do atendimento. Visual sóbrio em azul quase preto, off-white e bege.')
print('ok', sorted(f for f in os.listdir(OUT) if f.endswith('.html')))
