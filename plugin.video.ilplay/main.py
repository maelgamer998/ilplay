# -*- coding: utf-8 -*-
"""
IL PLAY - add-on de video para Kodi (Matrix ou superior, Python 3).

Layout Smart TV forcado em todas as telas: menu lateral de
categorias sempre visivel, cards pequenos com capa/logo em grade
6x2, detalhes com capa grande e foco roxo/magenta. Menu classico
de pastas apenas como reserva se alguma tela falhar.

Versao 2.3.0: layout Smart TV novo (menu lateral + cards pequenos).
O add-on le os arquivos
da pasta conteudo/ do repositorio do IL PLAY:

    conteudo/lista.m3u    -> canais da TV ao Vivo (playlist M3U)
    conteudo/filmes.json  -> catalogo de filmes
    conteudo/series.json  -> catalogo de series (com episodios)

Atualizar o conteudo = trocar o arquivo no GitHub; nao precisa de
versao nova do add-on. Favoritos ficam salvos no perfil do add-on
(special://profile/addon_data/plugin.video.ilplay/favoritos.json) e
a Busca procura nos titulos carregados.

As telas ficam em resources/skins/Default/1080i/ (ilplay-home.xml,
ilplay-categoria.xml e ilplay-info.xml) e as imagens dos cards em
resources/skins/Default/media/.
"""

import json
import os
import re
import sys
import unicodedata
import urllib.request
from urllib.parse import parse_qsl, urlencode

import xbmc
import xbmcaddon
import xbmcgui
import xbmcplugin
import xbmcvfs

ADDON = xbmcaddon.Addon()
ADDON_ID = ADDON.getAddonInfo("id")
ADDON_PATH = ADDON.getAddonInfo("path")
HANDLE = int(sys.argv[1])
BASE_URL = sys.argv[0]

ICON = os.path.join(ADDON_PATH, "icon.png")
FANART = os.path.join(ADDON_PATH, "fanart.jpg")
LOGO = os.path.join(
    ADDON_PATH, "resources", "skins", "Default", "media", "logo.png"
)

# Pasta de conteudo no repositorio (GitHub Pages). E daqui que o
# add-on baixa a lista de canais e os catalogos ao abrir.
CONTEUDO_BASE = "https://maelgamer998.github.io/ilplay/conteudo/"
ARQUIVOS_CONTEUDO = {
    "tv": "lista.m3u",
    "filmes": "filmes.json",
    "series": "series.json",
}
TIMEOUT_DOWNLOAD = 8  # segundos

CATEGORIAS = [
    ("inicio", "Início", "Destaques do IL PLAY"),
    ("filmes", "Filmes", "Catálogo de filmes"),
    ("series", "Séries", "Catálogo de séries"),
    ("tv", "TV ao Vivo", "Canais ao vivo"),
    ("favoritos", "Favoritos", "Seus itens salvos"),
]


# ----------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------
def url_para(**kwargs):
    """Monta a URL de navegacao do add-on (plugin://...?acao=...)."""
    return "{}?{}".format(BASE_URL, urlencode(kwargs))


def normalizar(texto):
    """Minusculas sem acento, para a busca nao tropecar em acentos."""
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return texto.lower().strip()


def novo_item(titulo, descricao="", capa=""):
    item = xbmcgui.ListItem(label=titulo)
    arte = {"icon": ICON, "thumb": capa or ICON, "fanart": FANART,
            "poster": capa or ICON}
    item.setArt(arte)
    if descricao:
        item.setInfo("video", {"title": titulo, "plot": descricao})
    return item


# ----------------------------------------------------------------------
# Conteudo: download, parsers M3U/JSON e cache em memoria
# ----------------------------------------------------------------------
_cache_conteudo = {}


def baixar_texto(nome_arquivo):
    """Baixa um arquivo da pasta conteudo/; devolve texto ou None."""
    if nome_arquivo in _cache_conteudo:
        return _cache_conteudo[nome_arquivo]
    texto = None
    try:
        requisicao = urllib.request.Request(
            CONTEUDO_BASE + nome_arquivo,
            headers={"User-Agent": "IL PLAY (Kodi)"},
        )
        with urllib.request.urlopen(
            requisicao, timeout=TIMEOUT_DOWNLOAD
        ) as resposta:
            texto = resposta.read().decode("utf-8", "replace")
    except Exception as erro:
        xbmc.log(
            "IL PLAY: nao baixou {} ({})".format(nome_arquivo, erro),
            xbmc.LOGWARNING,
        )
    _cache_conteudo[nome_arquivo] = texto
    return texto


def _atributo_m3u(linha, nome):
    achado = re.search(
        r'{}\s*=\s*"([^"]*)"'.format(re.escape(nome)), linha, re.I
    )
    return achado.group(1).strip() if achado else ""


def parse_m3u(texto):
    """Transforma o texto de uma playlist M3U em lista de canais.

    Cada canal vira um item: {titulo, link, capa, grupo, descricao,
    tipo}. Linhas de comentario (#) que nao sao #EXTINF sao
    ignoradas, entao a lista de exemplo comentada nao vira canal.
    """
    canais = []
    pendente = None
    for linha_bruta in (texto or "").splitlines():
        linha = linha_bruta.strip()
        if not linha:
            continue
        if linha.upper().startswith("#EXTINF"):
            nome = linha.split(",", 1)[1].strip() if "," in linha else ""
            pendente = {
                "titulo": nome or _atributo_m3u(linha, "tvg-name")
                or "Canal sem nome",
                "capa": _atributo_m3u(linha, "tvg-logo"),
                "grupo": _atributo_m3u(linha, "group-title"),
            }
        elif linha.startswith("#"):
            continue
        elif pendente is not None:
            pendente["link"] = linha
            pendente["descricao"] = (
                "Canal do grupo {}.".format(pendente["grupo"])
                if pendente["grupo"] else "Canal ao vivo."
            )
            pendente["tipo"] = "canal"
            canais.append(pendente)
            pendente = None
    return canais


def _episodios_de(item):
    """Achata temporadas/episodios de uma serie em lista de itens."""
    episodios = []
    temporadas = item.get("temporadas") or []
    for temporada in temporadas:
        if not isinstance(temporada, dict):
            continue
        numero = temporada.get("numero", "")
        for episodio in temporada.get("episodios") or []:
            if not isinstance(episodio, dict):
                continue
            titulo = episodio.get("titulo", "Episódio")
            if numero != "":
                titulo = "T{} - {}".format(numero, titulo)
            episodios.append({
                "titulo": titulo,
                "link": episodio.get("link", ""),
                "capa": episodio.get("capa", item.get("capa", "")),
                "descricao": episodio.get("descricao", ""),
                "tipo": "episodio",
            })
    for episodio in item.get("episodios") or []:
        if isinstance(episodio, dict):
            episodios.append({
                "titulo": episodio.get("titulo", "Episódio"),
                "link": episodio.get("link", ""),
                "capa": episodio.get("capa", item.get("capa", "")),
                "descricao": episodio.get("descricao", ""),
                "tipo": "episodio",
            })
    return episodios


def parse_json_itens(texto, tipo):
    """Transforma filmes.json/series.json em lista de itens.

    Aceita uma lista pura [ {...}, {...} ] ou um objeto
    {"itens": [ ... ]}. Cada item: titulo, capa, link, descricao,
    genero; series podem trazer "episodios" ou "temporadas".
    """
    try:
        dados = json.loads(texto or "")
    except Exception:
        return []
    if isinstance(dados, dict):
        dados = dados.get("itens") or dados.get("items") or []
    if not isinstance(dados, list):
        return []
    itens = []
    for bruto in dados:
        if not isinstance(bruto, dict) or not bruto.get("titulo"):
            continue
        item = {
            "titulo": str(bruto["titulo"]),
            "link": bruto.get("link", "") or "",
            "capa": bruto.get("capa", "") or "",
            "descricao": bruto.get("descricao", "") or "",
            "genero": bruto.get("genero", "") or "",
            "tipo": tipo,
        }
        episodios = _episodios_de(bruto)
        if episodios:
            item["subitens"] = episodios
            if not item["descricao"]:
                item["descricao"] = "{} episódio(s).".format(len(episodios))
        itens.append(item)
    return itens


def carregar_categoria(categoria_id):
    """Itens de uma categoria; lista vazia se nao der para carregar."""
    if categoria_id == "favoritos":
        return carregar_favoritos()
    if categoria_id == "inicio":
        destaques = []
        for origem in ("filmes", "series", "tv"):
            destaques.extend(carregar_categoria(origem)[:4])
        return destaques[:12]
    arquivo = ARQUIVOS_CONTEUDO.get(categoria_id)
    if not arquivo:
        return []
    texto = baixar_texto(arquivo)
    if texto is None:
        return []
    if categoria_id == "tv":
        canais = parse_m3u(texto)
        grupos = []
        for canal in canais:
            if canal["grupo"] and canal["grupo"] not in grupos:
                grupos.append(canal["grupo"])
        # Com varios grupos, a TV abre por grupos; sem grupo (ou um
        # so), mostra os canais direto.
        if len(grupos) > 1:
            itens = []
            for grupo in grupos:
                do_grupo = [c for c in canais if c["grupo"] == grupo]
                itens.append({
                    "titulo": grupo,
                    "link": "",
                    "capa": next(
                        (c["capa"] for c in do_grupo if c["capa"]), ""
                    ),
                    "descricao": "{} canal(is) neste grupo.".format(
                        len(do_grupo)
                    ),
                    "tipo": "grupo",
                    "subitens": do_grupo,
                })
            sem_grupo = [c for c in canais if not c["grupo"]]
            itens.extend(sem_grupo)
            return itens
        return canais
    return parse_json_itens(texto, categoria_id[:-1])


def mensagem_vazio(categoria_id):
    """Texto amigavel quando a categoria nao tem itens."""
    if categoria_id == "favoritos":
        return (
            "Nenhum favorito ainda",
            "Abra um filme, série ou canal e aperte o botão "
            "\"Favoritar\" na tela dele (ou o botão de menu/contexto "
            "sobre o card) para ele aparecer aqui.",
        )
    if categoria_id == "inicio":
        return (
            "Bem-vindo ao IL PLAY",
            "Os destaques aparecem aqui quando houver conteúdo nas "
            "categorias. Confira Filmes, Séries e TV ao Vivo.",
        )
    arquivo = ARQUIVOS_CONTEUDO.get(categoria_id, "")
    return (
        "Nada por aqui ainda",
        "Não encontrei itens em conteudo/{} (ou não consegui baixar "
        "o arquivo). Confira a conexão e se o arquivo foi preenchido "
        "no repositório — o conteudo/LEIA-ME.txt explica o formato.".format(
            arquivo
        ),
    )


# ----------------------------------------------------------------------
# Favoritos (arquivo JSON no perfil do add-on)
# ----------------------------------------------------------------------
def _caminho_favoritos():
    perfil = xbmcvfs.translatePath(ADDON.getAddonInfo("profile"))
    return os.path.join(perfil, "favoritos.json")


def carregar_favoritos():
    try:
        with open(_caminho_favoritos(), encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, list):
            return [d for d in dados if isinstance(d, dict) and d.get("titulo")]
    except Exception:
        pass
    return []


def _salvar_favoritos(favoritos):
    caminho = _caminho_favoritos()
    try:
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(favoritos, f, ensure_ascii=False, indent=2)
        return True
    except Exception as erro:
        xbmc.log(
            "IL PLAY: nao salvou favoritos ({})".format(erro),
            xbmc.LOGWARNING,
        )
        return False


def _chave_item(item):
    return item.get("link") or "{}|{}".format(
        item.get("tipo", ""), item.get("titulo", "")
    )


def eh_favorito(item):
    chave = _chave_item(item)
    return any(_chave_item(f) == chave for f in carregar_favoritos())


def alternar_favorito(item):
    """Favorita/desfavorita; devolve True se ficou favoritado."""
    favoritos = carregar_favoritos()
    chave = _chave_item(item)
    restantes = [f for f in favoritos if _chave_item(f) != chave]
    if len(restantes) != len(favoritos):
        _salvar_favoritos(restantes)
        return False
    guardado = {
        campo: item.get(campo, "")
        for campo in ("titulo", "link", "capa", "descricao", "genero",
                      "grupo", "tipo")
    }
    restantes.append(guardado)
    _salvar_favoritos(restantes)
    return True


# ----------------------------------------------------------------------
# Reproducao
# ----------------------------------------------------------------------
def tocar(item):
    """Toca o link do item e espera terminar para voltar ao app."""
    link = item.get("link", "")
    if not link:
        return False
    listitem = novo_item(
        item["titulo"], item.get("descricao", ""), item.get("capa", "")
    )
    listitem.setProperty("IsPlayable", "true")
    player = xbmc.Player()
    player.play(link, listitem)
    # Espera o stream comecar (ate ~12s); se nao comecar, avisa.
    for _ in range(24):
        if player.isPlaying():
            break
        xbmc.sleep(500)
    if not player.isPlaying():
        xbmcgui.Dialog().notification(
            "IL PLAY",
            "Não consegui reproduzir \"{}\".".format(item["titulo"]),
            ICON,
            4000,
        )
        return False
    while player.isPlaying():
        xbmc.sleep(500)
    return True


# ----------------------------------------------------------------------
# Telas estilo app/streaming (WindowXMLDialog). Posicoes FIXAS no XML
# (licao da 1.2.0: nada de reposicionar por codigo). A
# navegacao roda num laco: home -> grade -> info -> voltar, sem
# passar pela lista classica. O menu classico e so reserva.
# ----------------------------------------------------------------------
# Menu lateral Smart TV, presente (e clicavel) em todas as telas.
MENU_LATERAL = {
    101: ("categoria", "inicio"),
    102: ("categoria", "filmes"),
    103: ("categoria", "series"),
    104: ("categoria", "tv"),
    105: ("categoria", "favoritos"),
    106: ("busca", ""),
    107: ("ajuda", ""),
}
# Tiles da area principal da tela inicial.
TILES_HOME = {
    111: ("categoria", "filmes"),
    112: ("categoria", "series"),
    113: ("categoria", "tv"),
    114: ("categoria", "favoritos"),
    115: ("busca", ""),
    116: ("ajuda", ""),
}
# Titulo/descricao da home conforme o item em foco.
HERO_HOME = {
    101: ("O que você quer assistir hoje?",
          "Destaques do IL PLAY para você"),
    102: ("Filmes", "Catálogo de filmes da sua lista"),
    103: ("Séries", "Temporadas e episódios da sua lista"),
    104: ("TV ao Vivo", "Canais ao vivo da sua lista.m3u"),
    105: ("Favoritos", "Seus filmes, séries e canais salvos"),
    106: ("Busca", "Procure por título em todo o conteúdo"),
    107: ("Ajuda", "Como usar e atualizar o IL PLAY"),
    111: ("Filmes", "Catálogo de filmes da sua lista"),
    112: ("Séries", "Temporadas e episódios da sua lista"),
    113: ("TV ao Vivo", "Canais ao vivo da sua lista.m3u"),
    114: ("Favoritos", "Seus filmes, séries e canais salvos"),
    115: ("Busca", "Procure por título em todo o conteúdo"),
    116: ("Ajuda", "Como usar e atualizar o IL PLAY"),
}
MENU_POR_SECAO = {
    "inicio": 101, "filmes": 102, "series": 103, "tv": 104,
    "favoritos": 105, "busca": 106, "ajuda": 107,
}

ACOES_FECHAR = {
    9,    # ACTION_PARENT_DIR
    10,   # ACTION_PREVIOUS_MENU
    13,   # ACTION_STOP
    92,   # ACTION_NAV_BACK
    110,  # ACTION_BACKSPACE
}
ACAO_CONTEXTO = 117  # ACTION_CONTEXT_MENU (menu/botao direito)

ITENS_POR_PAGINA = 12  # grade 6x2 de cards pequenos
COLUNAS_GRADE = 6


class TelaBase(xbmcgui.WindowXMLDialog):
    """Base das telas do app: fundo e logo definidos pelo caminho."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.escolha = None

    def onInit(self):
        self.getControl(1).setImage(FANART)
        self.getControl(2).setImage(LOGO)

    def onAction(self, action):
        if action.getId() in ACOES_FECHAR:
            self.escolha = None
            self.close()
        else:
            super().onAction(action)


class TelaInicial(TelaBase):
    """Tela inicial Smart TV: menu lateral + tiles das categorias."""

    def onInit(self):
        super().onInit()
        self.setFocusId(101)

    def onFocus(self, control_id):
        hero = HERO_HOME.get(control_id)
        if hero:
            self.getControl(3).setLabel(hero[0])
            self.getControl(4).setLabel(hero[1])

    def onClick(self, control_id):
        escolha = MENU_LATERAL.get(control_id) or TILES_HOME.get(control_id)
        if escolha:
            self.escolha = escolha
            self.close()


class TelaGrade(TelaBase):
    """Grade 6x2 de cards pequenos (categoria, grupo, busca...).

    Cards 201-212 em posicoes fixas no XML, rotulos 221-232 e capas
    241-252 sobre cada card. Menu lateral 101-107 troca de secao
    direto; botoes 401/402 paginam; indicador de pagina e o rotulo 6.
    """

    def __init__(self, *args, **kwargs):
        self.titulo = kwargs.pop("titulo")
        self.descricao = kwargs.pop("descricao", "")
        self.itens = kwargs.pop("itens")
        self.secao = kwargs.pop("secao", "inicio")
        super().__init__(*args, **kwargs)
        self.pagina = 0

    @property
    def total_paginas(self):
        return max(
            1, (len(self.itens) + ITENS_POR_PAGINA - 1) // ITENS_POR_PAGINA
        )

    def onInit(self):
        super().onInit()
        self.getControl(3).setLabel(self.titulo)
        self.getControl(4).setLabel(self.descricao)
        self._preencher()
        self.setFocusId(201)

    def _preencher(self):
        inicio = self.pagina * ITENS_POR_PAGINA
        da_pagina = self.itens[inicio:inicio + ITENS_POR_PAGINA]
        total = len(da_pagina)
        for indice in range(ITENS_POR_PAGINA):
            controle = self.getControl(201 + indice)
            rotulo = self.getControl(221 + indice)
            capa = self.getControl(241 + indice)
            if indice >= total:
                controle.setVisible(False)
                rotulo.setVisible(False)
                capa.setVisible(False)
                continue
            item = da_pagina[indice]
            controle.setVisible(True)
            rotulo.setVisible(True)
            rotulo.setLabel("[B]{}[/B]".format(item["titulo"]))
            if item.get("capa"):
                capa.setImage(item["capa"])
                capa.setVisible(True)
            else:
                capa.setVisible(False)
            linha, coluna = divmod(indice, COLUNAS_GRADE)
            na_linha = min(COLUNAS_GRADE, total - linha * COLUNAS_GRADE)
            menu_id = MENU_POR_SECAO.get(self.secao, 101)
            # Esquerda na 1a coluna volta para o menu lateral.
            esquerda = 201 + indice - 1 if coluna else menu_id
            direita = 201 + (
                indice + 1 if coluna < na_linha - 1 else linha * COLUNAS_GRADE
            )
            acima = 201 + indice - COLUNAS_GRADE if linha else 201 + indice
            if indice + COLUNAS_GRADE < total:
                abaixo = 201 + indice + COLUNAS_GRADE
            elif self.total_paginas > 1:
                abaixo = 401 if coluna < 3 else 402
            else:
                abaixo = 201 + indice
            controle.setNavigation(acima, abaixo, esquerda, direita)
        paginas = self.total_paginas
        self.getControl(401).setVisible(paginas > 1)
        self.getControl(402).setVisible(paginas > 1)
        indicador = self.getControl(6)
        if paginas > 1:
            indicador.setLabel(
                "Página {} de {}".format(self.pagina + 1, paginas)
            )
            indicador.setVisible(True)
            # Dos botoes de pagina, para cima volta para a grade.
            menu_id = MENU_POR_SECAO.get(self.secao, 101)
            self.getControl(401).setNavigation(207, 401, menu_id, 402)
            self.getControl(402).setNavigation(212, 402, 401, 402)
        else:
            indicador.setVisible(False)

    def _item_do_controle(self, control_id):
        indice = self.pagina * ITENS_POR_PAGINA + (control_id - 201)
        if 0 <= indice < len(self.itens):
            return self.itens[indice]
        return None

    def onClick(self, control_id):
        if control_id in MENU_LATERAL:
            acao, valor = MENU_LATERAL[control_id]
            self.escolha = ("navegar", acao, valor)
            self.close()
            return
        if control_id == 401 and self.total_paginas > 1:
            self.pagina = (self.pagina - 1) % self.total_paginas
            self._preencher()
            return
        if control_id == 402 and self.total_paginas > 1:
            self.pagina = (self.pagina + 1) % self.total_paginas
            self._preencher()
            return
        item = self._item_do_controle(control_id)
        if item is not None:
            self.escolha = ("item", item)
            self.close()

    def onAction(self, action):
        if action.getId() == ACAO_CONTEXTO:
            foco = self.getFocusId()
            item = self._item_do_controle(foco) if 201 <= foco <= 212 else None
            if item is not None and not item.get("subitens"):
                ficou = alternar_favorito(item)
                xbmcgui.Dialog().notification(
                    "IL PLAY",
                    "{} {}".format(
                        "Favoritado:" if ficou else "Removido dos favoritos:",
                        item["titulo"],
                    ),
                    ICON,
                    3000,
                )
                return
        super().onAction(action)


class TelaInfo(TelaBase):
    """Informacao no estilo do app: painel, texto e botoes.

    Botoes fixos 301/302/303; a lista `botoes` traz (rotulo, acao)
    na ordem e os nao usados ficam escondidos.
    """

    def __init__(self, *args, **kwargs):
        self.titulo = kwargs.pop("titulo")
        self.texto = kwargs.pop("texto")
        self.botoes = kwargs.pop("botoes", [("Voltar", "voltar")])
        self.capa = kwargs.pop("capa", "")
        self.secao = kwargs.pop("secao", "ajuda")
        super().__init__(*args, **kwargs)

    def onInit(self):
        super().onInit()
        self.getControl(3).setLabel(self.titulo)
        self.getControl(4).setLabel(self.texto)
        self.getControl(5).setImage(self.capa or ICON)
        # Com um botao so, usa o do meio (centralizado no painel).
        if len(self.botoes) == 1:
            self._controles = [302]
        elif len(self.botoes) == 2:
            self._controles = [301, 303]
        else:
            self._controles = [301, 302, 303]
        for indice in range(3):
            self.getControl(301 + indice).setVisible(False)
        menu_id = MENU_POR_SECAO.get(self.secao, 107)
        for indice, control_id in enumerate(self._controles):
            controle = self.getControl(control_id)
            controle.setLabel(self.botoes[indice][0])
            controle.setVisible(True)
            # Esquerda no 1o botao vai para o menu lateral.
            esquerda = (
                menu_id if indice == 0 else self._controles[indice - 1]
            )
            direita = self._controles[(indice + 1) % len(self.botoes)]
            controle.setNavigation(control_id, control_id, esquerda, direita)
        # Do menu lateral, direita volta para o 1o botao visivel.
        for menu_controle in MENU_LATERAL:
            acima = 101 + (menu_controle - 102) % 7
            abaixo = 101 + (menu_controle - 100) % 7
            self.getControl(menu_controle).setNavigation(
                acima, abaixo, menu_controle, self._controles[0]
            )
        self.setFocusId(self._controles[0])

    def onClick(self, control_id):
        if control_id in MENU_LATERAL:
            acao, valor = MENU_LATERAL[control_id]
            self.escolha = ("navegar", acao, valor)
            self.close()
        elif control_id in self._controles:
            indice = self._controles.index(control_id)
            self.escolha = (self.botoes[indice][1], "")
            self.close()


def _mostrar(tela):
    tela.doModal()
    escolha = tela.escolha
    del tela
    return escolha


def _grade(categoria_id):
    """Monta a tela de grade de uma categoria (com itens ou vazia)."""
    titulo = dict((c[0], c[1]) for c in CATEGORIAS).get(categoria_id, "")
    descricao = dict((c[0], c[2]) for c in CATEGORIAS).get(categoria_id, "")
    itens = carregar_categoria(categoria_id)
    if not itens:
        titulo_vazio, texto_vazio = mensagem_vazio(categoria_id)
        itens = [{
            "titulo": titulo_vazio,
            "link": "",
            "capa": "",
            "descricao": texto_vazio,
            "tipo": "aviso",
        }]
    return ("grade", titulo, descricao, itens, categoria_id)


def _info_do_item(item, secao="inicio"):
    """Tela de detalhes do item, com Assistir/Favoritar quando cabe."""
    partes = []
    if item.get("genero"):
        partes.append("Gênero: {}".format(item["genero"]))
    if item.get("grupo"):
        partes.append("Grupo: {}".format(item["grupo"]))
    if item.get("descricao"):
        partes.append(item["descricao"])
    if not item.get("link") and not item.get("subitens"):
        partes.append(
            "Este item ainda não tem link para reproduzir. "
            "Edite o arquivo na pasta conteudo/ do repositório."
        )
    botoes = []
    if item.get("link"):
        botoes.append(("Assistir", "assistir"))
    if not item.get("subitens") and item.get("tipo") != "aviso":
        botoes.append((
            "Desfavoritar" if eh_favorito(item) else "Favoritar",
            "favoritar",
        ))
    botoes.append(("Voltar", "voltar"))
    return ("info_item", item, "\n\n".join(partes), botoes, secao)


def _pilha_para(acao, valor):
    """Pilha nova ao trocar de secao pelo menu lateral."""
    if acao == "categoria":
        return [("home",), _grade(valor)]
    if acao == "busca":
        return [("home",), ("busca",)]
    return [("home",), ("info", "IL PLAY - Ajuda", TEXTO_AJUDA, "ajuda")]


def app(primeira_tela=None):
    """Laco de navegacao do app; se algo falhar, cai para o classico."""
    try:
        pilha = [primeira_tela or ("home",)]
        while pilha:
            atual = pilha[-1]
            if atual[0] == "home":
                escolha = _mostrar(
                    TelaInicial("ilplay-home.xml", ADDON_PATH, "Default", "1080i")
                )
                if escolha is None:
                    break  # Voltar na inicial: sai do add-on.
                acao, valor = escolha
                if acao == "categoria":
                    pilha.append(_grade(valor))
                elif acao == "busca":
                    pilha.append(("busca",))
                elif acao == "ajuda":
                    pilha.append(("info", "IL PLAY - Ajuda", TEXTO_AJUDA, "ajuda"))
            elif atual[0] == "grade":
                escolha = _mostrar(
                    TelaGrade(
                        "ilplay-categoria.xml",
                        ADDON_PATH,
                        "Default",
                        "1080i",
                        titulo=atual[1],
                        descricao=atual[2],
                        itens=atual[3],
                        secao=atual[4],
                    )
                )
                if escolha is None:
                    pilha.pop()  # Voltar: retorna a tela anterior.
                elif escolha[0] == "navegar":
                    pilha = _pilha_para(escolha[1], escolha[2])
                else:
                    item = escolha[1]
                    if item.get("subitens"):
                        pilha.append((
                            "grade",
                            item["titulo"],
                            item.get("descricao", ""),
                            item["subitens"],
                            atual[4],
                        ))
                    else:
                        pilha.append(_info_do_item(item, atual[4]))
            elif atual[0] == "busca":
                pilha.pop()
                termo = xbmcgui.Dialog().input(
                    "Buscar no IL PLAY", type=xbmcgui.INPUT_ALPHANUM
                )
                if termo:
                    alvo = normalizar(termo)
                    resultados = []
                    for categoria_id in ("tv", "filmes", "series"):
                        for item in carregar_categoria(categoria_id):
                            candidatos = item.get("subitens") or [item]
                            for candidato in candidatos:
                                if alvo in normalizar(candidato["titulo"]):
                                    resultados.append(candidato)
                    if resultados:
                        pilha.append((
                            "grade",
                            "Busca: {}".format(termo),
                            "{} resultado(s)".format(len(resultados)),
                            resultados,
                            "busca",
                        ))
                    else:
                        pilha.append((
                            "info",
                            "IL PLAY - Busca",
                            'Nenhum resultado para "{}".\n\n'
                            "Confira se o conteúdo já foi preenchido "
                            "na pasta conteudo/ do repositório.".format(termo),
                            "busca",
                        ))
            elif atual[0] == "info_item":
                item = atual[1]
                escolha = _mostrar(
                    TelaInfo(
                        "ilplay-info.xml",
                        ADDON_PATH,
                        "Default",
                        "1080i",
                        titulo=item["titulo"],
                        texto=atual[2],
                        botoes=atual[3],
                        capa=item.get("capa", ""),
                        secao=atual[4],
                    )
                )
                if escolha and escolha[0] == "navegar":
                    pilha = _pilha_para(escolha[1], escolha[2])
                    continue
                acao = escolha[0] if escolha else "voltar"
                if acao == "assistir":
                    tocar(item)
                    # Depois de assistir, volta para a grade.
                    pilha.pop()
                elif acao == "favoritar":
                    ficou = alternar_favorito(item)
                    xbmcgui.Dialog().notification(
                        "IL PLAY",
                        "{} {}".format(
                            "Favoritado:" if ficou
                            else "Removido dos favoritos:",
                            item["titulo"],
                        ),
                        ICON,
                        3000,
                    )
                    pilha[-1] = _info_do_item(item, atual[4])  # atualiza o botao
                else:
                    pilha.pop()
            elif atual[0] == "info":
                escolha = _mostrar(
                    TelaInfo(
                        "ilplay-info.xml",
                        ADDON_PATH,
                        "Default",
                        "1080i",
                        titulo=atual[1],
                        texto=atual[2],
                        secao=atual[3],
                    )
                )
                if escolha and escolha[0] == "navegar":
                    pilha = _pilha_para(escolha[1], escolha[2])
                else:
                    pilha.pop()
    except Exception as erro:  # nunca quebra o add-on por causa da tela
        xbmc.log(
            "IL PLAY: tela do app falhou ({}), usando menu classico".format(erro),
            xbmc.LOGWARNING,
        )
        menu_principal()
        return
    xbmcplugin.endOfDirectory(HANDLE, succeeded=False)


TEXTO_AJUDA = (
    "Bem-vindo ao IL PLAY!\n\n"
    "Use as setas do controle (ou o toque) para navegar: o menu "
    "lateral troca de seção (Início, Filmes, Séries, TV ao Vivo, "
    "Favoritos, Busca e Ajuda) e os cards pequenos mostram a capa "
    "de cada filme, série ou canal. "
    "OK num item abre os detalhes, onde você pode Assistir e "
    "Favoritar; o botão de menu/contexto sobre um card também "
    "favorita. Voltar retorna à tela anterior.\n\n"
    "O conteúdo vem da pasta conteudo/ do repositório IL PLAY "
    "(lista.m3u, filmes.json e series.json). Para atualizar o "
    "catálogo, basta trocar o arquivo lá — sem nova versão do "
    "add-on. As novidades do app chegam sozinhas pelo repositório."
)


# ----------------------------------------------------------------------
# Menu classico (reserva, se alguma tela personalizada falhar)
# ----------------------------------------------------------------------
def menu_principal():
    xbmcplugin.setContent(HANDLE, "videos")
    for categoria_id, titulo, descricao in CATEGORIAS:
        xbmcplugin.addDirectoryItem(
            HANDLE,
            url_para(acao="classico_categoria", id=categoria_id),
            novo_item(titulo, descricao),
            isFolder=True,
        )
    xbmcplugin.addDirectoryItem(
        HANDLE,
        url_para(acao="busca"),
        novo_item("Busca", "Procurar no IL PLAY"),
        isFolder=True,
    )
    xbmcplugin.addDirectoryItem(
        HANDLE,
        url_para(acao="ajuda"),
        novo_item("Ajuda", "Como usar e atualizar o IL PLAY"),
        isFolder=False,
    )
    xbmcplugin.endOfDirectory(HANDLE)


def classico_categoria(categoria_id):
    xbmcplugin.setContent(HANDLE, "videos")
    itens = carregar_categoria(categoria_id)
    if not itens:
        titulo, texto = mensagem_vazio(categoria_id)
        itens = [{"titulo": titulo, "link": "", "capa": "",
                  "descricao": texto, "tipo": "aviso"}]
    for item in itens:
        listitem = novo_item(
            item["titulo"], item.get("descricao", ""), item.get("capa", "")
        )
        if item.get("link"):
            listitem.setProperty("IsPlayable", "true")
            xbmcplugin.addDirectoryItem(
                HANDLE, item["link"], listitem, isFolder=False
            )
        else:
            xbmcplugin.addDirectoryItem(
                HANDLE,
                url_para(acao="aviso", titulo=item["titulo"],
                         texto=item.get("descricao", "")),
                listitem,
                isFolder=False,
            )
    xbmcplugin.endOfDirectory(HANDLE)


def aviso(titulo, texto):
    xbmcgui.Dialog().ok(titulo or "IL PLAY", texto or "Em breve.")
    xbmcplugin.endOfDirectory(HANDLE, succeeded=False)


def roteador(paramstring):
    params = dict(parse_qsl(paramstring))
    acao = params.get("acao")
    if acao == "categoria":
        app(_grade(params.get("id", "")))
    elif acao == "busca":
        app(("busca",))
    elif acao == "ajuda":
        app(("info", "IL PLAY - Ajuda", TEXTO_AJUDA, "ajuda"))
    elif acao == "aviso":
        aviso(params.get("titulo", ""), params.get("texto", ""))
    elif acao == "classico":
        menu_principal()
    elif acao == "classico_categoria":
        classico_categoria(params.get("id", ""))
    else:
        app()


if __name__ == "__main__":
    roteador(sys.argv[2][1:] if len(sys.argv) > 2 else "")
