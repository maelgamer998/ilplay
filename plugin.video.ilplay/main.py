# -*- coding: utf-8 -*-
"""IL PLAY - interface independente para Kodi.

A interface e executada como Script e consulta o catalogo do provedor
BrazucaPlay atraves da API JSON-RPC do Kodi. O provedor continua responsavel
por resolver os links; o IL PLAY nao extrai nem hospeda streams.
"""
import os
import xbmc
import xbmcaddon
import xbmcgui

from resources.lib.brazuca_backend import BrazucaBackend, ProviderError

ADDON = xbmcaddon.Addon()
ADDON_PATH = ADDON.getAddonInfo("path")
ICON = os.path.join(ADDON_PATH, "icon.png")
FANART = os.path.join(ADDON_PATH, "fanart.jpg")

CATEGORIES = [
    ("TV AO VIVO", "tv"),
    ("FILMES", "filmes"),
    ("SÉRIES", "series"),
    ("DESENHOS", "desenhos"),
    ("ANIMES", "animes"),
    ("DORAMAS", "doramas"),
    ("NOVELAS", "novelas"),
]


class ILPlayWindow(xbmcgui.WindowDialog):
    """Janela propria com navegacao por controle remoto/teclado."""

    def __init__(self):
        super(ILPlayWindow, self).__init__()
        self.backend = BrazucaBackend()
        self.history = []
        self.current_items = []
        self.current_title = "Início"
        self._build()
        self._show_home()

    def _build(self):
        self.setProperty("ILPLAY", "true")
        self.addControl(xbmcgui.ControlImage(0, 0, 1280, 720, FANART))
        self.addControl(xbmcgui.ControlImage(0, 0, 1280, 720, os.path.join(ADDON_PATH, "resources", "media", "overlay.png")))
        self.addControl(xbmcgui.ControlImage(54, 32, 190, 76, ICON))
        self.addControl(xbmcgui.ControlLabel(270, 42, 760, 42, "SEU ENTRETENIMENTO EM UM SÓ LUGAR", textColor="0xFFFFFFFF", font="font13"))
        self.addControl(xbmcgui.ControlLabel(1030, 45, 210, 34, "IL PLAY  •  LIVE", textColor="0xFFB78CFF", font="font12"))
        self.addControl(xbmcgui.ControlLabel(58, 145, 250, 42, "EXPLORAR", textColor="0xFFB78CFF", font="font14"))
        self.category_buttons = []
        y = 198
        for index, (label, key) in enumerate(CATEGORIES):
            control_id = 100 + index
            button = xbmcgui.ControlButton(
                54, y, 238, 48, label,
                focusTexture="", noFocusTexture="",
                textColor="0xFFDDDAE8", focusedColor="0xFFFFFFFF",
                font="font13", alignment=0
            )
            self.addControl(button)
            self.category_buttons.append((control_id, key, label))
            y += 55
        self.addControl(xbmcgui.ControlLabel(340, 145, 820, 48, "Destaques", textColor="0xFFFFFFFF", font="font20"))
        self.content_list = xbmcgui.ControlList(
            340, 205, 880, 455,
            buttonTexture="", buttonFocusTexture="",
            itemTextXOffset=18, itemTextYOffset=12,
            itemHeight=76, space=8,
            alignmentY=0, font="font14",
            textColor="0xFFE8E5F0", selectedColor="0xFFFFFFFF"
        )
        self.addControl(self.content_list)
        self.status = xbmcgui.ControlLabel(340, 670, 850, 28, "Conectando ao catálogo...", textColor="0xFFB8B2C5", font="font11")
        self.addControl(self.status)
        self.setFocus(self.category_buttons and self.getControl(100) or self.content_list)

    def _set_status(self, message):
        self.status.setLabel(message)

    def _show_home(self):
        self.current_title = "Início"
        self.content_list.reset()
        self.current_items = []
        self.content_list.addItem(xbmcgui.ListItem("Escolha uma categoria no menu lateral"))
        self.content_list.addItem(xbmcgui.ListItem("O IL PLAY consulta os catálogos diretamente no Kodi"))
        self._set_status("Interface IL PLAY • Provedor: BrazucaPlay")

    def _open_category(self, key, label):
        try:
            self.current_title = label
            self._set_status("Carregando " + label + "...")
            items = self.backend.open_category(key)
            self._display_items(items)
            self._set_status("{} • {} itens".format(label, len(items)))
            self.setFocus(self.content_list)
        except ProviderError as exc:
            self._set_status("Não foi possível carregar o catálogo.")
            xbmcgui.Dialog().ok("IL PLAY", str(exc))

    def _display_items(self, items):
        self.current_items = items
        self.content_list.reset()
        for entry in items:
            label = entry.get("label") or "Sem título"
            li = xbmcgui.ListItem(label=label)
            art = entry.get("thumbnail") or ICON
            li.setArt({"thumb": art, "icon": art, "poster": art, "fanart": FANART})
            plot = entry.get("plot") or ""
            if plot:
                li.setInfo("video", {"title": label, "plot": plot})
            self.content_list.addItem(li)
        if not items:
            self.content_list.addItem(xbmcgui.ListItem("Nenhum item encontrado nesta categoria."))

    def _activate_selected(self):
        index = self.content_list.getSelectedPosition()
        if index < 0 or index >= len(self.current_items):
            return
        entry = self.current_items[index]
        try:
            if entry.get("is_folder"):
                self.history.append((self.current_title, self.current_items))
                self.current_title = entry.get("label", "Catálogo")
                self._set_status("Abrindo " + self.current_title + "...")
                self._display_items(self.backend.open_path(entry["file"]))
                self._set_status("{} • {} itens".format(self.current_title, len(self.current_items)))
            else:
                # O Kodi chama o plugin fornecedor para resolver a reprodução.
                xbmc.Player().play(entry["file"])
        except ProviderError as exc:
            xbmcgui.Dialog().ok("IL PLAY", str(exc))

    def onClick(self, control_id):
        for button_id, key, label in self.category_buttons:
            if control_id == button_id:
                self.history = []
                self._open_category(key, label)
                return
        if control_id == self.content_list.getId():
            self._activate_selected()

    def onAction(self, action):
        action_id = action.getId()
        if action_id in (9, 10, 92, 216):
            if self.history:
                self.current_title, items = self.history.pop()
                self._display_items(items)
                self._set_status("{} • {} itens".format(self.current_title, len(items)))
            else:
                self.close()
        elif action_id in (7,):
            if self.getFocus() == self.content_list:
                self._activate_selected()

    def onFocus(self, control_id):
        pass


def run():
    if not xbmc.getCondVisibility("System.HasAddon(plugin.video.BrazucaPlay.Matrix)"):
        xbmcgui.Dialog().ok(
            "IL PLAY",
            "Para carregar os catálogos, instale o provedor BrazucaPlay Matrix.\n"
            "O IL PLAY continuará sendo a interface principal."
        )
        return
    window = ILPlayWindow()
    window.doModal()
    del window


if __name__ == "__main__":
    run()
