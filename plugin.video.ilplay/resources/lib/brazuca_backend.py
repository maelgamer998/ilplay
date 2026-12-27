# -*- coding: utf-8 -*-
"""Integração do IL PLAY com o catálogo do BrazucaPlay Matrix."""
import base64
import json
from urllib.parse import quote
import xbmc

PROVIDER_ID = "plugin.video.BrazucaPlay.Matrix"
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
    """Erro recuperável ao consultar o provedor."""


def _plugin_url(route, mode):
    # O roteador do BrazucaPlay recebe Base16(Base64(texto)).
    encoded = base64.b16encode(base64.b64encode(route.encode("utf-8"))).decode("ascii")
    return "plugin://{}/?url={}&mode={}".format(
        PROVIDER_ID, quote(encoded, safe=""), int(mode)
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
            raw = xbmc.executeJSONRPC(json.dumps(payload))
            if not raw:
                raise ProviderError("O Kodi não retornou resposta para a consulta.")
            response = json.loads(raw)
        except ProviderError:
            raise
        except Exception as exc:
            raise ProviderError("Não foi possível consultar o Kodi: {}".format(exc))

        if not isinstance(response, dict):
            raise ProviderError("O Kodi retornou uma resposta inválida.")
        if response.get("error"):
            error = response["error"]
            detail = error.get("message", "Erro desconhecido") if isinstance(error, dict) else str(error)
            raise ProviderError("O Kodi recusou a consulta ao catálogo: {}".format(detail))
        return response.get("result") or {}

    def open_category(self, category):
        if category not in CATEGORY_ROUTES:
            raise ProviderError("Categoria não reconhecida: {}".format(category))
        route, mode = CATEGORY_ROUTES[category]
        return self.open_path(_plugin_url(route, mode))

    def open_path(self, path):
        if not isinstance(path, str) or not path.startswith("plugin://"):
            raise ProviderError("O provedor retornou um endereço inválido.")

        xbmc.log("IL PLAY: consultando diretório {}".format(path), xbmc.LOGINFO)
        result = self._jsonrpc("Files.GetDirectory", {
            "directory": path,
            "media": "video",
            "properties": [
                "title", "genre", "year", "plot", "thumbnail", "art",
                "filetype", "playcount", "runtime"
            ],
        })
        entries = result.get("files") or []
        items = []
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            file_path = entry.get("file") or entry.get("path") or ""
            if not file_path:
                continue

            art = entry.get("art") or {}
            if not isinstance(art, dict):
                art = {}
            filetype = (entry.get("filetype") or "").lower()
            is_folder = (
                filetype in ("directory", "folder")
                or bool(entry.get("isFolder"))
                or bool(entry.get("folder"))
            )
            items.append({
                "label": entry.get("label") or entry.get("title") or "Sem título",
                "file": file_path,
                "thumbnail": (
                    entry.get("thumbnail")
                    or art.get("thumb")
                    or art.get("poster")
                    or art.get("icon")
                    or ""
                ),
                "plot": entry.get("plot") or "",
                "is_folder": is_folder,
            })

        xbmc.log("IL PLAY: {} itens recebidos do provedor.".format(len(items)), xbmc.LOGINFO)
        return items
