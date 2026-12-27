# -*- coding: utf-8 -*-
"""IL PLAY 2.1.4 - interface Smart TV para Kodi Matrix e versões compatíveis."""
import os
import sys
import xbmc
import xbmcaddon
import xbmcgui

ADDON = xbmcaddon.Addon()
ADDON_PATH = ADDON.getAddonInfo("path") or os.path.dirname(__file__)
if ADDON_PATH and ADDON_PATH not in sys.path:
    sys.path.insert(0, ADDON_PATH)

try:
    from resources.lib.brazuca_backend import BrazucaBackend, ProviderError
    BACKEND_IMPORT_ERROR = None
except Exception as exc:
    BrazucaBackend = None
    BACKEND_IMPORT_ERROR = exc

ADDON_ID = "plugin.video.ilplay"
PROVIDER_ID = "plugin.video.BrazucaPlay.Matrix"
ICON = os.path.join(ADDON_PATH, "icon.png")
FANART = os.path.join(ADDON_PATH, "fanart.jpg")

CATEGORIES = [
    ("TV AO VIVO", "tv", "Canais e programação ao vivo"),
    ("FILMES", "filmes", "Lançamentos e catálogo de filmes"),
    ("SÉRIES", "series", "Temporadas e episódios"),
    ("DESENHOS", "desenhos", "Animações para toda a família"),
    ("ANIMES", "animes", "Mundos e histórias em anime"),
    ("DORAMAS", "doramas", "Séries asiáticas"),
    ("NOVELAS", "novelas", "Novelas e folhetins"),
]

# A janela usa uma área de referência 1280x720, padrão da interface do Kodi.
SCREEN_W = 1280
SCREEN_H = 720
ITEMS_PER_PAGE = 6


def log(message, level=xbmc.LOGINFO):
    xbmc.log("IL PLAY: " + str(message), level)


class ILPlayWindow(xbmcgui.WindowDialog):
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
        self.category_buttons = []
        self._build()
        self._show_home()

    def _add(self, control, dynamic=False):
        self.addControl(control)
        if dynamic:
            self.dynamic_controls.append(control)
        return control

    def _build(self):
        self.setProperty("ILPLAY", "true")

        # Fundo geral e painel lateral.
        if os.path.isfile(FANART):
            self._add(xbmcgui.ControlImage(
                0, 0, SCREEN_W, SCREEN_H, FANART,
                colorDiffuse="0xFF171020"
            ))
            self._add(xbmcgui.ControlImage(
                0, 0, 292, SCREEN_H, FANART,
                colorDiffuse="0xD910091D"
            ))
            # Faixa de destaque no topo da área de conteúdo.
            self._add(xbmcgui.ControlImage(
                310, 18, 950, 150, FANART,
                colorDiffuse="0xB84B2370"
            ))

        self._add(xbmcgui.ControlLabel(
            38, 34, 230, 58, "IL PLAY",
            textColor="0xFFFFFFFF", font="font30"
        ))
        self._add(xbmcgui.ControlLabel(
            40, 91, 230, 32, "SEU ENTRETENIMENTO EM UM SÓ LUGAR",
            textColor="0xFFE0D2F2", font="font10"
        ))
        self._add(xbmcgui.ControlLabel(
            40, 160, 220, 28, "EXPLORAR",
            textColor="0xFFC99AFF", font="font12"
        ))

        y = 202
        for label, key, description in CATEGORIES:
            button = xbmcgui.ControlButton(
                32, y, 238, 46, label,
                focusTexture="", noFocusTexture="",
                textColor="0xFFE8E2F0", focusedColor="0xFFFFFFFF",
                disabledColor="0xFF77717F", font="font14", alignment=0
            )
            self._add(button)
            self.category_buttons.append((button.getId(), key, label))
            y += 51

        self.home_button = xbmcgui.ControlButton(
            32, 590, 238, 46, "⌂   INÍCIO",
            focusTexture="", noFocusTexture="",
            textColor="0xFFDCC7F5", focusedColor="0xFFFFFFFF",
            font="font13", alignment=0
        )
        self._add(self.home_button)

        self.page_title = self._add(xbmcgui.ControlLabel(
            340, 48, 760, 48, "Bem-vindo ao IL PLAY",
            textColor="0xFFFFFFFF", font="font24"
        ))
        self.page_subtitle = self._add(xbmcgui.ControlLabel(
            342, 100, 800, 30,
            "Filmes, séries, canais, desenhos e muito mais.",
            textColor="0xFFF0E5FA", font="font12"
        ))
        self._add(xbmcgui.ControlLabel(
            1030, 42, 190, 26, "IL PLAY  •  2.1.4",
            textColor="0xFFFFD5A6", font="font11"
        ))
        self._add(xbmcgui.ControlLabel(
            340, 680, 870, 24, "CATÁLOGOS E REPRODUÇÃO  •  BRAZUCAPLAY MATRIX",
            textColor="0xFFB8B2C5", font="font10"
        ))
        self.status = self._add(xbmcgui.ControlLabel(
            340, 650, 870, 24, "Interface pronta.",
            textColor="0xFFD8C5EF", font="font11"
        ))

        try:
            self.setFocus(self.getControl(self.category_buttons[0][0]))
        except Exception:
            pass

    def _set_status(self, message):
        try:
            self.status.setLabel(str(message))
        except Exception:
            pass

    def _set_title(self, title, subtitle=""):
        self.current_title = title
        self.page_title.setLabel(title)
        self.page_subtitle.setLabel(subtitle)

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
        self.history = []
        self.page_index = 0
        self.current_items = [
            {
                "label": label,
                "category": key,
                "thumbnail": ICON,
                "plot": description,
            }
            for label, key, description in CATEGORIES
        ]
        self._set_title("Bem-vindo ao IL PLAY", "Filmes, séries, canais, desenhos e muito mais.")
        self._render_cards()
        self._set_status("Catálogos e reprodução fornecidos pelo BrazucaPlay Matrix.")

    def _render_cards(self):
        self._clear_dynamic_controls()
        start = self.page_index * ITEMS_PER_PAGE
        visible = self.current_items[start:start + ITEMS_PER_PAGE]

        if not visible:
            message = xbmcgui.ControlLabel(
                360, 310, 780, 54, "Nenhum conteúdo encontrado nesta categoria.",
                textColor="0xFFE8E5F0", font="font16"
            )
            self._add(message, True)
            return

        for local_index, entry in enumerate(visible):
            item_index = start + local_index
            column = local_index % 3
            row = local_index // 3
            x = 330 + column * 300
            y = 205 + row * 205
            art = entry.get("thumbnail") or ICON

            if art:
                image = xbmcgui.ControlImage(
                    x + 5, y, 248, 124, art
                )
                self._add(image, True)

            label = (entry.get("label") or "Sem título").strip()
            button = xbmcgui.ControlButton(
                x, y + 128, 258, 40, label,
                focusTexture="", noFocusTexture="",
                textColor="0xFFF1ECF7", focusedColor="0xFFD7B2FF",
                disabledColor="0xFF77717F", font="font14", alignment=2
            )
            self._add(button, True)
            self.card_buttons.append((button.getId(), item_index))

            plot = (entry.get("plot") or "").replace("\\n", " ").strip()
            if len(plot) > 82:
                plot = plot[:79].rstrip() + "..."
            if plot:
                desc = xbmcgui.ControlLabel(
                    x + 5, y + 171, 248, 28, plot,
                    textColor="0xFFBDB5CC", font="font10"
                )
                self._add(desc, True)

        total_pages = max(1, (len(self.current_items) + ITEMS_PER_PAGE - 1) // ITEMS_PER_PAGE)
        if total_pages > 1:
            self._add(xbmcgui.ControlLabel(
                790, 630, 180, 24,
                "Página {} de {}".format(self.page_index + 1, total_pages),
                textColor="0xFFD0C8DA", font="font10"
            ), True)
            if self.page_index > 0:
                previous = xbmcgui.ControlButton(
                    965, 622, 112, 34, "‹ ANTERIOR",
                    focusTexture="", noFocusTexture="",
                    textColor="0xFFEDE8F7", focusedColor="0xFFCB9BFF",
                    font="font10", alignment=2
                )
                self._add(previous, True)
                self.page_buttons.append((previous.getId(), -1))
            if self.page_index < total_pages - 1:
                following = xbmcgui.ControlButton(
                    1080, 622, 120, 34, "PRÓXIMA ›",
                    focusTexture="", noFocusTexture="",
                    textColor="0xFFEDE8F7", focusedColor="0xFFCB9BFF",
                    font="font10", alignment=2
                )
                self._add(following, True)
                self.page_buttons.append((following.getId(), 1))

    def _show_error(self, title, message):
        self._set_status(message)
        log("{}: {}".format(title, message), xbmc.LOGERROR)
        xbmcgui.Dialog().ok(title, message)

    def _open_category(self, key, label):
        self.page_index = 0
        self._set_title(label, "Conectando ao catálogo do BrazucaPlay Matrix...")
        self._set_status("Carregando {}...".format(label))
        log("Solicitando categoria '{}'.".format(key))
        try:
            self.current_items = self.backend.open_category(key)
            self._render_cards()
            count = len(self.current_items)
            self.page_subtitle.setLabel("{} itens encontrados.".format(count))
            self._set_status("{} • {} itens".format(label, count))
            if self.card_buttons:
                self.setFocus(self.getControl(self.card_buttons[0][0]))
        except ProviderError as exc:
            self.current_items = []
            self._render_cards()
            self._show_error("IL PLAY - catálogo", str(exc))
        except Exception as exc:
            self.current_items = []
            self._render_cards()
            self._show_error("IL PLAY - erro", "Falha inesperada ao abrir o catálogo: {}".format(exc))

    def _open_entry(self, entry):
        if entry.get("category"):
            self._open_category(entry["category"], entry["label"])
            return
        try:
            file_path = entry.get("file", "")
            if not file_path:
                raise ProviderError("Este item não possui um endereço de reprodução.")
            if entry.get("is_folder"):
                self.history.append((self.current_title, self.page_subtitle.getLabel(),
                                     self.current_items[:], self.page_index))
                title = entry.get("label") or "Catálogo"
                self._set_title(title, "Carregando conteúdo...")
                self._set_status("Abrindo {}...".format(title))
                self.page_index = 0
                self.current_items = self.backend.open_path(file_path)
                self._render_cards()
                self.page_subtitle.setLabel("{} itens encontrados.".format(len(self.current_items)))
                self._set_status("{} • {} itens".format(title, len(self.current_items)))
                if self.card_buttons:
                    self.setFocus(self.getControl(self.card_buttons[0][0]))
            else:
                log("Iniciando reprodução: {}".format(file_path))
                xbmc.Player().play(file_path)
                self._set_status("Solicitação de reprodução enviada ao Kodi.")
        except ProviderError as exc:
            self._show_error("IL PLAY - conteúdo", str(exc))
        except Exception as exc:
            self._show_error("IL PLAY - reprodução", str(exc))

    def onClick(self, control_id):
        if control_id == self.home_button.getId():
            self._show_home()
            return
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
                total_pages = max(1, (len(self.current_items) + ITEMS_PER_PAGE - 1) // ITEMS_PER_PAGE)
                self.page_index = max(0, min(total_pages - 1, self.page_index + direction))
                self._render_cards()
                if self.card_buttons:
                    self.setFocus(self.getControl(self.card_buttons[0][0]))
                return

    def onAction(self, action):
        action_id = action.getId()
        # Não fecha a interface ao pressionar STOP durante uma reprodução.
        if action_id in (9, 10, 92):
            if self.history:
                self.current_title, subtitle, self.current_items, self.page_index = self.history.pop()
                self._set_title(self.current_title, subtitle)
                self._render_cards()
                self._set_status("{} • {} itens".format(self.current_title, len(self.current_items)))
                if self.card_buttons:
                    self.setFocus(self.getControl(self.card_buttons[0][0]))
            elif self.current_title != "Início" and self.current_title != "Bem-vindo ao IL PLAY":
                self._show_home()
            else:
                self.close()


def provider_is_available():
    try:
        provider = xbmcaddon.Addon(id=PROVIDER_ID)
        provider_id = provider.getAddonInfo("id")
        version = provider.getAddonInfo("version")
        return provider_id == PROVIDER_ID and bool(version)
    except Exception as exc:
        log("Provedor não encontrado ou desativado: {}".format(exc), xbmc.LOGWARNING)
        return False


def run():
    if BACKEND_IMPORT_ERROR is not None:
        message = "Não foi possível carregar o módulo interno do IL PLAY: {}".format(BACKEND_IMPORT_ERROR)
        log(message, xbmc.LOGERROR)
        xbmcgui.Dialog().ok("IL PLAY - erro de inicialização", message)
        return
    if not provider_is_available():
        xbmcgui.Dialog().ok(
            "IL PLAY",
            "O provedor BrazucaPlay Matrix não está disponível.\n"
            "Ative o add-on e tente novamente."
        )
        return
    try:
        window = ILPlayWindow()
        window.doModal()
        del window
    except Exception as exc:
        log("Falha ao iniciar a janela: {}".format(exc), xbmc.LOGERROR)
        xbmcgui.Dialog().ok("IL PLAY - erro", "A interface não conseguiu iniciar: {}".format(exc))


if __name__ == "__main__":
    run()
