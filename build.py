#!/usr/bin/env python3
"""Gera o site estático da Miletus (index, servicos, portfolio e fichas).
Toda a copy fica neste arquivo. Para alterar texto: edite aqui e rode `python3 build.py`.
"""
import os
from html import escape
from galerias import GALERIAS
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = "assets/img/"
LOGOS = sorted(f for f in os.listdir(os.path.join(HERE, "assets/logos")) if f.endswith(".png"))
WHATS = "https://wa.me/5527992817520"
TEL, MAIL = "(27) 99281-7520", "vinicius@miletus.eng.br"
FIXO = "(27) 2142-5758"
FORM_ENDPOINT = os.environ.get("MILETUS_FORM_ENDPOINT", "").strip()

def telefones():
    return (f'<a href="tel:+552721425758" aria-label="Telefone fixo {FIXO}">{FIXO}</a>',
            f'<a href="tel:+5527992817520" aria-label="Celular {TEL}">{TEL}</a>')

# ----------------------------------------------------------------- conteúdo
NUMS = [("+6.700", "m²", "de pontes projetadas"), ("+17.000", "m²", "de contenções projetadas"),
        ("+7.800", "m²", "de edificações projetadas"), ("+40", "", "barragens atendidas"),
        ("+17", "hm³", "de água reservada em barragens")]

SERVICOS = [
    dict(slug="estudos-e-projetos", nome="Estudos e projetos", frase="Projeto completo, pronto para licitar a obra.",
         desc="Da viabilidade ao executivo, com fundação, contenção e drenagem definidas a partir das condições reais do terreno.",
         img="svc-passarela-1920.jpg",
         entregas=["Estudos de viabilidade e topografia com drone", "Investigações geotécnicas", "Estudos hidrológicos e análises de estabilidade",
                   "Projetos de pontes, viadutos, contenções, rodovias e barragens", "Projetos básico e executivo em 3D e BIM",
                   "Quantitativos, orçamento e cronograma", "Estudos fundiários e licenciamento ambiental"]),
    dict(slug="engenharia-do-proprietario", nome="Engenharia do proprietário", frase="Acompanhamento técnico independente da obra.",
         desc="Supervisão em campo de materiais, métodos e cronograma, com solução de engenharia quando a obra encontra uma condição não prevista no projeto.",
         img="06_execucao-perfis-metalicos-em-balanco.jpg",
         entregas=["Validação e certificação técnica de projetos", "Supervisão da construção e do cronograma", "Controle tecnológico e ensaios",
                   "Readequação de projeto em obra", "Relatórios de inspeção", "Laudo de Barragem Construída para a Licença de Operação"]),
    dict(slug="consultoria-tecnica-civil", nome="Consultoria técnica civil", frase="Laudo conclusivo sobre estruturas existentes.",
         desc="Avaliação de pontes, edificações e estruturas em operação com inspeção, ensaios e modelagem estrutural completa.",
         img="ponte-santa-maria-vista-superior.webp",
         entregas=["Inspeções e perícias técnicas", "Ensaios não destrutivos", "Avaliação e modelagem estrutural", "Projeto de reforço",
                   "Análise de reinvestimento", "Projetos estruturais de edificações"]),
    dict(slug="apoio-a-construtoras", nome="Apoio a construtoras e consultorias", frase="Escopo técnico completo no seu contrato.",
         desc="Geotecnia, barragens, pontes e contenções assumidas por completo no contrato, da proposta à supervisão em campo.",
         img="06_execucao-armacao-contrafortes.jpg",
         entregas=["Projetos para propostas e licitações, inclusive RDC e contratações integradas",
                   "Projetos executivos de contenções e obras de arte especiais", "Supervisão e inspeções em campo", "Equipe técnica local"]),
    dict(slug="seguranca-de-barragens", nome="Segurança de barragens", frase="Barragem com a documentação de segurança em dia.",
         desc="Inspeções, planos de segurança e de emergência e análise da instrumentação, com a documentação da fiscalização sempre atualizada.",
         img="svc-dalmacio-1920.jpg",
         entregas=["Plano de Segurança de Barragens (PSB) e revisão periódica", "Plano de Ação Emergencial (PAE e PAEBM)", "Estudos de dam break",
                   "Inspeções regulares e especiais", "Análise de instrumentação e de comportamento"]),
]

SETORES = [("Infraestrutura", "setor-infraestrutura.jpg"), ("Rodoviário", "setor-rodoviario.jpg"),
           ("Construtoras", "setor-construtoras.jpg"), ("Consultorias", "setor-consultorias.jpg"),
           ("Energia", "setor-energia.jpg"), ("Mineração", "mineracao-mina-ceu-aberto.jpg")]

# Pictogramas em uma grade comum de 24 unidades.
SECTOR_PATHS = {
    "Infraestrutura": ("M5 21V5", "M19 21V5", "M2 16h20", "M5 6q7 13 14 0", "M9 11v5 M15 11v5"),
    "Rodoviário": ("M3 21 8 3", "M21 21 16 3", "M12 4v3", "M12 10v4", "M12 17v4"),
    "Construtoras": ("M3 21h18", "M6 21V7 M11 21V3", "M3 7l8-4 9 4H3", "M17 7v5q0 3 3 2"),
    "Consultorias": ("M5 3h10l4 4v14H5z", "M14 3v5h5", "M8 12h7", "M8 16h5"),
    "Energia": ("M14 2 4 14h7l-1 8 10-13h-7z",),
    "Mineração": ("M2 20 9 7l4 7", "M12 16l4-7 6 11", "M22 20H2", "M7 11l2 2 2-2"),
}

def sector_chip(name):
    strokes = ''.join(
        f'<path class="sector-stroke" pathLength="1" d="{path}" style="--delay:{i * 95}ms"/>'
        for i, path in enumerate(SECTOR_PATHS[name])
    )
    accents = ''
    if name == "Energia":
        strokes = f'<g class="sector-bolt">{strokes}</g>'
        accents = '<path class="sector-sparks" d="M4 6 2.5 4.5 M19 5l1.5-1.5 M20 16l1.8 1 M4 18l-1.5 1"/>'
    icon = f'<svg class="sector-icon" viewBox="0 0 24 24" aria-hidden="true">{strokes}{accents}</svg>'
    return f'<div class="sector-chip">{icon}<span>{name}</span></div>'

# Imagens de banco (Wikimedia Commons). As licenças CC BY / CC BY-SA exigem crédito: ver creditos.html.
CREDITOS = [
    ("Setor Infraestrutura", "Zhijiang Bridge", "Charlie fong", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Zhijiang_Bridge.jpg"),
    ("Setor Rodoviário", "Cruzamento da Rodovia dos Bandeirantes na SP 101", "Ana Perugini", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Cruzamento_da_Rodovia_dos_Bandeirantes_na_SP_101_(8021079016).jpg"),
    ("Setor Construtoras", "Tower crane rising at hollywoodHUB construction site", "PortlandAppraisalBlog", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Tower_crane_rising_at_hollywoodHUB_construction_site,_Portland,_Oregon.jpg"),
    ("Setor Consultorias", "Mayhew levee repair inspection", "U.S. Army Corps of Engineers", "Domínio público", "https://commons.wikimedia.org/wiki/File:Mayhew_levee_repair_inspection_(16142964469).jpg"),
    ("Setor Energia", "Usina Hidrelétrica de Itá", "LeonardoG", "Domínio público", "https://commons.wikimedia.org/wiki/File:Usina_It%C3%A1.jpg"),
]

OBRAS = [
    dict(slug="ponte-santa-maria-do-doce", tipo="Ampliação de ponte", nome="Ponte do Rio Santa Maria do Doce",
         destaque="86 m de extensão, sem demolição", local="São Roque do Canaã (ES)",
         contratante="AMF Engenharia, para a Prefeitura de São Roque do Canaã · 2024–2025",
         nums=[("86", "m", "de extensão"), ("978", "m²", "de tabuleiro"), ("11,30", "m", "de largura")],
         contexto="Ponte em arco dos anos 1940 que precisava ser alargada.",
         entrega="Inspeção e ensaios da estrutura existente e projeto de ampliação em estrutura mista de aço e concreto.",
         resultado="Ponte ampliada sem demolição."),
    dict(slug="entorno-sao-dalmacio", tipo="Urbanização e obras de arte", nome="Entorno da Barragem São Dalmácio",
         destaque="126,5 m de passarela estaiada", local="São Roque do Canaã (ES)",
         contratante="Prefeitura de São Roque do Canaã · 2024–2025",
         nums=[("126,5", "m", "de passarela estaiada"), ("7,5", "km", "de vias"), ("8.878", "m²", "de contenções")],
         contexto="Urbanizar o entorno do reservatório da nova barragem.",
         entrega="Passarela estaiada, ponte rodoviária, contenções e vias, num único projeto.",
         resultado="Todo o entorno resolvido num só contrato."),
    dict(slug="barragem-piraque-acu", tipo="Consultoria em obra", nome="Barragem do Rio Piraquê-Açu",
         destaque="Vazão de projeto de 351 para 580 m³/s", local="Aracruz (ES)", contratante="Concremat, para a SEAG-ES · 2026",
         nums=[("351 → 580", "m³/s", "de vazão de projeto"), ("4", "", "módulos de vertedouro"), ("2026", "", "obra concluída")],
         contexto="Uma cheia durante a obra indicou vazão de projeto subestimada.",
         entrega="Novo estudo hidrológico e readequação do vertedouro em campo.",
         resultado="Vertedouro ampliado sem interromper a execução."),
    dict(slug="barragem-sao-dalmacio", tipo="Projeto e supervisão", nome="Barragem São Dalmácio",
         destaque="309.902 m³ de reservatório", local="São Roque do Canaã (ES)", contratante="Prefeitura de São Roque do Canaã · 2022–2026",
         nums=[("12", "m", "de altura"), ("309.902", "m³", "de reservatório"), ("52", "dias", "de projeto, num prazo de 90")],
         contexto="Viabilizar a barragem e acompanhar a construção até a Licença de Operação.",
         entrega="Estudo de viabilidade, projeto executivo e supervisão da obra.",
         resultado="Projeto entregue antes do prazo contratual e barragem concluída."),
    dict(slug="hospital-jayme-dos-santos-neves", tipo="Avaliação estrutural", nome="Hospital Estadual Jayme dos Santos Neves",
         destaque="31.833 m² avaliados", local="Serra (ES)", contratante="AEBES, para a SESA-ES · 2022–2023",
         nums=[("31.833", "m²", "avaliados"), ("7", "", "blocos modelados"), ("144", "", "ensaios")],
         contexto="Avaliar a segurança estrutural de um hospital em funcionamento.",
         entrega="Inspeção, ensaios, modelagem dos sete blocos e proposta de reforço.",
         resultado="Laudo conclusivo, sem interromper a operação do hospital."),
    dict(slug="barragens-mucurici", tipo="Projeto básico e executivo", nome="Barragens de Mucurici",
         destaque="Três barragens projetadas", local="Mucurici (ES)", contratante="Prefeitura de Mucurici · 2022–2023",
         nums=[("3", "", "barragens projetadas"), ("2,86 mi", "m³", "de volume total"), ("80,3", "ha", "de área de inundação")],
         contexto="Desenvolver os projetos das barragens de Itabaiana, Polo I e Polo II.",
         entrega="Levantamentos e estudos de campo, projetos dos barramentos e reservatórios e projeto de uma ponte sobre o vertedouro de Itabaiana.",
         resultado="Projetos básicos e executivos de uma barragem de concreto e duas barragens de terra compactada."),
    dict(slug="barragem-moacir-avidos", tipo="Projeto básico e executivo", nome="Barragem de Moacir Avidos",
         destaque="95 m de comprimento do barramento", local="Governador Lindenberg (ES)",
         contratante="Prefeitura de Governador Lindenberg · 2023–2024",
         nums=[("95", "m", "de comprimento"), ("31.268", "m³", "de maciço projetado"), ("2,21", "ha", "de área de inundação")],
         contexto="Projetar uma barragem de terra compactada de múltiplo uso no distrito de Moacir Avidos.",
         entrega="Levantamentos, sondagens, estudo de alternativas e projetos de terraplenagem e extravasor.",
         resultado="Projeto básico e executivo da solução selecionada para o barramento."),
]
OBRAS_HOME = ["ponte-santa-maria-do-doce", "entorno-sao-dalmacio", "barragem-piraque-acu"]
REGISTROS = [
    ("barragens-marilandia", "Supervisão de barragens rurais em Marilândia"),
    ("ribeirao-floresta", "Inspeção na Barragem Ribeirão–Floresta"),
]

# ----------------------------------------------------------------- componentes
ARROW = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M12 5l7 7-7 7"/></svg>'

def head(title, desc, root):
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/style.css"><link rel="stylesheet" href="{root}assets/theme-p2.css"></head><body>'''

def header(root, ativo):
    links = [("Home", "index.html"), ("Serviços", "servicos.html"), ("Obras", "portfolio.html"), ("Empresa", "index.html#empresa"), ("Contato", "index.html#contato")]
    li = ''.join(f'<li><a href="{root}{h}"{" class=on" if n == ativo else ""}>{n}</a></li>' for n, h in links)
    lis = [f'<li><a href="{root}{h}"{" class=on" if n == ativo else ""}>{n}</a></li>' for n, h in links]
    return f'''<header class="top"><div class="wrap bar">
<div class="lside"><nav class="nl"><ul>{''.join(lis[:2])}</ul></nav></div>
<a href="{root}index.html" class="logo"><img src="{root}assets/logo-h-dark.png" alt="Miletus Engenharia"></a>
<div class="nr"><nav><ul>{''.join(lis[2:4])}</ul></nav></div>
<button class="burger" aria-label="Abrir menu" aria-controls="menu-mobile" aria-expanded="false"><span></span><span></span><span></span></button></div>
<nav class="mmenu" id="menu-mobile" aria-label="Menu principal"><ul>{''.join(lis)}</ul></nav></header><main id="conteudo">'''

def footer(root):
    links = [("Home", "index.html"), ("Serviços", "servicos.html"), ("Obras", "portfolio.html"), ("Empresa", "index.html#empresa"), ("Contato", "index.html#contato")]
    li = ''.join(f'<li><a href="{root}{h}">{n}</a></li>' for n, h in links)
    fixo, celular = telefones()
    return f'''</main><footer class="foot"><div class="wrap fgrid"><img class="flogo" src="{root}assets/logo-h-dark.png" alt="Miletus Engenharia">
<ul class="fnav">{li}</ul><ul class="fcont"><li>{fixo}</li><li>{celular}</li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="{WHATS}" target="_blank" rel="noopener">WhatsApp</a></li></ul></div>
<div class="wrap fbase">© Miletus Engenharia · <a href="{root}creditos.html">Créditos das imagens</a></div></footer><script src="{root}assets/main.js"></script></body></html>'''

def eyebrow(t): return f'<p class="eyebrow">{t}</p>'
def ncards(ns, cls=""):
    return f'<div class="ncards {cls}">' + ''.join(f'<div class="nc"><b>{v}{f"<i>{u}</i>" if u else ""}</b><span>{t}</span></div>' for v, u, t in ns) + '</div>'
def svc_tile(s, root=""):
    return (f'<a class="tile" href="{root}servicos.html#{s["slug"]}"><img src="{root}{IMG}{s["img"]}" alt="" loading="lazy"><span class="shade"></span>'
            f'<h3>{s["nome"]}</h3><span class="more">Ver o serviço {ARROW}</span></a>')
def obra_card(o, root=""):
    capa = GALERIAS[o["slug"]][0][0]
    return (f'<a class="ocard" href="{root}obras/{o["slug"]}.html"><div class="ophoto"><img src="{root}{IMG}{capa}" alt="" loading="lazy"><span class="shade"></span>'
            f'<div class="otxt"><p class="eyebrow light">{o["tipo"]}</p><h3>{o["nome"]}</h3><p class="odest">{o["destaque"]} · {o["local"]}</p>'
            f'<span class="more">Ver a ficha da obra {ARROW}</span></div></div></a>')
# Títulos que se alternam sobre o vídeo da home.
HERO_TITULOS = [
    "Segurança e rigor técnico <br>para <em>grandes estruturas.</em>",
    "Sua obra entregue com <br><em>segurança e precisão.</em>",
    "Engenharia consultiva <br>para pontes, contenções, <br>barragens e <em>infraestrutura.</em>",
]

def hero_slider():
    titulos = ''.join(
        f'<span class="slide{" on" if i == 0 else ""}" aria-hidden="{"false" if i == 0 else "true"}"><span>{titulo}</span></span>'
        for i, titulo in enumerate(HERO_TITULOS)
    )
    barras = ''.join(
        f'<button type="button" class="bar-i{" on" if i == 0 else ""}" data-i="{i}" '
        f'aria-label="Título {i + 1} do banner" aria-pressed="{"true" if i == 0 else "false"}"><i></i></button>'
        for i in range(len(HERO_TITULOS))
    )
    return f'''<section class="hero2" aria-label="Apresentação da Miletus">
<video class="hero-video" src="assets/video/hero-miletus.mp4" poster="assets/video/hero-poster.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video>
<span class="layer" aria-hidden="true"></span>
<div class="wrap stxt"><h1 class="big hero-headlines">{titulos}</h1>
<p class="lead">Projeto e supervisão de obras de grande porte.</p>
<div class="hcta"><a class="btn" href="#contato">Falar com um especialista</a></div></div>
<div class="bars" role="group" aria-label="Títulos do banner">{barras}</div>
<a class="mouse" href="#numeros" aria-label="Rolar para baixo"></a></section>'''

def page_hero(label, title, sub, img, root=""):
    return (f'<section class="phero"><img src="{root}{IMG}{img}" alt=""><span class="layer"></span><div class="wrap">'
            f'<h1>{title}</h1><p class="lead">{sub}</p></div></section>')

def form():
    opts = ''.join(f'<option>{s["nome"]}</option>' for s in SERVICOS)
    action = escape(FORM_ENDPOINT or f"mailto:{MAIL}", quote=True)
    enctype = '' if FORM_ENDPOINT else ' enctype="text/plain"'
    button = "Enviar mensagem" if FORM_ENDPOINT else "Abrir no e-mail"
    return f'''<form class="cform" action="{action}" method="post"{enctype}><div class="frow"><label>Nome<input name="Nome" autocomplete="name" required></label><label>E-mail<input name="E-mail" type="email" autocomplete="email" required></label></div>
<div class="frow"><label>Telefone<input name="Telefone" type="tel" autocomplete="tel"></label><label>Empresa<input name="Empresa" autocomplete="organization"></label></div>
<label>Serviço<select name="Serviço"><option value="">Selecione</option>{opts}</select></label><label>Mensagem<textarea name="Mensagem" rows="5"></textarea></label>
<button class="btn" type="submit">{button}</button><p class="form-status" role="status"></p></form>'''

# ----------------------------------------------------------------- páginas
def index():
    serv = ''.join(svc_tile(s) for s in SERVICOS)
    set_ = ''.join(sector_chip(name) for name, _ in SETORES)
    obras = ''.join(obra_card(next(o for o in OBRAS if o["slug"] == s)) for s in OBRAS_HOME)
    logos = ''.join(f'<span class="lg"><img src="assets/logos/{f}" alt="" loading="lazy"></span>' for f in LOGOS)
    fixo, celular = telefones()
    return head("Miletus Engenharia | Pontes, contenções, barragens e infraestrutura",
                "Engenharia consultiva para pontes, contenções, barragens e infraestrutura: projeto, supervisão de obra e segurança de estruturas.", "") + header("", "Home") + f'''
{hero_slider()}

<section class="sec warm tight" id="numeros"><div class="wrap">{ncards(NUMS, "n5")}</div></section>

<section class="sec" id="servicos"><div class="wrap"><div class="shead"><div>{eyebrow("O que entregamos")}<h2>Nossos <b>serviços</b></h2><p class="sub">O que cada serviço entrega para a sua obra.</p></div>
<a class="btn ghost" href="servicos.html">Ver todos os serviços</a></div><div class="tiles5">{serv}</div></div></section>

<section class="sectors warm topo"><div class="sector-copy"><div>{eyebrow("Onde atuamos")}<h2>Segmentos <b>que atuamos</b></h2><p class="sub">Atuação técnica em diferentes segmentos de infraestrutura.</p></div><div class="sector-grid">{set_}</div></div><div class="sector-photo"><img src="{IMG}corrego-da-raiz-terraplenagem.webp" alt="Vista aérea da terraplenagem da barragem Córrego da Raiz 4, em Marilândia" loading="lazy"></div></section>

<section class="sec" id="obras"><div class="wrap"><div class="shead"><div>{eyebrow("Portfólio")}<h2>Obras de <b>referência</b></h2></div></div>
<div class="ogrid">{obras}</div><div class="works-action"><a class="btn" href="portfolio.html">Ver todas as obras {ARROW}</a></div></div></section>

<section class="sec warm about" id="empresa"><img class="colgraf-logo" src="assets/coluna.png" alt="" aria-hidden="true"><div class="about-photo"><img src="{IMG}team-1920.jpg" alt="Equipe da Miletus Engenharia em obra" loading="lazy"></div><div class="wrap split">
<div class="stext">{eyebrow("Quem somos")}<h2>Grandes estruturas pedem <b>engenharia à altura.</b></h2><p class="lead">Rigor técnico e segurança em cada decisão, do primeiro cálculo à última inspeção.</p>
<p>Com mais de dez anos de experiência em barragens e projetos estruturais, levamos aos nossos clientes precisão nas soluções, previsibilidade de custo e prazo e a confiança de uma estrutura bem resolvida.</p>
<a class="btn" href="#contato">Conheça a Miletus</a></div></div></section>

<section class="sec clients"><div class="wrap"><div class="shead"><div>{eyebrow("Clientes")}<h2>Quem confia <b>na gente</b></h2></div></div></div>
<div class="loop"><div class="track">{logos}{logos}</div></div></section>

<section class="contact" id="contato"><div class="contact-photos">
<img src="{IMG}piraque-acu-reservatorio.webp" alt="Vertedouro e reservatório da Barragem do Rio Piraquê-Açu" loading="lazy">
<img src="{IMG}ponte-santa-maria-ampliada.webp" alt="Vista aérea da ponte ampliada sobre o Rio Santa Maria do Doce" loading="lazy"></div>
<div class="cbody">{eyebrow("Contato")}<h2>Fale com um <b>especialista</b></h2><p class="sub">Conte qual é a estrutura e em que momento está a obra.</p>{form()}
<div class="direct contact-numbers">{fixo}{celular}<a href="{WHATS}" target="_blank" rel="noopener">WhatsApp</a></div>
</div></section>
''' + footer("")

def servicos():
    tabs = ''.join(f'<a role="tab" href="#{s["slug"]}" data-tab="{s["slug"]}">{s["nome"]}</a>' for s in SERVICOS)
    panels = ''
    for i, s in enumerate(SERVICOS, 1):
        ent = ''.join(f'<li>{e}</li>' for e in s["entregas"])
        panels += (f'<article class="panel" id="{s["slug"]}" role="tabpanel"><div class="pimg"><img src="{IMG}{s["img"]}" alt="{s["nome"]}"></div>'
                   f'<div class="ptxt"><p class="eyebrow">{i:02d}</p><h2>{s["nome"]}</h2><p class="frase">{s["frase"]}</p><p class="desc">{s["desc"]}</p>'
                   f'<h4 class="eyebrow">Entregas</h4><ul class="ent">{ent}</ul><a class="btn" href="index.html#contato">Falar com um especialista</a></div></article>')
    return (head("Serviços | Miletus Engenharia", "O que cada serviço da Miletus entrega para a sua obra.", "") + header("", "Serviços")
            + page_hero("Serviços", "Serviços", "O que cada serviço entrega para a sua obra.", "p09-1920.jpg")
            + f'<section class="sec"><div class="wrap"><div class="tabs" role="tablist">{tabs}</div>{panels}</div></section>' + footer(""))

def portfolio():
    cards = ''.join(obra_card(o) for o in OBRAS)
    registros = ''.join(f'<article><h3>{nome}</h3>{galeria(slug, nome, lazy=True)}</article>' for slug, nome in REGISTROS)
    return (head("Obras | Miletus Engenharia", "Projetos e supervisões da Miletus em pontes, contenções, edificações e barragens.", "") + header("", "Obras")
            + page_hero("Obras", "Obras", "Projetos e supervisões da Miletus em pontes, contenções, edificações e barragens.", "hero-piraque-1920.jpg")
            + f'<section class="sec"><div class="wrap"><div class="ogrid">{cards}</div></div></section>'
            + f'<section class="sec warm registros"><div class="wrap"><h2>Registros <b>de campo</b></h2>'
              f'<div class="registros-grid">{registros}</div><div class="cta"><a class="btn" href="index.html#contato">Falar com um especialista</a></div></div></section>'
            + footer(""))

def galeria(slug, nome, root="", lazy=False):
    itens = GALERIAS[slug]
    id_view = f"fotos-{slug}"
    slides = []
    for i, (arquivo, legenda) in enumerate(itens):
        url = f"{root}{IMG}{arquivo}"
        source = f'src="{url}" class="on"' if i == 0 else f'data-src="{url}" aria-hidden="true"'
        if i == 0 and lazy:
            source += ' loading="lazy"'
        slides.append(f'<img {source} alt="{escape(legenda, quote=True)}" decoding="async">')
    nav = ''
    if len(itens) > 1:
        nav = (f'<div class="gnav"><button type="button" class="gprev" aria-controls="{id_view}" aria-label="Imagem anterior">‹</button>'
               f'<button type="button" class="gnext" aria-controls="{id_view}" aria-label="Próxima imagem">›</button>'
               f'<span class="gcount" aria-live="polite" aria-atomic="true">01 / {len(itens):02d}</span></div>')
    return (f'<figure class="gallery" aria-label="Galeria de {escape(nome, quote=True)}">'
            f'<div class="gview" id="{id_view}">{"".join(slides)}</div>{nav}'
            f'<figcaption class="gcaption">{escape(itens[0][1])}</figcaption></figure>')

def ficha(o):
    r = "../"
    return (head(f'{o["nome"]} | Miletus Engenharia', f'{o["tipo"]}: {o["destaque"]}.', r) + header(r, "Obras")
            + f'''<section class="sec ficha"><div class="wrap"><a class="back" href="{r}portfolio.html">← Obras</a>
<div class="fgrid2">{galeria(o["slug"], o["nome"], r)}
<div class="finfo"><p class="eyebrow">{o["tipo"]}</p><h1>{o["nome"]}</h1><p class="fmeta">{o["contratante"]}</p><p class="fmeta">{o["local"]}</p>
{ncards(o["nums"], "n3")}</div></div>
<div class="cer"><div><p class="eyebrow">Contexto</p><p>{o["contexto"]}</p></div><div><p class="eyebrow">Entrega</p><p>{o["entrega"]}</p></div>
<div><p class="eyebrow">Resultado</p><p>{o["resultado"]}</p></div></div>
<div class="cta"><a class="btn" href="{r}index.html#contato">Falar com um especialista</a></div></div></section>''' + footer(r))

def creditos():
    rows = ''.join(f'<li><b>{u}</b> · {t}, por {a} ({l}) · <a href="{h}" target="_blank" rel="noopener">fonte</a></li>' for u, t, a, l, h in CREDITOS)
    return (head("Créditos das imagens | Miletus Engenharia", "Créditos das imagens de banco usadas no site.", "") + header("", "")
            + f'<section class="sec"><div class="wrap"><h1 class="ctitle">Créditos das imagens</h1><ul class="creds">{rows}</ul></div></section>' + footer(""))

def write(path, html):
    # Acentos viram entidades HTML (&#233; etc.): o texto aparece certo em qualquer navegador/editor,
    # mesmo que o arquivo seja aberto com a codificação errada.
    safe = html.encode("ascii", "xmlcharrefreplace").decode("ascii")
    with open(os.path.join(HERE, path), "w", encoding="utf-8") as f: f.write(safe)

write("index.html", index())
write("servicos.html", servicos())
write("portfolio.html", portfolio())
write("creditos.html", creditos())
for o in OBRAS: write(f"obras/{o['slug']}.html", ficha(o))
print("ok:", 4 + len(OBRAS), "páginas")
