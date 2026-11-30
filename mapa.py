"""Pontos de interesse e montagem do mapa de Florianopolis."""

from html import escape

import folium
from flask import url_for


LOCAIS = [
    {
        "nome": "Ponte Hercílio Luz",
        "imagem": "imagens/ponte-hercilio-luz.jpg",
        "latitude": -27.5928,
        "longitude": -48.5661,
        "descricao": "Um dos maiores cartões-postais de Florianópolis. Inaugurada em 1926, a ponte suspensa liga a Ilha de Santa Catarina ao continente e pode ser apreciada de vários mirantes da região central.",
        "endereco": "Centro, Florianópolis - SC",
    },
    {
        "nome": "Lagoa da Conceição",
        "imagem": "imagens/lagoa-da-conceicao.jpg",
        "latitude": -27.6054,
        "longitude": -48.4617,
        "descricao": "Região conhecida pela lagoa, pelas dunas e por uma grande variedade de restaurantes, cafés e atividades ao ar livre. É um bom ponto de partida para explorar o leste da ilha.",
        "endereco": "Lagoa da Conceição, Florianópolis - SC",
    },
    {
        "nome": "Praia da Joaquina",
        "imagem": "imagens/praia-da-joaquina.jpg",
        "latitude": -27.6295,
        "longitude": -48.4445,
        "descricao": "Praia famosa pelas ondas e pelas dunas, onde visitantes podem caminhar e praticar sandboard. A faixa de areia é extensa e conta com estrutura para receber visitantes.",
        "endereco": "Praia da Joaquina, Florianópolis - SC",
    },
    {
        "nome": "Ilha do Campeche",
        "imagem": "imagens/ilha-do-campeche.jpg",
        "latitude": -27.6969,
        "longitude": -48.4672,
        "descricao": "Ilha de águas claras, trilhas e patrimônio arqueológico. O acesso é feito por embarcações autorizadas, com visita controlada para preservar o ambiente natural.",
        "endereco": "Ilha do Campeche, Florianópolis - SC",
    },
    {
        "nome": "Mercado Público de Florianópolis",
        "imagem": "imagens/mercado-publico.jpg",
        "latitude": -27.5978,
        "longitude": -48.5496,
        "descricao": "Edifício histórico no centro da cidade, com bancas, restaurantes e bares. É um lugar tradicional para conhecer a culinária e o cotidiano da capital catarinense.",
        "endereco": "R. Jerônimo Coelho, 60 - Centro, Florianópolis - SC",
    },
    {
        "nome": "Santo Antônio de Lisboa",
        "imagem": "imagens/santo-antonio-de-lisboa.jpg",
        "latitude": -27.5088,
        "longitude": -48.5168,
        "descricao": "Bairro histórico de origem açoriana, conhecido pelas casas antigas, pela igreja, pelos restaurantes de frutos do mar e pelo pôr do sol na beira-mar.",
        "endereco": "Santo Antônio de Lisboa, Florianópolis - SC",
    },
    {
        "nome": "Praia Mole",
        "imagem": "imagens/praia-mole.jpg",
        "latitude": -27.6006,
        "longitude": -48.4258,
        "descricao": "Praia de mar aberto cercada por morros e vegetação nativa. Atrai surfistas e visitantes que procuram paisagens naturais no leste da ilha.",
        "endereco": "Rod. Jornalista Manoel de Menezes - Lagoa da Conceição, Florianópolis - SC",
    },
    {
        "nome": "Lagoinha do Leste",
        "imagem": "imagens/lagoinha-do-leste.jpg",
        "latitude": -27.7770,
        "longitude": -48.4850,
        "descricao": "Praia preservada dentro de uma área natural protegida, com lagoa e trilhas de acesso. O percurso exige preparo e é importante planejar a visita e levar água.",
        "endereco": "Parque Natural Municipal da Lagoinha do Leste, Florianópolis - SC",
    },
    {
        "nome": "Mirante do Morro da Cruz",
        "imagem": "imagens/mirante-do-morro-da-cruz.jpg",
        "latitude": -27.5833,
        "longitude": -48.5350,
        "descricao": "Mirante com vista panorâmica da região central, das pontes, da baía e de partes da ilha. É um dos pontos mais conhecidos para observar a cidade do alto.",
        "endereco": "Morro da Cruz, Florianópolis - SC",
    },
    {
        "nome": "Fortaleza de São José da Ponta Grossa",
        "imagem": "imagens/fortaleza-sao-jose-ponta-grossa.jpg",
        "latitude": -27.4328,
        "longitude": -48.5178,
        "descricao": "Fortificação do século XVIII que integrava o sistema de defesa da ilha. O conjunto histórico fica na região da Praia do Forte e oferece vista para o mar.",
        "endereco": "Praia do Forte, Florianópolis - SC",
    },
    {
        "nome": "Guarda do Embaú",
        "imagem": "imagens/guarda-do-embau.jpg",
        "latitude": -27.9027,
        "longitude": -48.5972,
        "descricao": "A Guarda do Embaú combina ondas conhecidas pelo surfe, a foz do Rio da Madre e paisagens de restinga e montanha. Foi reconhecida como a primeira Reserva Mundial de Surfe do Brasil e da América Latina; o lugar também atrai quem busca caminhadas e contato com a natureza.",
        "endereco": "Guarda do Embaú, Palhoça - SC",
    },
    {
        "nome": "Praia da Pinheira",
        "imagem": "imagens/praia-da-pinheira.jpg",
        "latitude": -27.8544,
        "longitude": -48.5971,
        "descricao": "A Pinheira tem trechos de mar mais calmo e uma forte tradição de pesca artesanal. Na região, visitantes encontram comércio e restaurantes, além de passeios de barco, caiaque e trilhas que conectam praias e mirantes.",
        "endereco": "Praia da Pinheira, Palhoça - SC",
    },
    {
        "nome": "Praia do Sonho",
        "imagem": "imagens/praia-do-sonho.jpg",
        "latitude": -27.8190,
        "longitude": -48.6102,
        "descricao": "A Praia do Sonho fica na costa sul de Palhoça e oferece uma paisagem de enseada, mar e ilhas ao largo. É uma parada para banho, caminhadas pela areia e para observar o litoral da região da Enseada de Brito.",
        "endereco": "Praia do Sonho, Palhoça - SC",
    },
    {
        "nome": "Ponta do Papagaio",
        "imagem": "imagens/ponta-do-papagaio.jpg",
        "latitude": -27.8520,
        "longitude": -48.5730,
        "descricao": "A Ponta do Papagaio é uma península costeira entre as praias do Sonho e da Pinheira, com enseadas, costões e trechos de vegetação preservada. A vista para as ilhas e o mar muda ao longo da orla, que também é procurada para banho e passeios.",
        "endereco": "Ponta do Papagaio, Palhoça - SC",
    },
    {
        "nome": "Praia de Fora",
        "imagem": "imagens/praia-de-fora.jpg",
        "latitude": -27.7430,
        "longitude": -48.6260,
        "descricao": "Na região da Enseada de Brito, a Praia de Fora tem uma paisagem de baía, morros verdes e construções baixas junto à orla. O cenário é mais sossegado e rende uma parada para caminhar e apreciar a costa de Palhoça.",
        "endereco": "Praia de Fora, Palhoça - SC",
    },
    {
        "nome": "Centro Histórico de São José",
        "imagem": "imagens/centro-historico-sao-jose.jpg",
        "latitude": -27.6155,
        "longitude": -48.6318,
        "descricao": "O Centro Histórico preserva casarios de origem açoriana dos séculos XVIII e XIX. Na caminhada pela região, vale observar a Igreja Matriz e a Praça Hercílio Luz, a Bica da Carioca, o Museu Histórico e o Theatro Adolpho Mello, em funcionamento desde 1854.",
        "endereco": "Centro Histórico, São José - SC",
    },
    {
        "nome": "Beira-Mar de São José",
        "imagem": "imagens/beira-mar-sao-jose.jpg",
        "latitude": -27.5970,
        "longitude": -48.6160,
        "descricao": "A Beira-Mar de São José é uma orla urbana voltada para a Baía Sul, com vista para Florianópolis. A estrutura inclui pista de caminhada, ciclovia, parque infantil, equipamentos de alongamento e o Centro Multiuso, reunindo lazer e atividades ao ar livre.",
        "endereco": "Beira-Mar, São José - SC",
    },
    {
        "nome": "Igreja de São Miguel Arcanjo",
        "imagem": "imagens/igreja-sao-miguel-arcanjo.jpg",
        "latitude": -27.4381,
        "longitude": -48.6322,
        "descricao": "A Igreja de São Miguel Arcanjo está ligada à antiga povoação açoriana de São Miguel, formada a partir de 1747. Ela integra o conjunto histórico da Vila de São Miguel, junto ao aqueduto e à antiga Carioca, e ajuda a contar a formação de Biguaçu.",
        "endereco": "São Miguel, Biguaçu - SC",
    },
    {
        "nome": "Praia de São Miguel",
        "imagem": "imagens/praia-de-sao-miguel.jpg",
        "latitude": -27.4590,
        "longitude": -48.6030,
        "descricao": "Com cerca de 1,65 km de extensão, a Praia de São Miguel tem águas geralmente tranquilas e estrutura de orla, incluindo trapiche e deck para caminhada. A região mantém atividades de pesca artesanal e esportes náuticos, com vista para a Ilha de Santa Catarina e as pontes ao longe.",
        "endereco": "Praia de São Miguel, Biguaçu - SC",
    },
    {
        "nome": "Caldas da Imperatriz",
        "imagem": "imagens/caldas-da-imperatriz.jpg",
        "latitude": -27.7150,
        "longitude": -48.7970,
        "descricao": "Caldas da Imperatriz é conhecida pelas fontes termais e pela história do antigo hospital termal criado por decreto de D. João VI em 1818. A visita imperial de 1845 deu origem ao nome atual; hoje, a região combina patrimônio histórico, banhos termais e paisagem de vale e Mata Atlântica.",
        "endereco": "Caldas da Imperatriz, Santo Amaro da Imperatriz - SC",
    },
]


class MapaTuristico:
    """Responsavel por montar o mapa a partir dos locais cadastrados."""

    def __init__(self, locais):
        # O atributo privado evita que a lista interna seja alterada diretamente.
        self.__locais = tuple(locais)

    def __adicionar_marcador(self, mapa, indice, local):
        """Cria e adiciona o marcador de um local ao mapa."""
        latitude = local["latitude"]
        longitude = local["longitude"]
        mais_info = url_for("detalhe_local", local_id=indice)
        rota = f"https://www.google.com/maps/dir/?api=1&destination={latitude},{longitude}"
        foto_url = url_for("static", filename=local["imagem"]) if local.get("imagem") else None
        foto_html = (
            f'<img src="{escape(foto_url)}" alt="Foto de {escape(local["nome"])}" '
            'style="display:block;width:220px;height:130px;object-fit:cover;border-radius:8px;margin-bottom:8px">'
            if foto_url else ""
        )
        popup = folium.Popup(
            foto_html +
            f'<strong>{escape(local["nome"])}</strong><br>'
            f'{escape(local["descricao"])}<br>'
            f'<span>Localizacao: {latitude}, {longitude}</span><br>'
            f'<a href="{escape(mais_info)}" target="_top" '
            'style="display:inline-block;margin:8px 6px 0 0;padding:7px 10px;background:#285260;color:white;border-radius:5px;text-decoration:none">'
            'Ver mais informações</a>'
            f'<a href="{escape(rota)}" target="_blank" rel="noopener" '
            'style="display:inline-block;margin:8px 0 0;padding:7px 10px;background:#548C92;color:white;border-radius:5px;text-decoration:none">'
            'Abrir rota</a>',
            max_width=3400,
        )
        tooltip = folium.Tooltip(
            f'<div style="width:220px">{foto_html}<strong>{escape(local["nome"])}</strong></div>',
            sticky=True,
            direction="top",
            opacity=0.98,
        )
        folium.Marker(
            [latitude, longitude], tooltip=tooltip, popup=popup
        ).add_to(mapa)

    def gerar_html(self):
        """Gera o HTML do mapa interativo e das acoes de cada marcador."""
        mapa_folium = folium.Map(location=[-27.62, -48.56], zoom_start=10, control_scale=True, max_bounds=True)
        mapa_folium.fit_bounds([[-27.93, -48.82], [-27.40, -48.38]])
        mapa_folium.options["minZoom"] = 9
        mapa_folium.options["maxZoom"] = 17

        for indice, local in enumerate(self.__locais, start=1):
            self.__adicionar_marcador(mapa_folium, indice, local)

        return mapa_folium.get_root().render()


def montar_mapa():
    """Mantem a funcao usada pelo Flask e delega a montagem para a classe."""
    return MapaTuristico(LOCAIS).gerar_html()
