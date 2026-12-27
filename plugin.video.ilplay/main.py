# -*- coding: utf-8 -*-
"""IL PLAY - interface independente para Kodi (Python 3)."""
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
    """Janela própria: menu lateral e cards horizontais de catálogo."""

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
        self.addControl(xbmcgui.ControlLabel(
            54, 30, 220, 78, "IL PLAY",
            textColor="0xFFFFFFFF", font="font36"
        ))
        self.addControl(xbmcgui.ControlLabel(
            285, 48, 650, 34, "SEU ENTRETENIMENTO EM UM SÓ LUGAR",
            textColor="0xFFE6DDF5", font="font13"
        ))
        self.addControl(xbmcgui.ControlLabel(
            1030, 48, 200, 34, "●  ONLINE",
            textColor="0xFFB78CFF", font="font12"
        ))
        self.addControl(xbmcgui.ControlLabel(
            54, 142, 238, 36, "EXPLORAR",
            textColor="0xFFB78CFF", font="font14"
        ))

        self.category_buttons = []
        y = 190
        for label, key in CATEGORIES:
            button = xbmcgui.ControlButton(
                48, y, 250, 48, label,
                focusTexture="", noFocusTexture="",
                textColor="0xFFDDD7E9", focusedColor="0xFFFFFFFF",
                font="font13", alignment=0
            )
            self.addControl(button)
            self.category_buttons.append((button.getId(), key, label))
            y += 56

        self.page_title = xbmcgui.ControlLabel(
            340, 138, 820, 48, "Destaques",
            textColor="0xFFFFFFFF", font="font20"
        )
        self.addControl(self.page_title)

        self.content_list = xbmcgui.ControlList(
            330, 205, 900, 410,
            buttonTexture="", buttonFocusTexture="",
            itemTextXOffset=12, itemTextYOffset=12,
            itemHeight=330, space=22,
            imageWidth=178, imageHeight=250,
            alignmentY=0, font="font13",
            textColor="0xFFE8E5F0", selectedColor="0xFFFFFFFF",
            orientation=1
        )
        self.addControl(self.content_list)

        self.status = xbmcgui.ControlLabel(
            340, 660, 870, 30, "Preparando catálogo...",
            textColor="0xFFB8B2C5", font="font11"
        )
        self.addControl(self.status)
        self.setFocus(self.getControl(self.category_buttons[0][0]))

    def _set_status(self, message):
        self.status.setLabel(message)

    def _show_home(self):
        self.current_title = "Início"
        self.page_title.setLabel("Explore o IL PLAY")
        self.current_items = [
            {"label": label, "category": key, "thumbnail": ICON, "plot": "Abrir catálogo de " + label.lower()}
            for label, key in CATEGORIES
        ]
        self._render_items()
        self._set_status("Interface IL PLAY • Catálogos fornecidos pelo BrazucaPlay")

    def _render_items(self):
        self.content_list.reset()
        for entry in self.current_items:
            label = entry.get("label") or "Sem título"
            item = xbmcgui.ListItem(label=label)
            art = entry.get("thumbnail") or ICON
            item.setArt({"thumb": art, "icon": art, "poster": art, "fanart": FANART})
            plot = entry.get("plot") or ""
            if plot:
                item.setInfo("video", {"title": label, "plot": plot})
            self.content_list.addItem(item)
        if not self.current_items:
            self.content_list.addItem(xbmcgui.ListItem("Nenhum item encontrado."))

    def _open_category(self, key, label):
        try:
            self.current_title = label
            self.page_title.setLabel(label)
            self._set_status("Carregando " + label + "...")
            self.current_items = self.backend.open_category(key)
            self._render_items()
            self._set_status("{} • {} itens".format(label, len(self.current_items)))
            self.setFocus(self.content_list)
        except ProviderError as exc:
            self._set_status("Falha ao carregar o catálogo.")
            xbmcgui.Dialog().ok("IL PLAY", str(exc))

    def _open_entry(self, entry):
        try:
            if entry.get("category"):
                key = entry["category"]
                label = entry["label"]
                self._open_category(key, label)
            elif entry.get("is_folder"):
                self.history.append((self.current_title, self.current_items))
                self.current_title = entry.get("label", "Catálogo")
                self.page_title.setLabel(self.current_title)
                self._set_status("Abrindo " + self.current_title + "...")
                self.current_items = self.backend.open_path(entry["file"])
                self._render_items()
                self._set_status("{} • {} itens".format(self.current_title, len(self.current_items)))
            else:
                # O plugin fornecedor recebe a solicitação e resolve o stream.
                xbmc.Player().play(entry["file"])
        except ProviderError as exc:
            xbmcgui.Dialog().ok("IL PLAY", str(exc))

    def _activate_selected(self):
        index = self.content_list.getSelectedPosition()
        if 0 <= index < len(self.current_items):
            self._open_entry(self.current_items[index])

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
        # Back, Previous Menu e Stop.
        if action_id in (9, 10, 13, 92, 216):
            if self.history:
                self.current_title, self.current_items = self.history.pop()
                self.page_title.setLabel(self.current_title)
                self._render_items()
                self._set_status("{} • {} itens".format(self.current_title, len(self.current_items)))
            elif self.current_title != "Início":
                self._show_home()
            else:
                self.close()
        elif action_id == 7 and self.getFocus() == self.content_list:
            self._activate_selected()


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
