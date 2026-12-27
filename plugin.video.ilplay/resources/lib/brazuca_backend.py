# -*- coding: utf-8 -*-
"""Adaptador de catalogo do BrazucaPlay via JSON-RPC do Kodi."""
import base64
import json
from urllib.parse import quote
import xbmc

PROVIDER_ID = "plugin.video.BrazucaPlay.Matrix"

# Rotas internas publicadas pelo proprio plugin fornecedor.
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
    # O BrazucaPlay espera url = hex(base64(rota)) no parametro "url".
    encoded = base64.b16encode(base64.b64encode(route.encode("utf-8"))).decode("ascii")
    return "plugin://{}/?url={}&mode={}".format(PROVIDER_ID, quote(encoded), mode)


class BrazucaBackend:
    def _jsonrpc(self, method, params):
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": params,
        }
        raw = xbmc.executeJSONRPC(json.dumps(payload))
        try:
            response = json.loads(raw)
        except Exception:
            raise ProviderError("O Kodi retornou uma resposta inválida ao consultar o provedor.")
        if response.get("error"):
            message = response["error"].get("message", "Falha ao consultar o provedor.")
            raise ProviderError(message)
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
        files = result.get("files", [])
        items = []
        for entry in files:
            file_path = entry.get("file", "")
            if not file_path:
                continue
            filetype = entry.get("filetype", "")
            is_folder = filetype == "directory" or bool(entry.get("isFolder", False))
            items.append({
                "label": entry.get("label") or entry.get("title") or "Sem título",
                "file": file_path,
                "thumbnail": entry.get("thumbnail") or entry.get("art", {}).get("thumb", ""),
                "plot": entry.get("plot", ""),
                "is_folder": is_folder,
            })
        return items
