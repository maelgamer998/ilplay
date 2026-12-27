# -*- coding: utf-8 -*-
"""Adaptador do catálogo do BrazucaPlay usando a API JSON-RPC do Kodi."""
import json
from urllib.parse import quote
import xbmc

PROVIDER_ID = "plugin.video.BrazucaPlay.Matrix"

# Estas rotas são os parâmetros internos usados pelo menu do provedor.
# Para modos diferentes de 1, o BrazucaPlay recebe a rota sem Base64.
CATEGORY_ROUTES = {
    "tv": ("#menu_canais", 21),
    "filmes": ("#filmes_menu", 27),
    "series": ("#series_menu", 27),
    "desenhos": ("#desenhos_menu", 28),
    "animes": ("#animes_menu", 22),
    "doramas": ("#doramas_menu", 31),
    "novelas": ("#novelas_menu", 25),
}


class ProviderError(Exception):
    pass


def _plugin_url(route, mode):
    return "plugin://{}/?url={}&mode={}".format(
        PROVIDER_ID, quote(route, safe=""), int(mode)
    )


class BrazucaBackend:
    def _jsonrpc(self, method, params):
        payload = {
            "jsonrpc": "2.0",
            "id": "ilplay",
            "method": method,
            "params": params,
        }
        try:
            response = json.loads(xbmc.executeJSONRPC(json.dumps(payload)))
        except Exception as exc:
            raise ProviderError("Não foi possível interpretar a resposta do Kodi: {}".format(exc))
        if response.get("error"):
            detail = response["error"].get("message", "Erro desconhecido")
            raise ProviderError("O Kodi não conseguiu consultar o catálogo do BrazucaPlay: " + detail)
        return response.get("result", {})

    def open_category(self, category):
        if category not in CATEGORY_ROUTES:
            raise ProviderError("Categoria não reconhecida: " + str(category))
        route, mode = CATEGORY_ROUTES[category]
        return self.open_path(_plugin_url(route, mode))

    def open_path(self, path):
        if not path or not path.startswith("plugin://"):
            raise ProviderError("O provedor retornou um caminho inválido.")
        result = self._jsonrpc("Files.GetDirectory", {
            "directory": path,
            "media": "video",
            "properties": ["title", "genre", "year", "plot", "thumbnail", "art", "filetype"],
        })
        entries = result.get("files", [])
        items = []
        for entry in entries:
            file_path = entry.get("file", "")
            if not file_path:
                continue
            art = entry.get("art") or {}
            filetype = entry.get("filetype", "")
            is_folder = filetype == "directory" or bool(entry.get("isFolder", False))
            items.append({
                "label": entry.get("label") or entry.get("title") or "Sem título",
                "file": file_path,
                "thumbnail": entry.get("thumbnail") or art.get("thumb") or art.get("poster") or "",
                "plot": entry.get("plot") or "",
                "is_folder": is_folder,
            })
        return items
