# -*- coding: utf-8 -*-
"""
IL PLAY - add-on de video para Kodi (Matrix ou superior, Python 3).

Telas proprias estilo app/streaming (logo no topo, relogio e cards
grandes), com menu classico de pastas apenas como reserva se alguma
tela falhar.

Versao 1.4.0: modo hibrido com BrazucaPlay.
A interface (tela inicial, cards, navegacao) e do IL PLAY.
Ao clicar em Filmes, Series ou TV ao Vivo, o IL PLAY abre o
BrazucaPlay (plugin.video.BrazucaPlay.Matrix), que fornece o
conteudo real (TV, filmes, series, novelas etc.).

Favoritos e Busca continuam locais. O sistema antigo de conteudo/
(lista.m3u, json) permanece como reserva.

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

# Addon do BrazucaPlay que fornece o conteudo real (TV, filmes, series...)
BRAZUCA_ID = "plugin.video.BrazucaPlay.Matrix"
CATEGORIAS_BRAZUCA = {"filmes", "series", "tv"}  # estas abrem o Brazuca


def abrir_brazuca():
    """Abre o BrazucaPlay. Se nao estiver instalado, avisa o usuario."""
    if xbmc.getCondVisibility("System.HasAddon({})".format(BRAZUCA_ID)):
        xbmc.executebuiltin("RunAddon({})".format(BRAZUCA_ID))
        return True
    # Fallback: tenta a versao antiga (pre-Matrix)
    if xbmc.getCondVisibility("System.HasAddon(plugin.video.BrazucaPlay)"):
        xbmc.executebuiltin("RunAddon(plugin.video.BrazucaPlay)")
        return True
    xbmcgui.Dialog().ok(
        "IL PLAY",
        "O BrazucaPlay nao esta instalado.\n\n"
        "Instale o repositorio Brazuca Play e depois o addon "
        "\"Brazuca Play\" (versao Matrix) para ver Filmes, "
        "Series e TV ao Vivo.\n\n"
        "Fonte: https://skyrisk.github.io/brazucaplay/"
    )
    return False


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
