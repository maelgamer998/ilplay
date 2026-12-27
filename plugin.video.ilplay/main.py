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
    """Janela própria do IL PLAY com menu lateral e cards em grade."""

    def __init__(self):
        super(ILPlayWindow, self).__init__()
        self.backend = BrazucaBackend()
        self.history = []
        self.current_items = []
        self.current_title = "Início"
        self.page_index = 0
        self.dynamic_controls = []
        self.card_buttons = []
        self.page_buttons = []
        self._build()
        self._show_home()

    def _build(self):
        self.setProperty("ILPLAY", "true")
        self.addControl(xbmcgui.ControlImage(0, 0, 1280, 720, FANART))
        self.addControl(xbmcgui.ControlLabel(
            54, 30, 220, 78, "IL PLAY",
            textColor="0xFFFFFFFF", font="font30"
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
            340, 138, 820, 48, "Explore o IL PLAY",
            textColor="0xFFFFFFFF", font="font20"
        )
        self.addControl(self.page_title)
        self.status = xbmcgui.ControlLabel(
            340, 682, 870, 24, "Preparando catálogo...",
            textColor="0xFFB8B2C5", font="font11"
        )
        self.addControl(self.status)
        self.setFocus(self.getControl(self.category_buttons[0][0]))

    def _set_status(self, message):
        self.status.setLabel(message)

    def _clear_dynamic_controls(self):
        for control in self.dynamic_controls:
            try:
                self.removeControl(control)
            except Exception:
                pass
        self.dynamic_controls = []
        self.card_buttons = []
        self.page_buttons = []

    def _show_home(self):
        self.current_title = "Início"
        self.page_title.setLabel("Explore o IL PLAY")
        self.page_index = 0
        self.current_items = [
            {
                "label": label,
                "category": key,
                "thumbnail": ICON,
                "plot": "Abrir catálogo de " + label.lower()
            }
            for label, key in CATEGORIES
        ]
        self._render_cards()
        self._set_status("Interface IL PLAY • Catálogos fornecidos pelo BrazucaPlay")

    def _render_cards(self):
        self._clear_dynamic_controls()
        start = self.page_index * 6
        visible = self.current_items[start:start + 6]

        if not visible:
            empty = xbmcgui.ControlLabel(
                340, 230, 800, 60, "Nenhum conteúdo encontrado nesta categoria.",
                textColor="0xFFE8E5F0", font="font16"
            )
            self.addControl(empty)
            self.dynamic_controls.append(empty)

        for local_index, entry in enumerate(visible):
            item_index = start + local_index
            column = local_index % 3
            row = local_index // 3
            x = 340 + column * 292
            y = 205 + row * 220

            art = entry.get("thumbnail") or ICON
            image = xbmcgui.ControlImage(x, y, 258, 142, art)
            self.addControl(image)
            self.dynamic_controls.append(image)

            label = entry.get("label") or "Sem título"
            button = xbmcgui.ControlButton(
                x, y + 145, 258, 38, label,
                focusTexture="", noFocusTexture="",
                textColor="0xFFEDE8F7", focusedColor="0xFFCB9BFF",
                font="font13", alignment=2
            )
            self.addControl(button)
            self.dynamic_controls.append(button)
            self.card_buttons.append((button.getId(), item_index))

            plot = (entry.get("plot") or "").replace("\n", " ").strip()
            if len(plot) > 62:
                plot = plot[:59].rstrip() + "..."
            if plot:
                description = xbmcgui.ControlLabel(
                    x + 4, y + 184, 250, 30, plot,
                    textColor="0xFFBDB5CC", font="font10"
                )
                self.addControl(description)
                self.dynamic_controls.append(description)

        total_pages = max(1, (len(self.current_items) + 5) // 6)
        if total_pages > 1:
            if self.page_index > 0:
                previous = xbmcgui.ControlButton(
                    870, 635, 150, 36, "‹  ANTERIOR",
                    focusTexture="", noFocusTexture="",
                    textColor="0xFFEDE8F7", focusedColor="0xFFCB9BFF",
                    font="font12", alignment=2
                )
                self.addControl(previous)
                self.dynamic_controls.append(previous)
                self.page_buttons.append((previous.getId(), -1))
            if self.page_index < total_pages - 1:
                following = xbmcgui.ControlButton(
                    1030, 635, 150, 36, "PRÓXIMO  ›",
                    focusTexture="", noFocusTexture="",
                    textColor="0xFFEDE8F7", focusedColor="0xFFCB9BFF",
                    font="font12", alignment=2
                )
                self.addControl(following)
                self.dynamic_controls.append(following)
                self.page_buttons.append((following.getId(), 1))

    def _open_category(self, key, label):
        try:
            self.current_title = label
            self.page_title.setLabel(label)
            self.page_index = 0
            self._set_status("Carregando " + label + "...")
            self.current_items = self.backend.open_category(key)
            self._render_cards()
            self._set_status("{} • {} itens".format(label, len(self.current_items)))
            if self.card_buttons:
                self.setFocus(self.getControl(self.card_buttons[0][0]))
        except ProviderError as exc:
            self._set_status("Falha ao carregar o catálogo.")
            xbmcgui.Dialog().ok("IL PLAY", str(exc))

    def _open_entry(self, entry):
        try:
            if entry.get("category"):
                self._open_category(entry["category"], entry["label"])
            elif entry.get("is_folder"):
                self.history.append((self.current_title, self.current_items, self.page_index))
                self.current_title = entry.get("label", "Catálogo")
                self.page_title.setLabel(self.current_title)
                self.page_index = 0
                self._set_status("Abrindo " + self.current_title + "...")
                self.current_items = self.backend.open_path(entry["file"])
                self._render_cards()
                self._set_status("{} • {} itens".format(self.current_title, len(self.current_items)))
                if self.card_buttons:
                    self.setFocus(self.getControl(self.card_buttons[0][0]))
            else:
                # O plugin fornecedor recebe a solicitação e resolve o stream.
                xbmc.Player().play(entry["file"])
        except ProviderError as exc:
            xbmcgui.Dialog().ok("IL PLAY", str(exc))

    def onClick(self, control_id):
        for button_id, key, label in self.category_buttons:
            if control_id == button_id:
                self.history = []
                self._open_category(key, label)
                return

        for button_id, item_index in self.card_buttons:
            if control_id == button_id and 0 <= item_index < len(self.current_items):
                self._open_entry(self.current_items[item_index])
                return

        for button_id, direction in self.page_buttons:
            if control_id == button_id:
                self.page_index += direction
                self._render_cards()
                if self.card_buttons:
                    self.setFocus(self.getControl(self.card_buttons[0][0]))
                return

    def onAction(self, action):
        action_id = action.getId()
        if action_id in (9, 10, 13, 92, 216):
            if self.history:
                self.current_title, self.current_items, self.page_index = self.history.pop()
                self.page_title.setLabel(self.current_title)
                self._render_cards()
                self._set_status("{} • {} itens".format(self.current_title, len(self.current_items)))
            elif self.current_title != "Início":
                self._show_home()
            else:
                self.close()


def provider_is_available():
    """Confirma o provedor consultando diretamente o gerenciador de add-ons."""
    try:
        provider = xbmcaddon.Addon(id="plugin.video.BrazucaPlay.Matrix")
        return (
            provider.getAddonInfo("id") == "plugin.video.BrazucaPlay.Matrix"
            and bool(provider.getAddonInfo("version"))
        )
    except Exception as exc:
        xbmc.log(
            "IL PLAY: provedor BrazucaPlay Matrix indisponível: {}".format(exc),
            xbmc.LOGWARNING
        )
        return False


def run():
    if not provider_is_available():
        xbmcgui.Dialog().ok(
            "IL PLAY",
            "O Kodi não conseguiu acessar o provedor BrazucaPlay Matrix.\n"
            "Confirme se ele está ativado e tente novamente."
        )
        return
    window = ILPlayWindow()
    window.doModal()
    del window


if __name__ == "__main__":
    run()
