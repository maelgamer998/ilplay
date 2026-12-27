# -*- coding: utf-8 -*-
import sys
try:
    import six
except:
    xbmc.executebuiltin("UpdateLocalAddons()")
    xbmc.executebuiltin("UpdateAddonRepos()")
    xbmc.executebuiltin('InstallAddon(script.module.six)')
    xbmc.executebuiltin('SendClick(11)')
    exit()
if six.PY2:
    reload(sys)
    sys.setdefaultencoding('utf8')
    from io import open
try:
    import cookielib
except ImportError:
    import http.cookiejar as cookielib
try:
    import urllib.parse as urllib
except ImportError:
    import urllib
try:
    import urllib2
except ImportError:
    import urllib.request as urllib2
if six.PY3:
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from urllib.parse import urlparse, parse_qsl, parse_qs
    from kodi_six import xbmc, xbmcgui, xbmcplugin, xbmcaddon, xbmcvfs
else:
    from BaseHTTPServer import HTTPServer, BaseHTTPRequestHandler
    from urlparse import urlparse, parse_qsl, parse_qs
    try:
        from kodi_six import xbmc, xbmcgui, xbmcplugin, xbmcaddon, xbmcvfs
    except:
        xbmc.executebuiltin("UpdateLocalAddons()")
        xbmc.executebuiltin("UpdateAddonRepos()")
        xbmc.executebuiltin('InstallAddon(script.module.kodi-six)')
        xbmc.executebuiltin('SendClick(11)')
        exit()
import threading, traceback, re, os, base64, codecs, time, requests, random
import sqlite3, ast, hashlib, zlib, datetime
from datetime import datetime, timedelta
import xml.etree.ElementTree as ET
try:
    from urllib3.util.retry import Retry
except ImportError:
    from requests.packages.urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter
try:
    import json
except:
    import simplejson as json
try:
    # Ativa DNS globalmente com múltiplos servidores
    from codec import DNSOverride
    DNSOverride(dns_servers=["1.1.1.1", "8.8.8.8", "9.9.9.9"])
except:
    pass

versao = '23.12.26'
donatemsg = '[B]Obrigado pela sua doação [COLOR gold]S2[/COLOR][/B]'
WOVY_URL = '\x77\x34\x72\x44\x70\x73\x4f\x6b\x77\x35\x7a\x44\x6c\x4d\x4b\x7a\x77\x70\x5f\x43\x6f\x63\x4f\x51\x77\x71\x44\x43\x6c\x4d\x4b\x6b\x77\x71\x4c\x44\x69\x38\x4f\x57\x77\x70\x37\x44\x6f\x38\x4f\x43\x77\x36\x33\x44\x6b\x38\x4f\x61\x77\x36\x54\x43\x6d\x56\x37\x43\x71\x63\x4b\x55\x77\x35\x62\x44\x6c\x63\x4f\x59'
OVERFLIXTV_HOST = '\x77\x77\x77\x2e\x6f\x76\x65\x72\x66\x6c\x69\x78\x2e\x63\x6f\x64\x65\x73'
BUNNYCDN_HOST = '\x6e\x65\x74\x63\x69\x6e\x65\x62\x73\x2e\x6c\x61\x74'
HUB_DOMAIN = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x70\x74\x2e\x70\x6f\x72\x6e\x68\x75\x62\x2e\x63\x6f\x6d'

# Defina um timeout padrão global
TIMEOUT_DEFAULT = (5, 10)

useragent = 'Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36' #Chrome/131.0.0.0
sec_ch_ua = '"Google Chrome";v="148", "Not-A.Brand";v="8", "Chromium";v="148"'
compatible = 'C6D687E256371626E6F6464616D223531386F2D6F636E237F6279656D65727F666E29716C607163657A7162726F2F2A33707474786'
basedem = compatible[::-1]
CHBase = base64.b16decode(basedem).decode('utf-8')

addon = xbmcaddon.Addon()
addon_name = addon.getAddonInfo('name')
addon_id = xbmcaddon.Addon().getAddonInfo('id')
icon = addon.getAddonInfo('icon')
addon_version = addon.getAddonInfo('version')
canais_adultos = xbmcaddon.Addon().getSetting("canais_extra")
player_opt = xbmcaddon.Addon().getSetting("player_opt")
ffmpeg_opt = xbmcaddon.Addon().getSetting("ffmpeg_opt")
redecanais_opt = xbmcaddon.Addon().getSetting("redecanais_opt")
repeat_opt = xbmcaddon.Addon().getSetting("repeat_opt")
ch_layout = xbmcaddon.Addon().getSetting("ch_layout")
disable_canais_extra = xbmcaddon.Addon().getSetting("disable_canais_extra")
features_enable = xbmcaddon.Addon().getSetting("features_enable")
features_pass = xbmcaddon.Addon().getSetting("features_pass")
playlist_command = 'lsname'
translate = xbmcvfs.translatePath if six.PY3 else xbmc.translatePath
profile = translate(addon.getAddonInfo('profile')) if six.PY3 else translate(addon.getAddonInfo('profile')).decode('utf-8')
home = translate(addon.getAddonInfo('path')) if six.PY3 else translate(addon.getAddonInfo('path')).decode('utf-8')
favorites = os.path.join(profile, 'favorites.dat')
favoritos = xbmcaddon.Addon().getSetting("favoritos")
#CERT_FILE = translate('special://xbmc/system/certs/cacert.pem')
CUSTOM_ADDON_LINK = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2e\x67\x69\x74\x68\x75\x62\x2e\x69\x6f\x2f\x62\x72\x61\x7a\x75\x63\x61\x70\x6c\x61\x79\x2f\x3f\x75\x70\x64\x61\x74\x65\x3d\x25\x73\x2e\x7a\x69\x70\x26\x61\x64\x64\x6f\x6e\x3d\x25\x73'%(addon_id, '\x32\x6e\x39\x48\x7a\x24\x25\x32\x36\x50\x50\x4d\x7a\x25\x32\x36\x21\x72\x6e\x48\x65\x6b\x72\x51')
addon_data_path = translate(os.path.join('special://home/userdata/addon_data', addon_id))
watch_later_path = addon_data_path
watch_later_approved = {
    'tvshows': ['resolver1_tvshows=','resolver2_tvshows='],
    'episodes': ['resolver1_episodes=','resolver2_episodes=']
}
if not 'content_status' in globals():
    globals()["content_status"] = {
        'active_menu': 'unknown',
        'watch_later_url': 'unknown',
        'watch_later_name': 'unknown',
        'watch_later_season': 'unknown'
    }
if not 'pesquisa_desativar' in globals():
    globals()["pesquisa_desativar"] = ""

if sys.argv[1] == 'removerEPG':
    arquivo = os.path.join(profile, "epg.db")
    exists = os.path.isfile(arquivo)
    if exists:
        try:
            os.remove(arquivo)
            xbmc.executebuiltin("Notification("+addon_name+", [B]EPG removido com sucesso![/B]"+",600,"+icon+")")
        except:
            pass
    else:
        xbmc.executebuiltin("Notification("+addon_name+", [B]EPG não encontrado.[/B]"+",600,"+icon+")")
    xbmcaddon.Addon().setSetting("epg_last", "")
    xbmc.sleep(2000)
    exit()

if sys.argv[1] == 'SetPass':
    addonID = xbmcaddon.Addon().getAddonInfo('id')
    addon_data_path = translate(os.path.join('special://home/userdata/addon_data', addonID))
    if os.path.exists(addon_data_path)==False:
        os.mkdir(addon_data_path)
    xbmc.sleep(4)
    arquivo = os.path.join(addon_data_path, "pass.txt")
    exists = os.path.isfile(arquivo)
    keyboard = xbmcaddon.Addon().getSetting("keyboard")
    if exists == False:
        password = '0000'
        p_encoded = base64.b64encode(password.encode()).decode('utf-8')
        p_file1 = open(arquivo,'w', encoding='utf-8')
        p_file1.write(p_encoded)
        p_file1.close()
        xbmc.sleep(4)
        p_file = open(arquivo,'r+', encoding='utf-8')
        p_file_read = p_file.read()
        p_file_b64_decode = base64.b64decode(p_file_read).decode('utf-8')
        dialog = xbmcgui.Dialog()
        ps = dialog.numeric(0, 'Insira a senha atual:')
        if ps == p_file_b64_decode:
            ps2 = dialog.numeric(0, 'Insira a nova senha:')
            if ps2 != '':
                ps2_b64 = base64.b64encode(ps2.encode()).decode('utf-8')
                p_file = open(arquivo,'w', encoding='utf-8')
                p_file.write(ps2_b64)
                p_file.close()
                xbmc.executebuiltin("Notification("+addon_name+", [B]Senha alterada com sucesso![/B]"+",600,"+icon+")")
            else:
                xbmc.executebuiltin("Notification("+addon_name+", [B]Não foi possivel alterar a senha![/B]"+",600,"+icon+")")
        else:
            xbmc.executebuiltin("Notification("+addon_name+", [B]Senha invalida![/B]"+",600,"+icon+")")
    else:
        p_file = open(arquivo,'r+', encoding='utf-8')
        p_file_read = p_file.read()
        p_file_b64_decode = base64.b64decode(p_file_read).decode('utf-8')
        dialog = xbmcgui.Dialog()
        ps = dialog.numeric(0, 'Insira a senha atual:')
        if ps == p_file_b64_decode:
            ps2 = dialog.numeric(0, 'Insira a nova senha:')
            if ps2 != '':
                ps2_b64 = base64.b64encode(ps2.encode()).decode('utf-8')
                p_file = open(arquivo,'w', encoding='utf-8')
                p_file.write(ps2_b64)
                p_file.close()
                xbmc.executebuiltin("Notification("+addon_name+", [B]Senha alterada com sucesso![/B]"+",600,"+icon+")")
            else:
                xbmc.executebuiltin("Notification("+addon_name+", [B]Não foi possivel alterar a senha![/B]"+",600,"+icon+")")
        else:
            xbmc.executebuiltin("Notification("+addon_name+", [B]Senha invalida![/B]"+",600,"+icon+")")
    exit()

if sys.argv[1] == 'limparFavoritos':
    arquivo = os.path.join(profile, "favorites.dat")
    exists = os.path.isfile(arquivo)
    if exists:
        try:
            os.remove(arquivo)
            xbmc.executebuiltin("Notification("+addon_name+", [B]Favoritos removido com sucesso![/B]"+",600,"+icon+")")
        except:
            pass
    else:
        xbmc.executebuiltin("Notification("+addon_name+", [B]Favoritos não encontrado![/B]"+",600,"+icon+")")
    xbmc.sleep(2000)
    exit()

if sys.argv[1] == 'controledospais':
    addon.setSettingBool(id='disable_canais_extra', value=True)
    xbmc.executebuiltin("Notification("+addon_name+", [B]Opção desativada![/B]"+",600,"+icon+")")
    exit()

def siteoficial():
    """Abre o Site do projeto dependendo da plataforma."""
    import webbrowser
    ANDROID_ACTION = 'StartAndroidActivity(,android.intent.action.VIEW,,%s)'
    if xbmc.getCondVisibility('system.platform.windows'):
        webbrowser.open(CUSTOM_ADDON_LINK)
    elif xbmc.getCondVisibility('system.platform.android'):
        xbmc.executebuiltin(ANDROID_ACTION % CUSTOM_ADDON_LINK)

def abrir_url(url):
    """Abre a URL dependendo da plataforma."""
    import webbrowser
    ANDROID_ACTION = 'StartAndroidActivity(,android.intent.action.VIEW,,%s)'
    if xbmc.getCondVisibility('system.platform.windows'):
        webbrowser.open(url)
    elif xbmc.getCondVisibility('system.platform.android'):
        xbmc.executebuiltin(ANDROID_ACTION % url)

def mostrar_opcoes_pagamento():
    """Exibe opções de pagamento e retorna a escolha."""
    dialog = xbmcgui.Dialog()
    donatetext = '[B][COLOR white]DOAR COM[/COLOR] [COLOR gold]%s[/COLOR][/B]'
    return dialog.select(
        "[B]Escolha uma forma de [COLOR gold]doação[/COLOR][/B]",
        [donatetext % 'MERCADO PAGO', donatetext % 'PAYPAL', donatetext % 'PICPAY']
    )

def processar_mercado_pago():
    """Processa doações via Mercado Pago."""
    dialog = xbmcgui.Dialog()
    donatetext = '[B][COLOR white]DOAR[/COLOR] [COLOR gold]R$ %s[/COLOR][/B]'
    escolha = dialog.select("[B]Escolha o valor[/B]", [donatetext % value for value in range(5, 31)])
    MERCADO_PAGO_URLS = {
        0: 'https://mpago.la/1vSohb3',
        1: 'https://mpago.la/2BGTnJz',
        2: 'https://mpago.la/1toxKcu',
        3: 'https://mpago.la/1JuqwoC',
        4: 'https://mpago.la/22M7EVK',
        5: 'https://mpago.la/2SWsUSM',
        6: 'https://mpago.la/27qTDPZ',
        7: 'https://mpago.la/1qNwS7j',
        8: 'https://mpago.la/2pzM3jH',
        9: 'https://mpago.la/2jEKXum',
        10: 'https://mpago.la/1gYaNa1',
        11: 'https://mpago.la/2NJ57dY',
        12: 'https://mpago.la/2StB4BU',
        13: 'https://mpago.la/1Pqgz3y',
        14: 'https://mpago.la/1jgLHZT',
        15: 'https://mpago.la/1UowrWh',
        16: 'https://mpago.la/2hym37i',
        17: 'https://mpago.la/2NpkzNY',
        18: 'https://mpago.la/1SdWshX',
        19: 'https://mpago.la/2aPxuth',
        20: 'https://mpago.la/2pYMak2',
        21: 'https://mpago.la/2SbGnhu',
        22: 'https://mpago.la/2mNZueg',
        23: 'https://mpago.la/1Mdd1Gd',
        24: 'https://mpago.la/2fw9M2R',
        25: 'https://mpago.la/1Bd4PLB',
    }
    if escolha in MERCADO_PAGO_URLS:
        abrir_url(MERCADO_PAGO_URLS[escolha])

def processar_paypal():
    """Processa doações via PayPal."""
    dialog = xbmcgui.Dialog()
    escolha = dialog.select("[B]Escolha a moeda[/B]", ["[B]R$ [COLOR gold]REAIS[/COLOR][/B]", "[B]USD [COLOR gold]DOLAR[/COLOR][/B]"])
    PAYPAL_URLS = {
        "BRL": "https://www.paypal.com/cgi-bin/webscr?cmd=_donations&business=WDBB7ADQCPJQE&item_name=Streamer+S.A&currency_code=BRL&source=url",
        "USD": "https://www.paypal.com/cgi-bin/webscr?cmd=_donations&business=WDBB7ADQCPJQE&item_name=Streamer+S.A&currency_code=USD&source=url",
    }
    if escolha == 0:
        abrir_url(PAYPAL_URLS["BRL"])
    elif escolha == 1:
        abrir_url(PAYPAL_URLS["USD"])

def processar_picpay():
    """Processa doações via PicPay."""
    PICPAY_URL = "https://app.picpay.com/user/brazucaplay"
    abrir_url(PICPAY_URL)

def donate_consider():
    try:
        show_msg = False
        now = datetime.now().strftime('%y%m%d')
        donate_setting = addon.getSetting("donate_consider")

        if donate_setting and donate_setting <= now:
            show_msg = True
        elif not donate_setting:
            show_msg = True

        if show_msg:
            if xbmcgui.Dialog().yesno(
                'Considere fazer uma doação:',
                '[B]Você pode ajudar com uma pequena doação, '
                '[COLOR gray]é opcional podendo continuar utilizando sem fazer uma doação.[/COLOR][CR][CR]'
                '[COLOR blue]●[/COLOR] [COLOR gold]Deseja contribuir?[/COLOR][/B]'
            ):
                escolha = mostrar_opcoes_pagamento()
                if escolha == 0:
                    processar_mercado_pago()
                elif escolha == 1:
                    processar_paypal()
                elif escolha == 2:
                    processar_picpay()

                xbmcgui.Dialog().ok("[B]Obrigado![/B]", "[B]Sua contribuição é muito importante! [COLOR gold]S2[/COLOR][/B]")
                addon.setSetting("donate_consider", (datetime.now() + timedelta(days=31)).strftime('%y%m%d'))
            else:
                addon.setSetting("donate_consider", (datetime.now() + timedelta(days=31)).strftime('%y%m%d'))
    except Exception as e:
        pass

if sys.argv[1] == 'donatemercadopago':
    processar_mercado_pago()
    exit()

if sys.argv[1] == 'donatepaypal':
    processar_paypal()
    exit()

if sys.argv[1] == 'donatepicpay':
    processar_picpay()
    exit()

if sys.argv[1] == 'siteoficial':
    siteoficial()
    exit()

addon_handle = int(sys.argv[1])

if os.path.exists(favorites)==True:
    FAV = open(favorites, 'r', encoding='utf-8').read()
else:
    FAV = {}

def hash_url(url):
    try:
        """Gera um hash SHA-256 de um URL para uso como chave de cache."""
        return hashlib.sha256(url.encode('utf-8')).hexdigest()
    except:
        return url

class EPGManager:
    def __init__(self, db_path="epg.db"):
        self.db_path = db_path

    def _abrir_conexao(self):
        """Abre conexão se o arquivo e tabela existirem, senão retorna None."""
        if not os.path.exists(self.db_path):
            return None, None
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # verifica se a tabela epg existe
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='epg'")
        if not cursor.fetchone():
            conn.close()
            return None, None
        return conn, cursor

    def listar_programacao(self, quantidade=2):
        conn, cursor = self._abrir_conexao()
        if not conn:
            return {}  # retorna vazio se não há DB ou tabela

        agora = int(time.time())
        resultados = {}

        cursor.execute("SELECT DISTINCT channel FROM epg")
        canais = [row[0] for row in cursor.fetchall()]

        for canal in canais:
            cursor.execute("""
                SELECT title, description, start, stop
                FROM epg
                WHERE channel = ?
                  AND stop > ?
                ORDER BY start ASC
                LIMIT ?
            """, (canal, agora, quantidade))
            resultados[canal] = cursor.fetchall()

        conn.close()
        return resultados

    def listar_por_canal(self, canal, quantidade=5):
        conn, cursor = self._abrir_conexao()
        if not conn:
            return []  # retorna lista vazia

        agora = int(time.time())
        cursor.execute("""
            SELECT title, description, start, stop
            FROM epg
            WHERE channel = ?
              AND stop > ?
            ORDER BY start ASC
            LIMIT ?
        """, (canal, agora, quantidade))
        programas = cursor.fetchall()
        conn.close()
        return programas

    def listar_intervalo(self, canal, inicio, fim):
        conn, cursor = self._abrir_conexao()
        if not conn:
            return []  # retorna lista vazia

        cursor.execute("""
            SELECT title, description, start, stop
            FROM epg
            WHERE channel = ?
              AND start >= ?
              AND stop <= ?
            ORDER BY start ASC
        """, (canal, inicio, fim))
        programas = cursor.fetchall()
        conn.close()
        return programas

    def formatar_titulo(self, titulo, inicio, fim):
        """Formata o título no padrão visual do XML antigo."""
        inicio_fmt = datetime.fromtimestamp(inicio).strftime("%H:%M")
        fim_fmt = datetime.fromtimestamp(fim).strftime("%H:%M")

        return " - [B][COLOR white]{0}[/COLOR][/B][CR][COLOR gold][B]{1} - {2}[/B][/COLOR]".format(
            titulo, inicio_fmt, fim_fmt
        )

    def _truncar_texto(self, texto, limite=190):
        """
        Trunca o texto até o limite sem cortar palavras no meio.
        Retorna o texto truncado + '...' apenas se necessário.
        """
        if len(texto) <= limite:
            return texto  # não precisa truncar

        corte = texto.rfind(" ", 0, limite)
        if corte == -1:
            corte = limite

        return texto[:corte] + "..."

    def get_epg(self, epg_dict, canal):
        """
        Recebe o dict {'BandRede.br': [(title, desc, start, stop), ...]}
        Retorna (epg, desc).
        """
        programas = epg_dict.get(canal, [])
        epg = ""
        desc_lista = []

        for title, description, start, stop in programas:
            horario = datetime.fromtimestamp(start).strftime("%H:%M")
            titulo = "[B][COLOR gold]{0}[/COLOR] - {1}[/B]".format(horario, title)
            sinopse = ""

            if not epg:
                epg = self.formatar_titulo(title, start, stop)

                if description:
                    descricao_curta = self._truncar_texto(description, 190)
                sinopse = "[CR][B][COLOR silver]{0}[/COLOR][CR][COLOR skyblue]Próximos programas:[/COLOR][/B]".format(
                    descricao_curta if description else 'Nenhuma informação disponível.'
                )
                
                titulo = "[B][COLOR skyblue]{0}:[/COLOR] {1}".format("Agora", titulo)

            desc_lista.append(titulo + sinopse)

        desc = "[CR]".join(desc_lista) if desc_lista else ""
        return epg, desc

class CacheDatabase:
    """
    Gerencia as operações de cache síncronas usando SQLite.
    Foca na persistência (leitura, escrita, exclusão) de dados cacheados 
    para serem usados por futuras funções de conexão. Os dados de resposta
    são armazenados compactados via Zlib.
    """

    def __init__(self, db_name='cache.db'):
        self.db_name = db_name
        self.create_table()
        self.ensure_schema()  # garante que payload existe, senão recria
        self.cleanup(optimize=True)
    
    def create_table(self):
        """Cria a tabela de cache se ela não existir, usando BLOB para dados compactados."""
        db_dir = os.path.dirname(self.db_name)
        if db_dir and not os.path.isdir(db_dir):
            try:
                os.makedirs(db_dir)
            except OSError:
                return False
        try:
            with sqlite3.connect(self.db_name) as db:
                db.execute("""
                    CREATE TABLE IF NOT EXISTS cache (
                        url TEXT,
                        method TEXT,
                        payload BLOB,
                        expire REAL,
                        response_text BLOB,
                        response_headers BLOB,
                        response_cookies BLOB,
                        PRIMARY KEY (url, method, payload)
                    )
                """)
                db.execute("""
                    CREATE TABLE IF NOT EXISTS metadata (
                        key TEXT PRIMARY KEY,
                        value REAL
                    )
                """)
                db.commit()
        except sqlite3.Error:
            return False

    def ensure_schema(self):
        """
        Garante que a tabela 'cache' tenha o schema atualizado.
        Se não tiver a coluna 'payload', recria a base do zero.
        """
        try:
            with sqlite3.connect(self.db_name) as db:
                cursor = db.execute("PRAGMA table_info(cache)")
                columns = [row[1] for row in cursor.fetchall()]
                if "payload" not in columns:
                    db.close()
                    if os.path.exists(self.db_name):
                        os.remove(self.db_name)
                    self.create_table()
        except sqlite3.Error:
            self.create_table()
    
    def check_optimization_status(self, db):
        """Verifica se o VACUUM pode ser executado (apenas uma vez a cada 24h)."""
        try:
            now = int(time.time())
            vacuum_interval = 86400
            cursor = db.execute("SELECT value FROM metadata WHERE key = 'last_vacuum'")
            last_vacuum_ts = cursor.fetchone()
            if last_vacuum_ts:
                last_vacuum_ts = last_vacuum_ts[0]
                if now < last_vacuum_ts:
                    return False
            new_ts = now + vacuum_interval
            db.execute("INSERT OR REPLACE INTO metadata (key, value) VALUES ('last_vacuum', ?)", (new_ts,))
            db.commit()
            return True
        except sqlite3.Error:
            return False
    
    def cleanup(self, optimize=False):
        """Remove entradas expiradas e, se 'optimize' for True, executa VACUUM."""
        try:
            now_timestamp = int(time.time())
            with sqlite3.connect(self.db_name) as db:
                db.execute("DELETE FROM cache WHERE expire < ?", (now_timestamp,))
                if optimize and self.check_optimization_status(db):
                    db.execute("VACUUM")
                db.commit()
        except sqlite3.Error:
            pass

    def get_cache(self, url, method, payload=None):
        """Recupera dados cacheados de um URL, método e payload específicos."""
        try:
            compressed_payload = zlib.compress(str(payload).encode('utf-8')) if payload else zlib.compress(b"")
            with sqlite3.connect(self.db_name) as db:
                cursor = db.execute(
                    "SELECT * FROM cache WHERE url = ? AND method = ? AND payload = ?",
                    (url, method, compressed_payload)
                )
                result = cursor.fetchone()
                if result:
                    return {
                        'expire': int(result[3]),
                        'response_text': result[4],
                        'response_headers': result[5],
                        'response_cookies': result[6]
                    }
                return None
        except sqlite3.Error:
            return None

    def delete_cache(self, url, method, payload=None):
        """Remove uma entrada de cache específica."""
        try:
            compressed_payload = zlib.compress(str(payload).encode('utf-8')) if payload else zlib.compress(b"")
            with sqlite3.connect(self.db_name) as db:
                db.execute(
                    "DELETE FROM cache WHERE url = ? AND method = ? AND payload = ?",
                    (url, method, compressed_payload)
                )
                db.commit()
        except sqlite3.Error:
            pass

    def cache_limit(self, cache_config=None):
        """Calcula o timestamp de expiração com base na configuração de cache."""
        now = int(time.time())  # timestamp atual
        if not cache_config:
            return now + 1800  # 30 min padrão
        unit = cache_config.get('format')
        limit = cache_config.get('limit', 30)
        if unit == 'days':
            return now + limit * 86400
        elif unit == 'hours':
            return now + limit * 3600
        elif unit == 'minutes':
            return now + limit * 60
        return now + 1800

    def save_cache(self, url, method, cache_config, 
                   response_headers, response_cookies, 
                   response_text, payload=None):
        """Salva ou atualiza os dados da resposta no cache, usando Zlib para compressão."""
        expire_timestamp = self.cache_limit(cache_config)
        headers_str = str(response_headers)
        cookies_str = str(response_cookies)
        payload_str = str(payload) if payload is not None else ""
        compressed_text = zlib.compress(response_text.encode('utf-8'))
        compressed_headers = zlib.compress(headers_str.encode('utf-8'))
        compressed_cookies = zlib.compress(cookies_str.encode('utf-8'))
        compressed_payload = zlib.compress(payload_str.encode('utf-8'))
        if six.PY2:
            compressed_text = buffer(compressed_text)
            compressed_headers = buffer(compressed_headers)
            compressed_cookies = buffer(compressed_cookies)
            compressed_payload = buffer(compressed_payload)
        try:
            with sqlite3.connect(self.db_name) as db:
                cursor = db.execute(
                    "SELECT * FROM cache WHERE url = ? AND method = ? AND payload = ?",
                    (url, method, compressed_payload)
                )
                exists = cursor.fetchone()
                if not exists:
                    db.execute("""
                        INSERT INTO cache (url, method, payload, expire, response_text, response_headers, response_cookies)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (url, method, compressed_payload, expire_timestamp, compressed_text, compressed_headers, compressed_cookies))
                else:
                    db.execute("""
                        UPDATE cache SET expire = ?, response_text = ?, response_headers = ?, response_cookies = ?
                        WHERE url = ? AND method = ? AND payload = ?
                    """, (expire_timestamp, compressed_text, compressed_headers, compressed_cookies, url, method, compressed_payload))
                db.commit()
        except sqlite3.Error:
            pass

    def get_decoded_cache_data(self, cache_data):
        """Descomprime e desserializa os dados do cache recuperados do banco de dados."""
        try:
            text_bytes = zlib.decompress(cache_data['response_text'])
            text = text_bytes.decode('utf-8')
            headers_bytes = zlib.decompress(cache_data['response_headers'])
            headers_str = headers_bytes.decode('utf-8')
            response_headers = ast.literal_eval(headers_str)
            cookies_bytes = zlib.decompress(cache_data['response_cookies'])
            cookies_str = cookies_bytes.decode('utf-8')
            response_cookies = ast.literal_eval(cookies_str)
            return {
                'text': text,
                'headers': response_headers,
                'cookies': response_cookies,
                'expire': cache_data['expire']
            }
        except Exception:
            return {}

# --- Inicialização do Cache ---
cache_db_path = os.path.join(addon_data_path, 'cache.db')
cache_manager = CacheDatabase(db_name=cache_db_path)

def notify(message, timeShown=5000, sound=False):
    xbmcgui.Dialog().notification(addon_name, message, icon, timeShown, sound)

def monitor_switch():
    monitor = xbmc.Monitor()
    while not monitor.waitForAbort(3):
        pass

def corrigir_texto(texto, modo=None):
    if isinstance(texto, six.binary_type):
        texto = texto.decode('utf-8')
    if six.PY2:
        import HTMLParser
        parser = HTMLParser.HTMLParser()
    else:
        import html as parser
    texto = parser.unescape(texto)
    texto = texto.strip()
    if modo == 'upper':
        return texto.upper()
    elif modo == 'lower':
        return texto.lower()
    elif modo == 'title':
        return texto.title()
    return texto

def get_search_string(heading='', message=''):
    """Ask the user for a search string"""
    search_string = None
    keyboard = xbmc.Keyboard(message, heading)
    keyboard.doModal()
    if keyboard.isConfirmed():
        search_string = keyboard.getText()
        search_string = search_clean(search_string).lower()
    return search_string

def update_dict(existing={}, pos=None, key='', value=''):
    keys = list(existing.keys())
    keys.insert(pos, key)
    return {k: existing.get(k, value) for k in keys}

def create_retry_session(
    total_retries=3,
    backoff_factor=0.3,
    status_forcelist=(429, 500, 502, 503, 504),
    session=None
):
    """
    :param total_retries: Total number of retry attempts before giving up.
    :param backoff_factor: Exponential backoff factor between retry attempts.
    :param status_forcelist: HTTP status codes that trigger retries.
    :param session: (Optional) Existing session to apply configuration to.
    """
    session = session or requests.Session()
    retry = Retry(
        total=total_retries,
        read=total_retries,
        connect=1,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
        allowed_methods=("GET", "POST", "PUT", "DELETE", "HEAD", "OPTIONS"),
        raise_on_status=False
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

def getRedirect(url,referer=False,origin=False,custom_useragent=False):
    try:
        try:
            import urllib.request as urllib2
        except ImportError:
            import urllib2
        request_headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'sec-ch-ua': sec_ch_ua,
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': custom_useragent or useragent
        }
        if referer:
            request_headers = update_dict(request_headers, 3, 'Referer', referer)
        if origin:
            request_headers = update_dict(request_headers, 3, 'Origin', origin)
        request = urllib2.Request(url, headers=request_headers)
        response = urllib2.urlopen(request).geturl()
        return response
    except:
        pass

def manage_cloudrequest(expected_version='1.0.0'):
    try:
        import zipfile, io
        cloud_path = os.path.join(home, 'cloudrequest')
        init_file = os.path.join(cloud_path, 'requests_toolbelt', '__init__.py')
        
        def get_zip_url():
            return '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2e\x67\x69\x74\x68\x75\x62\x2e\x69\x6f\x2f\x62\x72\x61\x7a\x75\x63\x61\x70\x6c\x61\x79\x2f\x61\x64\x64\x6f\x6e\x73\x2f\x63\x6c\x6f\x75\x64\x72\x65\x71\x75\x65\x73\x74\x2d\x70\x79\x33\x2e\x7a\x69\x70' if six.PY3 else \
                   '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2e\x67\x69\x74\x68\x75\x62\x2e\x69\x6f\x2f\x62\x72\x61\x7a\x75\x63\x61\x70\x6c\x61\x79\x2f\x61\x64\x64\x6f\x6e\x73\x2f\x63\x6c\x6f\x75\x64\x72\x65\x71\x75\x65\x73\x74\x2d\x70\x79\x32\x2e\x7a\x69\x70'
        
        def extract_zip():
            r = requests.get(get_zip_url(), stream=True)
            with zipfile.ZipFile(io.BytesIO(r.content)) as z:
                z.extractall(home)
        
        def version_ok():
            try:
                with open(init_file, encoding='utf-8') as f:
                    content = f.read()
                version = re.search(r"__version__ = '(.*?)'", content)
                return version and version.group(1) == expected_version
            except Exception:
                return False
        
        if not os.path.exists(cloud_path):
            extract_zip()
        elif not version_ok():
            extract_zip()
        
    except Exception:
        notify('[B]Erro ao importar plugin![/B]')

def getMovieData(
    url,
    referer=None,
    origin=None,
    custom_useragent=None,
    post=None,
    form_data=True,
    head=False,
    cookies=None,
    getcookies=False,
    replace_headers=None,
    append_headers=None,
    proxy=False,
    getrequest=False,
    remove_forcelist=None,
    timeout=TIMEOUT_DEFAULT,
    verify=True,
    retry=True,
    cache=30,
    use_cloudrequest=False
):
    try:
        method = 'POST' if post else 'HEAD' if head else 'GET'
        url_hash = hash_url(url)
        if cache:
            cache_data = cache_manager.get_cache(url_hash, method, post)
            if cache_data and cache_data['expire'] > int(time.time()):
                decoded_data = cache_manager.get_decoded_cache_data(cache_data)
                # Decodificar o texto e cookies/headers
                response = decoded_data['text']
                response_cookies = decoded_data['cookies']
                response_headers = decoded_data['headers']
                if head:
                    # Se for HEAD, retorna apenas os headers
                    return response_headers
                if getcookies:
                    # Se pedir cookies, retorna texto e cookies
                    return response, response_cookies
                # Retorno padrão: apenas o texto
                return response
        request_headers = replace_headers if replace_headers else {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'sec-ch-ua': sec_ch_ua,
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': custom_useragent or useragent
        }
        if referer:
            request_headers = update_dict(request_headers, 3, 'Referer', referer)
        if origin:
            request_headers = update_dict(request_headers, 3, 'Origin', origin)
        if append_headers:
            request_headers.update(append_headers)
        if 'gist.githubusercontent.com' in url: # 429: Too Many Requests
            remove_forcelist = [429]
        status_forcelist = [429, 500, 502, 503, 504]
        if remove_forcelist:
            status_forcelist = [x for x in status_forcelist if x not in remove_forcelist]
        session = None
        if not use_cloudrequest:
            session = create_retry_session(status_forcelist=status_forcelist) if retry else requests
        elif use_cloudrequest:
            manage_cloudrequest()
            import cloudrequest
            session = cloudrequest.create_scraper(
                sess=create_retry_session(),
                browser={'browser': 'firefox','platform': 'windows','mobile': False}
            )
        try:
            import platform
            node = platform.node().lower()
        except:
            node = ''
        try:
            import certifi
            ssl_verify = certifi.where()
        except:
            ssl_verify = True
        if verify:
            verify = ssl_verify if not node == 'xboxone' else False
        if cookies and post:
            if form_data:
                request = session.post(url, headers=request_headers, cookies=cookies, data=post, timeout=timeout, verify=verify)
            else:
                request = session.post(url, headers=request_headers, cookies=cookies, json=post, timeout=timeout, verify=verify)
        elif cookies:
            request = session.get(url, headers=request_headers, cookies=cookies, timeout=timeout, verify=verify)
        elif post:
            if form_data:
                request = session.post(url, headers=request_headers, data=post, timeout=timeout, verify=verify)
            else:
                request = session.post(url, headers=request_headers, json=post, timeout=timeout, verify=verify)
        elif head:
            request = session.head(url, headers=request_headers, timeout=timeout, verify=verify)
            return request
        else:
            request = session.get(url, headers=request_headers, timeout=timeout, verify=verify)
            # Bit.ly Fix
            if urlparse(request.url).netloc == 'bit.ly':
                match = re.search('\x68\x72\x65\x66\x3d\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22\x5c\x73\x2b\x69\x64\x3d\x22\x61\x63\x74\x69\x6f\x6e\x3a\x63\x6f\x6e\x74\x69\x6e\x75\x65\x5f\x73\x6d\x22', request.text)
                if match: request = session.get(match.group(1), headers=request_headers, timeout=timeout, verify=verify)
        request.encoding = 'utf-8'
        response = request.text
        response_cookies = request.cookies.get_dict()
        response_headers = dict(request.headers)
        # Salvar no Cache se a configuração foi fornecida e o status for 2xx (OK)
        if cache and 200 <= request.status_code < 300:
            # Configuração de cache
            cache_config = {
                'limit': cache,
                'format': 'minutes'
            }
            cache_manager.save_cache(
                url_hash,
                method,
                cache_config,
                response_headers,
                response_cookies,
                response,
                post
            )
        if getrequest:
            return request
        if getcookies:
            return response, response_cookies
        return response
    except requests.exceptions.SSLError as e:
        return getMovieData(url,referer,origin,custom_useragent,post,form_data,head,cookies,getcookies,replace_headers,proxy,getrequest,remove_forcelist,timeout,verify=False,retry=retry,cache=cache,use_cloudrequest=use_cloudrequest)
    except Exception as e:
        return ''

def getWVMData(url,referer,custom_useragent,CloudIP=False,CloudInfo=False,post=False,verify=True):
    try:
        manage_cloudrequest()
        WOVY_URI = decode(features_pass, WOVY_URL)
        import cloudrequest
        request_headers = {}
        if '\x2f\x74\x76\x2f' in url:
            request_headers = {
                'Host':urlparse(url).netloc,
                'upgrade-insecure-requests':'1',
                'user-agent':custom_useragent,
                'accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                'x-requested-with':'\x63\x6f\x6d\x2e\x61\x70\x70\x2e\x77\x61\x74\x63\x68\x75\x67',
                'sec-fetch-site':'same-origin',
                'sec-fetch-mode':'navigate',
                'sec-fetch-user':'?1',
                'sec-fetch-dest':'document',
                'referer':referer,
                'accept-encoding':'gzip, deflate',
                'accept-language':'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7'
            }
        elif '\x61\x6a\x61\x78\x2f\x65\x6d\x62\x65\x64' in url or '/api/watch' in url:
            request_headers = {
                'Host':urlparse(url).netloc,
                'accept':'*/*',
                #'x-requested-with':'XMLHttpRequest',
                'x-requested-with':'\x63\x6f\x6d\x2e\x61\x70\x70\x2e\x77\x61\x74\x63\x68\x75\x67',
                'user-agent':custom_useragent,
                'content-type':'application/json',
                'origin':WOVY_URI,
                'sec-fetch-site':'same-origin',
                'sec-fetch-mode':'cors',
                'sec-fetch-dest':'empty',
                'referer':referer,
                'accept-encoding':'gzip, deflate',
                'accept-language':'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7'
            }
        elif 'proxy/m3u8' in url:
            request_headers = {
                'Host':urlparse(url).netloc,
                'upgrade-insecure-requests':'1',
                'user-agent':custom_useragent,
                'accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                'x-requested-with':'\x63\x6f\x6d\x2e\x61\x70\x70\x2e\x77\x61\x74\x63\x68\x75\x67',
                'sec-fetch-site':'cross-site',
                'sec-fetch-mode':'navigate',
                'sec-fetch-user':'?1',
                'sec-fetch-dest':'iframe',
                'referer':'%s/'%WOVY_URI,
                'accept-encoding':'gzip, deflate',
                'accept-language':'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7'
            }
        else:
            request_headers = {
                'Host':urlparse(url).netloc,
                'user-agent':custom_useragent,
                'accept':'*/*',
                'origin':referer,
                'x-requested-with':'\x63\x6f\x6d\x2e\x61\x70\x70\x2e\x77\x61\x74\x63\x68\x75\x67',
                'sec-fetch-site':'same-site',
                'sec-fetch-mode':'cors',
                'sec-fetch-dest':'empty',
                'referer':referer + '/',
                'accept-encoding':'gzip, deflate',
                'accept-language':'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7'
            }
        s = cloudrequest.create_scraper(browser={'browser': 'firefox','platform': 'windows','mobile': False})
        if post:
            request = s.post(url, data=post, headers=request_headers, timeout=TIMEOUT_DEFAULT, verify=verify)
        else:
            request = s.get(url, headers=request_headers, timeout=TIMEOUT_DEFAULT, verify=verify)
        request.encoding = 'utf-8'
        response = request.text
        if CloudInfo:
            return response,request.cookies.get_dict()
        else:
            return response
    except requests.exceptions.SSLError as e:
        return getWVMData(url,referer,custom_useragent,CloudIP,CloudInfo,post,verify=False)
    except:
        return ''

def resolver_api(params):
    endpoints = [
        '\x61\x70\x69\x2e\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x6f\x6e\x6c\x69\x6e\x65',
        '\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x66\x6c\x79\x2e\x64\x65\x76'
    ]
    token = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJyZXNvbHZlciIsInJvbGUiOiJ1c2VyIiwiaWF0IjoxNzc5MDk4OTczfQ.WzQBuOqMai96Afleh9g-i7NXo6h-YsjPUbOgxlUqVsU'
    headers = {'Authorization': 'Bearer %s'%token}
    payload = urllib.quote(base64.b64encode(str(params).encode('utf-8')).decode('utf-8'))
    for host in endpoints:
        try:
            url = 'https://{}/?resolver={}'.format(host, payload)
            response = getMovieData(url, append_headers=headers)
            if response:
                return json.loads(response)
        except:
            pass
    return {'success': False, 'error': 'not found'}

def custom_proxy(host,referer='',origin='',post='',head='',cache='',headers=''):
    try:
        import ast
        params = {'action':'get'}
        if post:
            params.update({'action':'post'})
        if head:
            params.update({'action':'head'})
        params.update({'host':host,'referer':referer,'origin':origin,'post':post,'cache':cache,'headers':headers})
        res = resolver_api(params).get('result')
        if head:
            return ast.literal_eval(base64.b64decode(res.encode('utf-8')).decode('utf-8'))
        return base64.b64decode(res.encode('utf-8')).decode('utf-8')
    except:
        return ''

def features_checker():
    try:
        if six.PY3: import hashlib
        if six.PY3: from hmac import compare_digest
        if six.PY2: import hashlib
        if six.PY2: from hmac import compare_digest
        if six.PY2: import binascii
        SALT = b'l$k\xe1\x80\xfc\xee\xb5\xd6\xdc\xb1\xd3\xb8\x9ad7\xbf"8\x9b\x176\x1e\xed\xf1\x1a\x1f\xb2\x8d\xb9\xd0z'
        hashed_pw = 'caeecdb4fd0d61bedb64a98db944fb8f2d7f2f790f0d84d34a79c06972a99409'
        if six.PY3: hashed_pw_verify = hashlib.pbkdf2_hmac("sha256", features_pass.encode(), SALT, 4096).hex()
        if six.PY2: hashed_pw_verify = hashlib.pbkdf2_hmac("sha256", features_pass.encode(), SALT, 4096)
        if six.PY2: hashed_pw_verify = binascii.hexlify(hashed_pw_verify)
        if compare_digest(hashed_pw, hashed_pw_verify):
            return hashed_pw_verify
        return ''
    except:
        return ''

def SendErrorLog(log):
    try:
        request_headers = {
            '\x61\x70\x69\x6b\x65\x79': '\x65\x79\x4a\x68\x62\x47\x63\x69\x4f\x69\x4a\x49\x55\x7a\x49\x31\x4e\x69\x49\x73\x49\x6e\x52\x35\x63\x43\x49\x36\x49\x6b\x70\x58\x56\x43\x4a\x39\x2e\x65\x79\x4a\x70\x63\x33\x4d\x69\x4f\x69\x4a\x7a\x64\x58\x42\x68\x59\x6d\x46\x7a\x5a\x53\x49\x73\x49\x6e\x4a\x6c\x5a\x69\x49\x36\x49\x6d\x70\x73\x64\x6d\x5a\x79\x5a\x48\x5a\x36\x65\x47\x64\x33\x65\x58\x68\x6d\x63\x58\x68\x6c\x65\x47\x74\x6b\x49\x69\x77\x69\x63\x6d\x39\x73\x5a\x53\x49\x36\x49\x6e\x4e\x6c\x63\x6e\x5a\x70\x59\x32\x56\x66\x63\x6d\x39\x73\x5a\x53\x49\x73\x49\x6d\x6c\x68\x64\x43\x49\x36\x4d\x54\x63\x77\x4f\x44\x55\x33\x4f\x54\x63\x32\x4e\x53\x77\x69\x5a\x58\x68\x77\x49\x6a\x6f\x79\x4d\x44\x49\x30\x4d\x54\x55\x31\x4e\x7a\x59\x31\x66\x51\x2e\x33\x33\x59\x50\x64\x63\x46\x54\x70\x6b\x35\x66\x6f\x32\x4d\x57\x34\x46\x75\x33\x6b\x68\x36\x32\x51\x6d\x61\x43\x39\x30\x37\x63\x4b\x75\x37\x49\x56\x32\x70\x61\x4f\x2d\x6f',
            '\x41\x75\x74\x68\x6f\x72\x69\x7a\x61\x74\x69\x6f\x6e': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImpsdmZyZHZ6eGd3eXhmcXhleGtkIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTcwODU3OTc2NSwiZXhwIjoyMDI0MTU1NzY1fQ.33YPdcFTpk5fo2MW4Fu3kh62QmaC907cKu7IV2paO-o',
            '\x50\x72\x65\x66\x65\x72': '\x72\x65\x74\x75\x72\x6e\x3d\x72\x65\x70\x72\x65\x73\x65\x6e\x74\x61\x74\x69\x6f\x6e'
        }
        s = create_retry_session()
        agora = datetime.now()
        agora = agora.strftime("%d/%m/%y %H:%M:%S")
        json_data = {'id': log,'day': agora}
        if log.startswith('\x6d\x69\x78\x3d'):
            request = s.post('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x6a\x6c\x76\x66\x72\x64\x76\x7a\x78\x67\x77\x79\x78\x66\x71\x78\x65\x78\x6b\x64\x2e\x73\x75\x70\x61\x62\x61\x73\x65\x2e\x63\x6f\x2f\x72\x65\x73\x74\x2f\x76\x31\x2f\x6c\x6f\x67\x73\x32', headers=request_headers, json=json_data, timeout=TIMEOUT_DEFAULT)
        else:
            request = s.post('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x6a\x6c\x76\x66\x72\x64\x76\x7a\x78\x67\x77\x79\x78\x66\x71\x78\x65\x78\x6b\x64\x2e\x73\x75\x70\x61\x62\x61\x73\x65\x2e\x63\x6f\x2f\x72\x65\x73\x74\x2f\x76\x31\x2f\x6c\x6f\x67\x73', headers=request_headers, json=json_data, timeout=TIMEOUT_DEFAULT)
        if request.status_code == 201 or request.status_code == 200:
            if not '.proxy_error' in log: notify('[B]Link não encontrado - reportado ao centro de logs.[/B]',1000)
        else:
            if not '.proxy_error' in log: notify('[B]Este link já foi reportado ao centro de logs.[/B]',1000)
    except:
        notify('[B]Falha ao reportado ao centro de logs.[/B]',1000)

def get_platform():
    """Retorna o nome da plataforma detectada pelo XBMC/Kodi."""
    platforms = {
        'system.platform.osx': "OSX",
        'system.platform.atv2': "ATV2",
        'system.platform.ios': "iOS",
        'system.platform.windows': "Windows",
        'system.platform.android': "Linux/Android",
        'system.platform.linux.raspberrypi': "Linux/RPi",
        'system.platform.linux': "Linux",
    }

    try:
        for condition, name in platforms.items():
            if xbmc.getCondVisibility(condition):
                return name
        return "Unknown"
    except Exception:
        return "Unknown"

def gerar_uuid5(string):
    import uuid
    namespace = uuid.UUID("12345678-1234-5678-1234-567812345678")
    return str(uuid.uuid5(namespace, string))

def localizar_water_later(stream):
    def remove_symbols(title):
        """Remove formatação para criar chave interna limpa"""
        return re.sub(r'\[.*?\]', '', title).strip()
    filepath = os.path.join(watch_later_path, "watch_later.json")
    formatos_video = [".mp4",".avi",".mkv",".webm",".ogv",".mpeg",".mov",".flv",".wmv"]
    # Verifica se o arquivo JSON existe
    if not os.path.exists(filepath):
        return stream
    # Carrega o JSON
    try:
        with codecs.open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
    except Exception as e:
        xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Erro ao carregar[/B]", icon, 5000)
        return
    data = data.get('series', {})
    for series_name in data:
        seasons = data.get(series_name, {}).get('temporadas', {})
        for series_seasons in seasons:
            episodes = seasons.get(series_seasons, [])
            for series_episodes,episode_id in episodes:
                if episode_id == gerar_uuid5(stream) if not stream.startswith('watch_later=') else stream.split('watch_later=')[1]:
                    formatos_video = [".mp4",".avi",".mkv",".webm",".ogv",".mpeg",".mov",".flv",".wmv"]
                    url_episodio = os.path.join(watch_later_path, "watch_later", "series", remove_symbols(series_name), remove_symbols(series_seasons), series_episodes)
                    return url_episodio
    return stream

def watch_later_menu(mode=False):
    def normalize_key(key):
        """Remove caracteres especiais e espaços extras para comparação correta"""
        if six.PY2:
            key = key.strip().encode("utf-8") if isinstance(key, unicode) else key.strip()
        else:
            key = key.strip()
        return re.sub(r'\[.*?\]', '', key)
    def remove_symbols(title):
        """Remove formatação para criar chave interna limpa"""
        return re.sub(r'\[.*?\]', '', title).strip()
    filepath = os.path.join(addon_data_path, "watch_later.json")
    formatos_video = [".mp4",".avi",".mkv",".webm",".ogv",".mpeg",".mov",".flv",".wmv"]
    # Verifica se o arquivo JSON existe
    if not os.path.exists(filepath):
        xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Não há conteúdos salvos![/B]", icon, 5000)
        return
    # Carrega o JSON
    try:
        with codecs.open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
    except Exception as e:
        xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Erro ao carregar[/B]", icon, 5000)
        return
    # Adiciona o menu das séries
    if not mode:
        params = [
            ('FILMES','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x64\x31\x31\x79\x37\x33\x73\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x6a\x77\x72\x31\x51\x37\x50\x2e\x6a\x70\x67'),
            ('ANIMES','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x67\x79\x68\x49\x34\x43\x62\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x32\x74\x36\x4e\x37\x75\x6b\x2e\x6a\x70\x67'),
            ('SERIES','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x43\x54\x69\x79\x65\x35\x6f\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x71\x49\x47\x59\x55\x77\x53\x2e\x6a\x70\x67'),
            ('DORAMAS','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x41\x63\x72\x6b\x5a\x6e\x45\x2e\x70\x6e\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x6d\x61\x67\x65\x2e\x74\x6d\x64\x62\x2e\x6f\x72\x67\x2f\x74\x2f\x70\x2f\x6f\x72\x69\x67\x69\x6e\x61\x6c\x2f\x37\x42\x6f\x52\x68\x67\x38\x7a\x58\x50\x30\x63\x61\x39\x5a\x71\x6c\x34\x70\x38\x6c\x6c\x43\x46\x52\x32\x50\x2e\x6a\x70\x67'),
            ('DESENHOS','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x58\x61\x74\x4d\x69\x6b\x4f\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x58\x32\x47\x4d\x33\x54\x68\x2e\x6a\x70\x67'),
            ('NOVELAS','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x6e\x4a\x31\x48\x47\x71\x57\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x6f\x56\x56\x49\x39\x37\x55\x2e\x6a\x70\x67')
        ]
        for selected,thumbnail,fanart in params:
            selected_search = selected.lower()
            quantity = len(data.get(selected_search, {}))
            addDir('[B][COLOR gold]●[/COLOR] [COLOR white]%s[/COLOR] [COLOR blue](%s)[/COLOR][/B]'%(selected,quantity),selected_search,18,thumbnail,fanart,'[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, os conteúdos que são salvos para assistir mais tarde ficam todos reunidos aqui para assistir quando quiser.[/COLOR][/B]','','')
    if mode and mode.startswith('show_temps='):
        # Adiciona o menu das temporadas
        mode,serie_name = mode.split('show_temps=')[1].split('|')
        # Buscar a chave correspondente no JSON
        for key in data.get(mode, {}):
            if normalize_key(key) == normalize_key(serie_name):
                serie_name = key  # Usa a chave exata do JSON
                break
        serie_info = data.get(mode, {}).get(serie_name, {})
        thumbnail = serie_info.get('thumbnail', '')
        fanart = serie_info.get('fanart', '')
        description = serie_info.get('description', '')
        for key, item in serie_info.items():
            if key == 'thumbnail' or key == 'fanart' or key == 'description':
                continue
            for temporada in sorted(item):
                url_temporada = "show_episodes={}|{}|{}".format(mode, serie_name, temporada)
                addDir(temporada, url_temporada, mode=18, iconimage=thumbnail, fanart=fanart, description=description, genre="", date="")
    elif mode and mode.startswith('show_episodes='):
        # Adiciona o menu das temporadas
        mode,serie_name,temporada = mode.split('show_episodes=')[1].split('|')
        # Buscar a chave correspondente no JSON
        for key in data.get(mode, {}):
            if normalize_key(key) == normalize_key(serie_name):
                serie_name = key  # Usa a chave exata do JSON
                break
        serie_info = data.get(mode, {}).get(serie_name, {})
        # Buscar chave correspondente no JSON
        for key in serie_info.get('temporadas', {}):
            if normalize_key(key) == normalize_key(temporada):
                temporada = key  # Usa a chave exata que existe no JSON
                break
        thumbnail = serie_info.get('thumbnail', '')
        fanart = serie_info.get('fanart', '')
        description = serie_info.get('description', '')
        # Adiciona os episódios dentro da temporada
        for episodio,episodio_id in sorted(serie_info.get('temporadas', {}).get(temporada, {})):
            url_episodio = 'watch_later=%s'%episodio_id #os.path.join(watch_later_path, "watch_later", mode, remove_symbols(serie_name), remove_symbols(temporada), episodio)
            episodio = [episodio.replace(ep,'') for ep in formatos_video][0]
            addLink('[B]%s[/B]'%episodio, url_episodio, mode=16, iconimage=thumbnail, fanart=fanart, description=description, genre="", date="")
    elif mode:
        for series_name in sorted(data.get(mode, {})):
            # Buscar a chave correspondente no JSON
            serie_data = data.get(mode, {}).get(series_name, {})
            thumbnail = serie_data.get('thumbnail', '')
            fanart = serie_data.get('fanart', '')
            description = serie_data.get('description', '')
            uri = '{}|{}'.format(mode, series_name)
            if 'unknown' in serie_data['temporadas']:
                # Adiciona os episódios dentro da temporada
                for episodio,episodio_id in sorted(serie_data['temporadas']['unknown']):
                    episodio = [episodio.replace(ep,'') for ep in formatos_video][0]
                    url_episodio = 'watch_later=%s'%episodio_id #os.path.join(watch_later_path, "watch_later", mode, series_name, 'unknown', episodio)
                    addLink('[B]%s[/B]'%episodio, url_episodio, mode=16, iconimage=thumbnail, fanart=fanart, description=description, genre="", date="")
            else:
                addDir(series_name, 'show_temps=%s'%uri, 18, thumbnail, fanart, description, '', '')

def watch_later_downloader(url, url_resolver, series_name, temporada, filename_base, thumbnail, fanart, description):
    def extract_header_value(url, header_name):
        value = url.split(header_name)[1]
        try:
            value = value.split("&")[0]
        except:
            pass
        try:
            value = unquote_plus(value)
        except:
            pass
        try:
            value = unquote(value)
        except:
            pass
        return value
    def remove_symbols(title):
        """Remove formatação para criar chave interna limpa"""
        return re.sub(r'\[.*?\]', '', title).strip()
    active_menu = content_status['active_menu']
    if active_menu == 'unknown':
        xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Categoria não encontrada - Volte ao menu anterior e tente novamente.[/B]", icon, 5000)
        return
    folder = os.path.join(watch_later_path, "watch_later", active_menu, remove_symbols(series_name), remove_symbols(temporada))
    if not os.path.exists(folder):  # Verifica se a pasta já existe
        os.makedirs(folder)  # Cria a pasta se não existir
    # Obter headers
    headers = {
        "User-Agent": useragent,
        "Connection": "keep-alive"
    }
    if '|' in url:
        if "User-Agent=" in url:
            headers["User-Agent"] = extract_header_value(url, "User-Agent=")
        if "Referer=" in url:
            headers["Referer"] = extract_header_value(url, "Referer=")
        if "Origin=" in url:
            headers["Origin"] = extract_header_value(url, "Origin=")
        url = url.split('|')[0] # Extrair url
    response = requests.get(url, stream=True, headers=headers)
    content_type = response.headers.get("Content-Type", "")
    # Lista de formatos de vídeo suportados
    formatos_video = {
        "video/mp4": "mp4",
        "video/x-msvideo": "avi",
        "video/x-matroska": "mkv",
        "video/webm": "webm",
        "video/ogg": "ogv",
        "video/mpeg": "mpeg",
        "video/quicktime": "mov",
        "video/x-flv": "flv",
        "video/x-ms-wmv": "wmv"
    }
    # Determina a extensão do vídeo
    extensao = formatos_video.get(content_type, "mp4")  # Se não identificado, usa mp4 como padrão
    filename_base = remove_symbols(filename_base)
    filename = "{}.{}".format(filename_base, extensao)  # Adiciona a extensão ao nome do episódio
    filepath = os.path.join(folder, filename)
    # Verifica se o arquivo já existe
    if os.path.exists(filepath):
        xbmcgui.Dialog().notification("[B]Download Cancelado[/B]", "[B]{} já existe.[/B]".format(filename_base), icon, 5000)
        return
    dialog = xbmcgui.DialogProgress()
    dialog.create("[B]Download Manager[/B]", "[B]Baixando {}[/B]".format(filename_base))
    total_size = int(response.headers.get("Content-Length", 0))
    downloaded_size = 0
    start_time = time.time()
    try:
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(chunk_size=1024 * 1024):  # Lê 1 MB por vez
                if not chunk:
                    break
                file.write(chunk)
                downloaded_size += len(chunk)
                elapsed_time = time.time() - start_time
                speed = (float(downloaded_size) / elapsed_time) / (1024 * 1024) if elapsed_time > 0 else 0
                progress = (float(downloaded_size) / float(total_size)) * 100 if total_size > 0 else 0
                dialog.update(int(progress), "[B]Progresso: {:.2f}%[CR]Velocidade: {:.2f} MB/s[/B]".format(progress, speed))
                if dialog.iscanceled():
                    xbmcgui.Dialog().notification("[B]Download Cancelado[/B]", "[B]O usuário cancelou o download.[/B]", icon, 5000)
                    raise Exception("Cancelado pelo usuário")
        dialog.close()
        xbmcgui.Dialog().notification("[B]Download Concluído[/B]", "[B]{} foi baixado com sucesso![/B]".format(filename_base), icon, 5000)
        # Salva informações no JSON com a extensão correta do episódio
        watch_later_json(series_name, url_resolver, temporada, filename, thumbnail, fanart, description)
    except Exception:
        if os.path.exists(filepath):
            os.remove(filepath)  # Remove apenas o arquivo de vídeo, mantendo a pasta intacta
        dialog.close()
        xbmcgui.Dialog().notification("[B]Download Cancelado[/B]", "[B]O arquivo foi excluído.[/B]", icon, 5000)

def watch_later_json(series_name, url_resolver, temporada, filename, thumbnail, fanart, description):
    active_menu = content_status['active_menu']
    if not os.path.exists(addon_data_path):
        os.makedirs(addon_data_path)  
    filepath = os.path.join(addon_data_path, "watch_later.json")
    existing_data = {}
    if os.path.exists(filepath):
        try:
            with codecs.open(filepath, "r", encoding="utf-8") as file:
                existing_data = json.load(file)
        except Exception:
            existing_data = {}
    if six.PY2 and isinstance(series_name, str):
        series_name = unicode(series_name, "utf-8")
    # Criar chave limpa para referência interna
    if active_menu not in existing_data:
        existing_data[active_menu] = {}
    # Verificar se a chave limpa já existe no JSON
    if series_name not in existing_data[active_menu]:
        existing_data[active_menu][series_name] = {
            "thumbnail": thumbnail,
            "fanart": fanart,
            "description": description,
            "temporadas": {}
        }
    # Adicionar temporada
    if temporada not in existing_data[active_menu][series_name]["temporadas"]:
        existing_data[active_menu][series_name]["temporadas"][temporada] = []
    # Adicionar episódio na temporada
    if filename not in existing_data[active_menu][series_name]["temporadas"][temporada]:
        existing_data[active_menu][series_name]["temporadas"][temporada].append((filename,gerar_uuid5(url_resolver)))
    # Salvar JSON atualizado
    with codecs.open(filepath, "w", encoding="utf-8") as file:
        json.dump(existing_data, file, indent=4)
    #xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Salvo com sucesso![/B]", icon, 5000)

def watch_later_delete(stream):
    def remove_symbols(title):
        """Remove formatação para criar chave interna limpa"""
        return re.sub(r'\[.*?\]', '', title).strip()
    filepath = os.path.join(watch_later_path, "watch_later.json")
    # Verifica se o arquivo JSON existe
    if not os.path.exists(filepath):
        xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Não há conteúdos salvos![/B]", icon, 5000)
        return
    # Carrega o JSON
    try:
        with codecs.open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
    except Exception as e:
        xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Erro ao carregar[/B]", icon, 5000)
        return
    episode_id = gerar_uuid5(stream) if not stream.startswith('watch_later=') else stream.split('watch_later=')[1]
    data_series = data.get('series', {})
    series_to_remove = []
    for series_name, series_data in list(data_series.items()):  # Evita erro de modificação do dicionário
        seasons = series_data.get('temporadas', {})
        seasons_to_remove = []
        for season_name, episodes in list(seasons.items()):  # Evita erro de modificação do dicionário
            # Localizando o filename do episódio pelo ID antes de remover
            filename = None
            for ep_data in episodes:
                if ep_data[1] == episode_id:
                    filename = ep_data[0]  # Pega o nome do arquivo
                    break
            # Removendo episódio pelo ID
            seasons[season_name] = [ep for ep in episodes if ep[1] != episode_id]
            # Construindo o caminho completo do arquivo
            if filename:
                file_path = os.path.join(watch_later_path, 'watch_later', 'series', remove_symbols(series_name), remove_symbols(season_name), filename)
                # Removendo arquivo físico
                if os.path.exists(file_path):
                    try:
                        os.remove(file_path)
                        xbmcgui.Dialog().notification("[B]Sucesso[/B]", "[B]Arquivo '%s' removido![/B]"%filename, icon, 5000)
                    except Exception as e:
                        xbmcgui.Dialog().notification("[B]Erro[/B]", "Não foi possível remover o arquivo: %s"%filename, icon, 5000)
                        return
                else:
                    xbmcgui.Dialog().notification("[B]Aviso[/B]", "[B]Arquivo '%s' não encontrado![/B]"%filename, icon, 5000)
            # Se a temporada ficou vazia, marcá-la para remoção
            season_path = os.path.join(watch_later_path, 'watch_later', 'series', remove_symbols(series_name), remove_symbols(season_name))
            if not seasons[season_name]:  
                seasons_to_remove.append(season_name)
                # Verificar e remover a pasta da temporada
                if os.path.exists(season_path) and not os.listdir(season_path):
                    try:
                        os.rmdir(season_path)
                    except Exception as e:
                        pass
        # Removendo temporadas vazias fora do loop
        for season_name in seasons_to_remove:
            del seasons[season_name]
        # Se todas as temporadas forem removidas, marcar série para remoção
        if not seasons:
            series_to_remove.append(series_name)
    # Removendo séries vazias e suas pastas físicas
    for series_name in series_to_remove:
        del data_series[series_name]
        # Caminho da pasta da série
        series_path = os.path.join(watch_later_path, 'watch_later', 'series', remove_symbols(series_name))
        if os.path.exists(series_path):
            try:
                if not os.listdir(series_path):  # Verifica se realmente está vazia
                    os.rmdir(series_path)
            except Exception as e:
                pass
    # Salvar JSON atualizado
    with codecs.open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, sort_keys=True)
    xbmc.executebuiltin("Container.Refresh()")
    #xbmcgui.Dialog().notification("[B]Assistir mais tarde[/B]", "[B]Episódio removido![/B]", icon, 5000)

class helpers:
    
    @staticmethod
    def append_headers(headers):
        return '|%s' % '&'.join(['%s=%s' % (key, urllib.quote_plus(headers[key])) for key in headers])
    
    @staticmethod
    def get_packed_data(html):
        import jsunpack
        packed_data = ''
        for match in re.finditer(r'''(eval\s*\(function\(p,a,c,k,e,.*?)</script>''', html, re.DOTALL | re.I):
            r = match.group(1)
            t = re.findall(r'(eval\s*\(function\(p,a,c,k,e,)', r, re.DOTALL | re.IGNORECASE)
            if len(t) == 1:
                if jsunpack.detect(r):
                    packed_data += jsunpack.unpack(r)
            else:
                t = r.split('eval')
                t = ['eval' + x for x in t if x]
                for r in t:
                    if jsunpack.detect(r):
                        packed_data += jsunpack.unpack(r)
        return packed_data
    
    @staticmethod
    def get_hunter_data(html):
        import jsunhunt
        import binascii
        jsunhunt_data = ''
        for match in re.finditer(r'''(eval\s*\(function\(h,u,n,t,e,r.*?)</script>''', html, re.DOTALL | re.I):
            r = match.group(1)
            t = re.findall(r'(eval\s*\(function\(h,u,n,t,e,r)', r, re.DOTALL | re.IGNORECASE)
            if len(t) == 1:
                jsunhunt_data += jsunhunt.unhunt(html)
            else:
                t = r.split('eval')
                t = ['eval' + x for x in t if x]
                for r in t:
                    jsunhunt_data += jsunhunt.unhunt(html)
        if re.findall('\x62\x6c\x61\x7a\x65\x5c\x28\x22\x28\x2e\x2b\x3f\x29\x22\x5c\x29', jsunhunt_data.replace("'",'"'), re.DOTALL|re.I):
            jsunhunt_data = re.findall('\x62\x6c\x61\x7a\x65\x5c\x28\x22\x28\x2e\x2b\x3f\x29\x22\x5c\x29', jsunhunt_data.replace("'",'"'), re.DOTALL|re.I)[0]
            jsunhunt_data = base64.b64decode(jsunhunt_data).decode('utf-8')
            if six.PY3: s = base64._bytes_from_decode_data(jsunhunt_data.replace('%',''))
            if six.PY2: s = jsunhunt_data.replace('%','')
            jsunhunt_data = binascii.unhexlify(s).decode('utf-8').replace('\n','').replace('\r','')
        return jsunhunt_data
    
    @staticmethod
    def get_redirect_url(url, headers={}, form_data=None):
        from six.moves import urllib_parse, urllib_request, urllib_error
        class NoRedirection(urllib_request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                return None
        if form_data:
            if isinstance(form_data, dict):
                form_data = urllib_parse.urlencode(form_data)
            request = urllib_request.Request(url, six.b(form_data), headers=headers)
        else:
            request = urllib_request.Request(url, headers=headers)
        opener = urllib_request.build_opener(NoRedirection())
        try:
            response = opener.open(request, timeout=20)
        except urllib_error.HTTPError as e:
            response = e
        return response.headers.get('location') or url
    
    @staticmethod
    def girc(page_data, url, co=None):
        """
        Code adapted from https://github.com/vb6rocod/utils/
        Copyright (C) 2019 vb6rocod
        and https://github.com/addon-lab/addon-lab_resolver_Project
        Copyright (C) 2021 ADDON-LAB, KAR10S
        """
        from six.moves import urllib_parse, urllib_request, urllib_error
        def b64encode(b):
            return six.ensure_str(base64.b64encode(b if isinstance(b, bytes) else six.b(b)))
        hdrs = {'User-Agent': resolvers.useragent,
                'Referer': url}
        rurl = 'https://www.google.com/recaptcha/api.js'
        aurl = 'https://www.google.com/recaptcha/api2'
        key = re.search(r'(?:src="{0}\?.*?render|data-sitekey)="?([^"]+)'.format(rurl), page_data)
        if key:
            if co is None:
                co = b64encode((url[:-1] + ':443')).replace('=', '')
            key = key.group(1)
            rurl = '{0}?render={1}'.format(rurl, key)
            page_data1 = getMovieData(rurl, replace_headers=hdrs)
            v = re.findall('releases/([^/]+)', page_data1)[0]
            rdata = {'ar': 1,
                     'k': key,
                     'co': co,
                     'hl': 'en',
                     'v': v,
                     'size': 'invisible',
                     'cb': '123456789'}
            page_data2 = getMovieData('{0}/anchor?{1}'.format(aurl, urllib_parse.urlencode(rdata)), replace_headers=hdrs)
            rtoken = re.search('recaptcha-token.+?="([^"]+)', page_data2)
            if rtoken:
                rtoken = rtoken.group(1)
            else:
                return ''
            pdata = {'v': v,
                     'reason': 'q',
                     'k': key,
                     'c': rtoken,
                     'sa': '',
                     'co': co}
            hdrs.update({'Referer': aurl})
            page_data3 = getMovieData('{0}/reload?k={1}'.format(aurl, key), post=pdata, replace_headers=hdrs)
            gtoken = re.search('rresp","([^"]+)', page_data3)
            if gtoken:
                return gtoken.group(1)
        return ''
    
    @staticmethod
    def sort_sources_list(sources):
        if len(sources) > 1:
            try:
                sources.sort(key=lambda x: int(re.sub(r"\D", "", x[0])), reverse=True)
            except:
                try:
                    sources.sort(key=lambda x: re.sub("[^a-zA-Z]", "", x[0].lower()))
                except:
                    pass
        return sources
    
    def tear_decode(data_file, data_seed):
        from ctypes import c_int32 as i32
        import re

        def replacer(match):
            chars = {
                '0': '5',
                '1': '6',
                '2': '7',
                '5': '0',
                '6': '1',
                '7': '2'
            }
            return chars[match.group(0)]

        def str2bytes(a16):
            a21 = []
            for i in a16:
                a21.append(ord(i))
            return a21

        def bytes2str(a10):
            a13 = 0
            a14 = len(a10)
            a15 = ''
            while True:
                if a13 >= a14:
                    break
                a15 += chr(255 & a10[a13])
                a13 += 1
            return a15

        def digest_pad(a36):
            a41 = []
            a39 = 0
            a40 = len(a36)
            a43 = 15 - (a40 % 16)
            a41.append(a43)
            while a39 < a40:
                a41.append(a36[a39])
                a39 += 1
            a45 = a43
            while a45 > 0:
                a41.append(0)
                a45 -= 1
            return a41

        def blocks2bytes(a29):
            a34 = []
            a33 = 0
            a32 = len(a29)
            while a33 < a32:
                a34 += [255 & rshift(i32(a29[a33]).value, 24)]
                a34 += [255 & rshift(i32(a29[a33]).value, 16)]
                a34 += [255 & rshift(i32(a29[a33]).value, 8)]
                a34 += [255 & a29[a33]]
                a33 += 1
            return a34

        def bytes2blocks(a22):
            a27 = []
            a28 = 0
            a26 = 0
            a25 = len(a22)
            while True:
                a27.append(((255 & a22[a26]) << 24) & 0xFFFFFFFF)
                a26 += 1
                if a26 >= a25:
                    break
                a27[a28] |= ((255 & a22[a26]) << 16 & 0xFFFFFFFF)
                a26 += 1
                if a26 >= a25:
                    break
                a27[a28] |= ((255 & a22[a26]) << 8 & 0xFFFFFFFF)
                a26 += 1
                if a26 >= a25:
                    break
                a27[a28] |= (255 & a22[a26])
                a26 += 1
                if a26 >= a25:
                    break
                a28 += 1
            return a27

        def xor_blocks(a76, a77):
            return [a76[0] ^ a77[0], a76[1] ^ a77[1]]

        def unpad(a46):
            a49 = 0
            a52 = []
            a53 = (7 & a46[a49])
            a49 += 1
            a51 = (len(a46) - a53)
            while a49 < a51:
                a52 += [a46[a49]]
                a49 += 1
            return a52

        def rshift(a, b):
            return (a % 0x100000000) >> b

        def tea_code(a79, a80):
            a85 = a79[0]
            a83 = a79[1]
            a87 = 0

            for a86 in range(32):
                a85 += i32((((i32(a83).value << 4) ^ rshift(i32(a83).value, 5)) + a83) ^ (a87 + a80[(a87 & 3)])).value
                a85 = i32(a85 | 0).value
                a87 = i32(a87).value - i32(1640531527).value
                a83 += i32(
                    (((i32(a85).value << 4) ^ rshift(i32(a85).value, 5)) + a85) ^ (a87 + a80[(rshift(a87, 11) & 3)])).value
                a83 = i32(a83 | 0).value
            return [a85, a83]

        def binarydigest(a55):
            a63 = [1633837924, 1650680933, 1667523942, 1684366951]
            a62 = [1633837924, 1650680933]
            a61 = a62
            a66 = [0, 0]
            a68 = [0, 0]
            a59 = bytes2blocks(digest_pad(str2bytes(a55)))
            a65 = 0
            a67 = len(a59)
            while a65 < a67:
                a66[0] = a59[a65]
                a65 += 1
                a66[1] = a59[a65]
                a65 += 1
                a68[0] = a59[a65]
                a65 += 1
                a68[1] = a59[a65]
                a65 += 1
                a62 = tea_code(xor_blocks(a66, a62), a63)
                a61 = tea_code(xor_blocks(a68, a61), a63)
                a64 = a62[0]
                a62[0] = a62[1]
                a62[1] = a61[0]
                a61[0] = a61[1]
                a61[1] = a64

            return [a62[0], a62[1], a61[0], a61[1]]

        def ascii2bytes(a99):
            a2b = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9, 'K': 10,
                   'L': 11, 'M': 12, 'N': 13, 'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18, 'T': 19, 'U': 20,
                   'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25, 'a': 26, 'b': 27, 'c': 28, 'd': 29, 'e': 30,
                   'f': 31, 'g': 32, 'h': 33, 'i': 34, 'j': 35, 'k': 36, 'l': 37, 'm': 38, 'n': 39, 'o': 40,
                   'p': 41, 'q': 42, 'r': 43, 's': 44, 't': 45, 'u': 46, 'v': 47, 'w': 48, 'x': 49, 'y': 50,
                   'z': 51, '0': 52, '1': 53, '2': 54, '3': 55, '4': 56, '5': 57, '6': 58, '7': 59, '8': 60,
                   '9': 61, '-': 62, '_': 63}
            a6 = -1
            a7 = len(a99)
            a9 = 0
            a8 = []

            while True:
                while True:
                    a6 += 1
                    if a6 >= a7:
                        return a8
                    if a99[a6] in a2b.keys():
                        break
                a8.insert(a9, i32(i32(a2b[a99[a6]]).value << 2).value)
                while True:
                    a6 += 1
                    if a6 >= a7:
                        return a8
                    if a99[a6] in a2b.keys():
                        break
                a3 = a2b[a99[a6]]
                a8[a9] |= rshift(i32(a3).value, 4)
                a9 += 1
                a3 = (15 & a3)
                if (a3 == 0) and (a6 == (a7 - 1)):
                    return a8
                a8.insert(a9, i32(a3).value << 4)
                while True:
                    a6 += 1
                    if a6 >= a7:
                        return a8
                    if a99[a6] in a2b.keys():
                        break
                a3 = a2b[a99[a6]]
                a8[a9] |= rshift(i32(a3).value, 2)
                a9 += 1
                a3 = (3 & a3)
                if (a3 == 0) and (a6 == (a7 - 1)):
                    return a8
                a8.insert(a9, i32(a3).value << 6)
                while True:
                    a6 += 1
                    if a6 >= a7:
                        return a8
                    if a99[a6] in a2b.keys():
                        break
                a8[a9] |= a2b[a99[a6]]
                a9 += 1

            return a8

        def ascii2binary(a0):
            return bytes2blocks(ascii2bytes(a0))

        def tea_decode(a90, a91):
            a95 = a90[0]
            a96 = a90[1]
            a97 = i32(-957401312).value
            for a98 in range(32):
                a96 = i32(a96).value - ((((i32(a95).value << 4) ^ rshift(i32(a95).value, 5)) + a95) ^ (
                    a97 + a91[(rshift(i32(a97).value, 11) & 3)]))
                a96 = i32(a96 | 0).value
                a97 = i32(a97).value + 1640531527
                a97 = i32(a97 | 0).value
                a95 = i32(a95).value - i32(
                    (((i32(a96).value << 4) ^ rshift(i32(a96).value, 5)) + a96) ^ (a97 + a91[(a97 & 3)])).value
                a95 = i32(a95 | 0).value
            return [a95, a96]

        if data_seed is None or data_file is None:
            return ''

        data_seed = re.sub('[012567]', replacer, data_seed)
        new_data_seed = binarydigest(data_seed)
        new_data_file = ascii2binary(data_file)
        a69 = 0
        a70 = len(new_data_file)
        a71 = [1633837924, 1650680933]
        a73 = [0, 0]
        a74 = []
        while a69 < a70:
            a73[0] = new_data_file[a69]
            a69 += 1
            a73[1] = new_data_file[a69]
            a69 += 1
            a72 = xor_blocks(a71, tea_decode(a73, new_data_seed))
            a74 += a72
            a71[0] = a73[0]
            a71[1] = a73[1]
        return re.sub('[012567]', replacer, bytes2str(unpad(blocks2bytes(a74))))

    def b64decode(t, binary=False):
        if len(t) % 4 != 0:
            t += '=' * (-len(t) % 4)
        r = base64.b64decode(t)
        return r if binary else six.ensure_str(r)

    def b64encode(b, strip=False):
        r = six.ensure_str(base64.b64encode(b if isinstance(b, bytes) else six.b(b)))
        if strip:
            r = r.rstrip('=')
        return r

    def b64urlencode(b, strip=False):
        r = six.ensure_str(base64.urlsafe_b64encode(b if isinstance(b, bytes) else six.b(b)))
        if strip:
            r = r.rstrip('=')
        return r

    def b64urldecode(t, binary=False):
        if len(t) % 4 != 0:
            t += '=' * (-len(t) % 4)
        r = base64.urlsafe_b64decode(t)
        return r if binary else six.ensure_str(r)


class resolvers:
    useragent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
    OPERA_USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 OPR/123.0.0.0'
    FF_USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0'
    
    @classmethod
    def alibabacdn(self, web_url):
        if not '&mode=api2' in web_url:
            web_url += '&mode=api2'
        html = getMovieData(web_url, custom_useragent=self.FF_USER_AGENT)
        dados = json.loads(html)
        prioridade = ["SD", "LD", "FD"]
        
        stream = None
        for qualidade in prioridade:
            for midia in dados.get("midias", []):
                if midia.get("qualidade") == qualidade:
                    stream = midia.get("url")
                    break
            if stream:
                break
        
        legenda_pt = None
        for legenda in dados.get("legendas", []):
            if legenda.get("label").lower().startswith("português"):
                legenda_pt = legenda.get("url")
                break
        
        if stream:
            return stream, legenda_pt

        return 'not found', ''
    
    @classmethod
    def blogger(self, web_url):
        # 1. GET inicial
        html = getMovieData(web_url, custom_useragent=self.useragent)
        if not html or '<div class="errorMessage">' in html:
            return 'not found'

        # 2. Extrair WIZ_global_data
        match = re.search(r'window\.WIZ_global_data\s*=\s*(\{.*?\});', html, re.DOTALL)
        if not match:
            return None
        try:
            wiz_data = json.loads(match.group(1))
        except Exception:
            return None

        # 3. Obter sid
        sid = wiz_data.get("FdrFJe")
        if not sid:
            return None

        # 4. Obter token da URL
        parsed = urlparse(web_url)
        qs = parse_qs(parsed.query)
        token = qs.get("token", [None])[0]
        if not token:
            return None

        # 5. Montar f.req
        f_req = '[[["WcwnYd","[\\"{}\\",\\"\\",0]","null","generic"]]]'.format(token)

        headers = {
            "User-Agent": self.useragent,
            "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
            "Origin": "https://www.blogger.com",
            "Referer": "https://www.blogger.com/",
            "Accept": "*/*",
        }

        # 6. POST com sid
        post_url = (
            "https://www.blogger.com/_/BloggerVideoPlayerUi/data/batchexecute"
            "?rpcids=WcwnYd&source-path=%2Fvideo.g&f.sid={}".format(sid)
        )

        try:
            data = getMovieData(post_url, replace_headers=headers, post={"f.req": f_req})
            if not data:
                return 'not found'

            if data.startswith(")]}'"):
                data = data[4:]

            # 7. Parsing do batchexecute
            try:
                outer = json.loads(data)
            except Exception:
                return None

            for item in outer:
                if len(item) > 2 and item[1] == "WcwnYd":
                    inner_str = item[2]
                    try:
                        inner = json.loads(inner_str)
                        streams = inner[2]

                        # Ordenar streams pelo itag (maior primeiro)
                        streams_sorted = sorted(
                            streams,
                            key=lambda s: max(s[1]) if s[1] else 0,
                            reverse=True,
                        )

                        for s in streams_sorted:
                            url = s[0]
                            itags = s[1]
                            if any(str(itag) in ["18", "22"] for itag in itags):
                                return "{}|User-Agent={}&Referer={}".format(url, self.useragent, web_url)
                    except Exception:
                        continue
        except Exception:
            pass

        return 'not found'
    
    @classmethod
    def bunnycdn(self, web_url):
        from six.moves import urllib_parse
        ref = urllib_parse.urljoin(web_url, '/')
        headers = {
            'User-Agent': self.FF_USER_AGENT,
            'Referer': ref,
            'Origin': ref[:-1]
        }
        html = getMovieData(web_url, replace_headers=headers)
        r = re.search(r'<a\s*href="([^"]+)"\s*class="btn">', html)
        if r:
            url = r.group(1)
            if not url.startswith('http'):
                url = urllib_parse.urljoin(web_url, url)
            html = getMovieData(url, replace_headers=headers)
            s = re.search(r'<source.+?src="([^"]+)', html)
            if s:
                src = s.group(1)
                if not src.startswith('http'):
                    src = urllib_parse.urljoin(web_url, src)
                return src + helpers.append_headers(headers)
        return 'not found'
    
    @classmethod
    def vinovo(self, host, media_id, subs=False):
        from six.moves import urllib_parse, urllib_request, urllib_error
        web_url = self.get_url(host, media_id)
        headers = {'User-Agent': self.useragent, 'Referer': web_url}
        html = getMovieData(web_url, replace_headers=headers)
        t = re.search(r'name="token"\s*content="([^"]+)', html)
        s = re.search(r'<video.+?data-base="([^"]+)', html)
        if subs:
            subtitles = {}
            su = re.search(r'<track.+?src="([^"]+)"\s*srclang="([^"]+)', html)
            if su:
                subtitles.update({su.group(2): su.group(1)})
        if t and s:
            rurl = urllib_parse.urljoin(web_url, '/')
            recaptcha = helpers.girc(html, rurl)
            headers.update({
                'Origin': rurl[:-1],
                'Referer': rurl,
                'X-Requested-With': 'XMLHttpRequest'
            })
            payload = {
                'token': t.group(1),
                'recaptcha': recaptcha
            }
            api_url = 'https://vinovo.to/api/file/url/{0}'.format(media_id)
            resp = getMovieData(api_url, post=payload, replace_headers=headers)
            resp = json.loads(resp)
            if resp.get('status') == 'ok':
                headers.pop('X-Requested-With')
                vid_src = '{0}/stream/{1}'.format(s.group(1), resp.get('token')) + helpers.append_headers(headers)
                if subs:
                    return vid_src#, subtitles
                return vid_src
        return 'not found'
    
    @classmethod
    def doodstream(self, host, media_id, subs=False):
        import string
        from six.moves import urllib_parse
        
        def dood_decode(data):
            t = string.ascii_letters + string.digits
            return data + ''.join([random.choice(t) for _ in range(10)])
        
        if host not in ['doodstream.com', 'myvidplay.com', 'playmogo.com']:
            host = 'playmogo.com'
        web_url = self.get_url(host, media_id)
        headers = {'User-Agent': self.FF_USER_AGENT,
                   'Referer': 'https://{0}/'.format(host)}
        
        html = getMovieData(web_url, replace_headers=headers, use_cloudrequest=True)
        headers.update({'Referer': web_url})
        
        match = re.search(r'<iframe\s*src="([^"]+)', html)
        if match:
            url = urllib_parse.urljoin(web_url, match.group(1))
            html = getMovieData(url, replace_headers=headers)
        else:
            url = web_url.replace('/d/', '/e/')
            html = getMovieData(url, replace_headers=headers, use_cloudrequest=True)
        
        if subs:
            subtitles = {}
            matches = re.findall(r"""dsplayer\.addRemoteTextTrack\({src:'([^']+)',\s*label:'([^']*)',kind:'captions'""", html)
            if matches:
                matches = [(src, label) for src, label in matches if len(label) > 1]
                for src, label in matches:
                    subtitles[label] = 'https:' + src if src.startswith('//') else src
        
        match = re.search(r'''dsplayer\.hotkeys[^']+'([^']+).+?function\s*makePlay.+?return[^?]+([^"]+)''', html, re.DOTALL)
        if match:
            token = match.group(2)
            url = urllib_parse.urljoin(web_url, match.group(1))
            html = getMovieData(url, replace_headers=headers, use_cloudrequest=True)
            if 'cloudflarestorage.' in html:
                vid_src = html.strip() + helpers.append_headers(headers)
            else:
                vid_src = dood_decode(html) + token + str(int(time.time() * 1000)) + helpers.append_headers(headers)
            if subs:
                return vid_src, subtitles
            return vid_src
        
        return 'not found'
    
    @classmethod
    def byse(self, host, media_id):
        from six.moves import urllib_parse
        from Cryptodome.Cipher import AES
        def ft(e):
            t = e.replace('-', '+').replace('_', '/')
            return helpers.b64decode(t, binary=True)
        def xn(e):
            t = list(map(ft, e))
            return b''.join(t)
        def fp(x, y, z):
            from binascii import hexlify
            from hashlib import sha256
            from os import urandom
            from time import time
            from random import uniform
            v_id = hexlify(urandom(x)).decode()
            d_id = hexlify(urandom(x)).decode()
            ctime = int(time())
            t_data = {
                'viewer_id': v_id,
                'device_id': d_id,
                'confidence': round(uniform(y, z), 2),
                'iat': ctime,
                'exp': ctime + 600
            }
            t_bdata = helpers.b64urlencode(json.dumps(t_data), strip=True)
            t_sig = helpers.b64urlencode(sha256(t_bdata.encode()).digest(), strip=True)
            token = '{0}.{1}'.format(t_bdata, t_sig)
            t_data.update({'token': token})
            t_data.pop('iat')
            t_data.pop('exp')
            return {"fingerprint": t_data}
        redirect_domains = ['boosteradx.online', 'byse.sx']
        if host in redirect_domains:
            host = 'streamlyplayer.online'
        web_url = 'https://{}/api/videos/{}/embed/playback'.format(host, media_id)
        ref = urllib_parse.urljoin(web_url, '/')
        headers = {
            'X-Embed-Parent': 'https://{}/e/{}'.format(host, media_id),
            'User-Agent': self.FF_USER_AGENT,
            'Origin': ref,
            'Referer': ref[:-1]
        }
        html = getMovieData(web_url, post=fp(16, 0.6, 0.9), form_data=False, replace_headers=headers)
        html = json.loads(html)
        sources = html.get('sources')
        if sources:
            sources = [(x.get('label'), x.get('url')) for x in sources]
            uri = helpers.sort_sources_list(sources)[0][1]
            if uri.startswith('/'):
                uri = urllib_parse.urljoin(web_url, uri)
            url = helpers.get_redirect_url(uri, headers=headers)
            return url + helpers.append_headers(headers)
        pd = html.get('playback')
        if pd:
            iv = ft(pd.get('iv'))
            key = xn(pd.get('key_parts'))
            pl = ft(pd.get('payload'))
            ciphertext, tag = pl[:-16], pl[-16:]
            cipher = AES.new(key, AES.MODE_GCM, nonce=iv)
            ct = cipher.decrypt_and_verify(ciphertext, tag)
            ct = json.loads(ct.decode('latin-1'))
            sources = ct.get('sources')
            if sources:
                sources = [(x.get('label'), x.get('url')) for x in sources]
                uri = helpers.sort_sources_list(sources)[0][1]
                return uri + helpers.append_headers(headers)
        return 'not found'
    
    @classmethod
    def mixdrop(self, host, media_id):
        if host.endswith('.club'):
            host = host.replace('.club', '.nu')
        web_url = self.get_url(host, media_id)
        rurl = 'https://{}/'.format(host)
        headers = {'Origin': rurl[:-1],'Referer': rurl,'User-Agent': self.useragent}
        html = getMovieData(web_url, replace_headers=headers)
        if "We can't find the video you are looking for." in html:
            return 'not found'
        r = re.search(r'location\s*=\s*"([^"]+)', html)
        try:
            if r and not re.findall('\+\w\+',r.group(1)):
                web_url = 'https://{0}{1}'.format(host, r.group(1))
                html = getMovieData(web_url, replace_headers=headers)
        except:
            pass
        if '(p,a,c,k,e,d)' in html:
            html = helpers.get_packed_data(html)
        r = re.search(r'(?:vsr|wurl|surl)[^=]*=\s*"([^"]+)', html)
        if r:
            surl = r.group(1)
            if surl.startswith('//'):
                surl = 'https:' + surl
            headers.pop('Origin')
            headers.update({'Referer': web_url})
            return surl + helpers.append_headers(headers)
        return ''
    
    @classmethod
    def streamtape(self, host, media_id):
        web_url = self.get_url(host, media_id)
        headers = {'User-Agent': self.useragent,'Referer': 'https://{0}/'.format(host)}
        r = getMovieData(web_url, replace_headers=headers)
        if 'Video not found!' in r:
            return 'not found'
        src = re.findall(r'''ById\('.+?=\s*(["']//[^;<]+)''', r)
        if src:
            src_url = ''
            parts = src[-1].replace("'", '"').split('+')
            for part in parts:
                p1 = re.findall(r'"([^"]*)', part)[0]
                p2 = 0
                if 'substring' in part:
                    subs = re.findall(r'substring\((\d+)', part)
                    for sub in subs:
                        p2 += int(sub)
                src_url += p1[p2:]
            src_url += '&stream=1'
            src_url = 'https:' + src_url if src_url.startswith('//') else src_url
            return helpers.get_redirect_url(src_url, headers) + helpers.append_headers(headers)
        return 'not found'
    
    @classmethod
    def ok_ru(self, host, media_id, subs=False):
        from six.moves import urllib_parse
        header = {'User-Agent': self.OPERA_USER_AGENT}
        qual_map = {'ultra': '2160', 'quad': '1440', 'full': '1080', 'hd': '720', 'sd': '480', 'low': '360', 'lowest': '240', 'mobile': '144'}
        # Funções
        def __replaceQuality(qual):
            return qual_map.get(qual.lower(), '000')

        def __get_Embed(media_id):
            url = "https://ok.ru/videoembed/{0}".format(media_id)
            html = getMovieData(url, replace_headers=header)
            if "notFound" not in html:
                match = re.search(r'<div\s*data-module="OKVideo"\s.*data-movie-id="[^"]+"\s.*data-options="({[^"]+)"', html)
                if match:
                    json_data = json.loads(match.group(1).replace('&quot;', '"').replace('&amp;', '&'))
                    metadata = json_data.get("flashvars", {}).get("metadata")
                    if metadata:
                        json_data = json.loads(metadata)
                        return json_data
            return {}

        def __get_Metadata(media_id, subs):
            url = "https://ok.ru/dk?cmd=videoPlayerMetadata"
            data = {'mid': media_id}
            data = urllib_parse.urlencode(data)
            html = getMovieData(url, post=data, replace_headers=header)
            json_data = json.loads(html) if html else {"error": "notFound"}

            if 'error' in json_data:
                if "notFound" in json_data['error']:
                    # special case when only the embed is available
                    json_data = __get_Embed(media_id)
                    if not json_data:
                        return 'not found', ''
                else:
                    return 'not found', ''

            subtitles = {}
            if subs and 'movie' in json_data and 'subtitleTracks' in json_data['movie']:
                for sub in json_data['movie']['subtitleTracks']:
                    if 'url' in sub and 'language' in sub:
                        suburl = 'https:' + sub['url'] if sub['url'].startswith('//') else sub['url']
                        subtitles[sub['language']] = suburl + helpers.append_headers(header)

            if len(json_data['videos']) > 0:
                info = dict()
                info['urls'] = []
                for entry in json_data['videos']:
                    info['urls'].append(entry)
            else:  # Live Stream
                headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64; Trident/7.0; rv:11.0) like Gecko"}
                html = getMovieData(url, post=data, replace_headers=headers)
                json_data = json.loads(html)
                info = json_data['hlsMasterPlaylistUrl'] + helpers.append_headers(headers)
            return info, subtitles
        
        # Obter stream
        vids, subtitles = __get_Metadata(media_id, subs)
        if isinstance(vids, dict):
            sources = []
            for entry in vids['urls']:
                quality = __replaceQuality(entry['name'])
                sources.append((quality, entry['url']))
            try:
                sources.sort(key=lambda x: int(x[0]), reverse=True)
            except:
                pass
            source = sources[0][1]
            source = source.encode('utf-8') if six.PY2 else source
            source = source + helpers.append_headers(header)
        else:
            source = vids
        if subs:
            return source, subtitles
        return source, ''
    
    @classmethod
    def dailymotion(self, host, media_id):
        web_url = 'https://www.dailymotion.com/player/metadata/video/{}'.format(media_id)
        headers = {'User-Agent': self.useragent,'Origin': 'https://www.dailymotion.com','Referer': 'https://www.dailymotion.com/'}
        js_result = json.loads(getMovieData(web_url, replace_headers=headers))
        if js_result.get('error'):
            return 'not found'
        quals = js_result.get('qualities')
        if quals:
            mbtext = getMovieData(quals.get('auto')[0].get('url'), replace_headers=headers)
            sources = re.findall('NAME="(?P<label>[^"]+)"(?:,PROGRESSIVE-URI="|\n)?(?P<url>[^#]+)', mbtext)
            return helpers.sort_sources_list(sources)[0][1] + helpers.append_headers(headers)
        return 'not found'
    
    @classmethod
    def vimeo(self, host, media_id):
        headers = {'User-Agent': 'pyvimeo 1.2.0; (http://developer.vimeo.com/api/docs)', 'Accept-Encoding': 'gzip, deflate', 'Accept': 'application/vnd.vimeo.*;version=3.4', 'Connection': 'keep-alive', 'Authorization': 'Bearer f8f5116eb6f4677367edfb8592d1805e'}
        if '$$' in media_id:
            media_id, referer = media_id.split('$$')
            referer = urllib_parse.urljoin(referer, '/')
            headers.update({'Referer': referer})
        else:
            media_id = media_id.split('/')[0]
            media_id = media_id.split('?')[0]
            referer = False
        params = {'per_page': 15, 'total': 15, 'fields': 'uri,resource_key,name,description,type,duration,created_time,location,bio,short_bio,stats,user,account,release_time,pictures,metadata,play,live.status,websites', 'password': None}
        params = '&'.join('%s=%s'%(x,y) for x,y in params.items())
        web_url = 'https://api.vimeo.com/videos/{}?{}'.format(media_id,params)
        html = getMovieData(web_url, replace_headers=headers)
        data = json.loads(html)
        sources = [(vid['height'], vid['link']) for vid in data.get('play', {}).get('progressive', {})]
        headers = {'User-Agent': self.useragent,'Origin': 'https://player.vimeo.com','Referer': 'https://player.vimeo.com/'}
        if sources:
            sources.sort(key=lambda x: x[0], reverse=True)
            return sources[0][1] + helpers.append_headers(headers)
        else:
            hls = data.get('play', {}).get('hls')
            if hls:
                src = hls.get('link', {})
                if src:
                    return src + helpers.append_headers(headers)
        return 'not found'
    
    @classmethod
    def brplayer(self, host, media_id):
        if 'watch.brplayer' in host:
            host = 'watch.brstream.cc'
        web_url = 'https://{}/watch?v={}'.format(host,media_id)
        headers = {'User-Agent': self.useragent}
        html = getMovieData(web_url, replace_headers=headers)
        r = re.search(r'sniff\("[^"]+","([^"]+)","([^"]+)".+?],([^,]+)', html)
        if r:
            source = "https://{0}/m3u8/{1}/{2}/master.txt?s=1&cache={3}".format(
                host, r.group(1), r.group(2), r.group(3)
            )
            headers.update({'Referer': web_url})
            return source + helpers.append_headers(headers)
        r = re.search(r'var\s+video\s*=\s*(\{.*?\});', html)
        if r:
            json_str = r.group(1)
            video = json.loads(json_str)
            source = "https://{0}/m3u8/{1}/{2}/master.txt?s=1&cache={3}".format(
                host, video.get('uid'), video.get('md5'), video.get('status')
            )
            headers.update({'Referer': web_url})
            return source + helpers.append_headers(headers)
        return 'not found'
    
    @staticmethod
    def get_url(host, media_id):
        return 'https://{}/e/{}'.format(host,media_id)
    
    @classmethod
    def detect(self, media):
        host,media_id = re.findall(r'(?:\/\/|\.)((?:.+)\.(?:.+))\/(?:e|d|download|videoembed|player|video)\/([0-9a-zA-Z$:\/.]+)',media)[0]
        if any(x in host for x in ['byse', 'filemoon']):
            return self.byse(host,media_id)
        elif 'mixdrop' in host:
            return self.mixdrop(host,media_id)
        elif 'streamtape' in host:
            return self.streamtape(host,media_id)
        elif any(domain in host for domain in ['doodstream.com', 'myvidplay.com']):
            return self.doodstream(host,media_id)
        elif 'vinovo' in host:
            return self.vinovo(host,media_id)
        elif 'ok.ru' in host:
            return self.ok_ru(host,media_id,True)
        elif 'dailymotion' in host:
            pattern = r'(?://|\.)(dailymotion\.com|dai\.ly)(?:/(?:video|embed|sequence|swf|player)' \
                      r'(?:/video|/full)?)?/(?:[a-z0-9]+\.html\?video=)?([0-9a-zA-Z]+)'
            host,media_id = re.findall(pattern,media)[0]
            return self.dailymotion(host,media_id)
        elif 'vimeo' in host:
            return self.vimeo(host,media_id)
        return ''


epg_url = base64.b64decode('aHR0cHM6Ly9za3lyaXNrLmdpdGh1Yi5pby9icmF6dWNhcGxheS9sb2dvcy9lcGcvZXBnYnIuZGI=').decode('utf-8')
epgEnabled = xbmcaddon.Addon().getSetting("epg")
epgLast = xbmcaddon.Addon().getSetting("epg_last")


def xml_to_json(xml_str):
    def limpar(s):
        return (s or "").strip()
    root = ET.fromstring(xml_str.replace("&amp;", "&").replace("&", "&amp;"))
    itens = []
    for item in root.findall("channel"):
        name = item.findtext("name", "")
        link = limpar(item.findtext("externallink", ""))
        thumb = limpar(item.findtext("thumbnail", ""))
        fanart = limpar(item.findtext("fanart", ""))
        info = limpar(item.findtext("info", ""))
        genre = limpar(item.findtext("genre", ""))
        date = limpar(item.findtext("date", ""))

        itens.append({
            "name": name,
            "externallink": link,
            "thumbnail": thumb,
            "fanart": fanart,
            "info": info,
            "genre": genre,
            "date": date,
        })
    return itens


def getData(url,fanart,chlist=False):
    data = url
    
    if not chlist:
        data = getMovieData(url)
        data = data.encode('utf8') if six.PY2 else data
    
    if not isinstance(data, (int, str, list)):
        notify('[COLOR red]Erro ao Carregar os dados![/COLOR]')
        return
    
    channels = '<channels>' in data and '</channels>' in data
    channel_items = data
    
    if not isinstance(data, list):
        channel_items = re.compile('<channel>(.*?)</channel>',re.MULTILINE|re.DOTALL).findall(data)
    
    if isinstance(data, list):
        channels = True
    
    if not channels:
        item = re.compile('<item>(.*?)</item>',re.MULTILINE|re.DOTALL).findall(data)
        getItems(item,fanart)
        return
    
    hashed_pw_verify = False
    
    if features_enable == 'true' and not features_pass == '':
        hashed_pw_verify = features_checker()
    
    for channel in channel_items:
        linkedUrl = re.compile('<externallink>(.*?)</externallink>').findall(channel)
        linkedUrl = linkedUrl[0] if linkedUrl else ''
        
        if not linkedUrl:
            continue
        
        name = re.compile('<name>(.*?)</name>',re.MULTILINE|re.DOTALL).findall(channel)
        name = name[0] if name else ''
        
        if (canais_adultos == 'false') and ('CANAIS' in name and '+18' in name):
            continue
        
        if hashed_pw_verify:
            if '\x67\x69\x73\x74' in linkedUrl and '\x72\x61\x77\x2f\x6e\x6f\x76\x65\x6c\x61\x73\x2e\x78\x6d\x6c' in linkedUrl:
                name = name.replace('[COLOR lime]','[COLOR gold]')
                linkedUrl = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass
            if linkedUrl.startswith('#novelas_menu'):
                name = name.replace('[COLOR lime]','[COLOR gold]')
            if '\x62\x72\x61\x7a\x75\x63\x61\x70\x6c\x61\x79' in linkedUrl and '\x2f\x68\x36\x2d\x73\x65\x72\x69\x65\x73\x2d\x62\x61\x73\x65\x2e\x78\x6d\x6c' in linkedUrl:
                name = name.replace('[COLOR lime]','[COLOR gold]')
            if (not linkedUrl.startswith('#series_pages=')) and '\x67\x69\x73\x74' in linkedUrl and '\x72\x61\x77\x2f\x53\x65\x72\x69\x65\x73\x42\x61\x73\x65' in linkedUrl:
                name = '[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]TODAS SÉRIES[/COLOR][/B]'
                linkedUrl = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'srs'
            if '\x67\x69\x73\x74' in linkedUrl and '\x72\x61\x77\x2f\x44\x65\x73\x65\x6e\x68\x6f\x73\x42\x61\x73\x65' in linkedUrl:
                name = name.replace('[COLOR lime]','[COLOR gold]')
                linkedUrl = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'des'
            if '\x67\x69\x74' in linkedUrl and '\x4d\x65\x6e\x75\x25\x32\x30\x2d\x25\x32\x30\x43\x61\x74\x65\x67\x6f\x72\x69\x61\x2e\x78\x6d\x6c' in linkedUrl and not features_pass + 'mvmenunew' in url:
                name = name.replace('[COLOR lime]','[COLOR gold]')
                linkedUrl = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'mvmenunew'
            if '#menu_canais' in linkedUrl:
                name = name.replace('[COLOR lime]','[COLOR gold]')
        
        thumbnail = re.compile('<thumbnail>(.*?)</thumbnail>',re.MULTILINE|re.DOTALL).findall(channel)
        thumbnail = thumbnail[0] if thumbnail else ''
        
        fanArt = re.compile('<fanart>(.*?)</fanart>',re.MULTILINE|re.DOTALL).findall(channel)
        fanArt = fanArt[0] if fanArt else ''
        
        if fanart and not fanArt:
            fanArt = fanart
        
        desc = re.compile('<info>(.*?)</info>',re.MULTILINE|re.DOTALL).findall(channel)
        desc = desc[0] if desc else ''
        
        genre = re.compile('<genre>(.*?)</genre>',re.MULTILINE|re.DOTALL).findall(channel)
        genre = genre[0] if genre else ''
        
        date = re.compile('<date>(.*?)</date>',re.MULTILINE|re.DOTALL).findall(channel)
        date = date[0] if date else ''
        
        menu_items = [
            ('#menu_canais_adults', 21),
            ('#menu_canais', 21),
            ('#novelas_menu', 25),
            ('#desenhos_menu', 28),
            ('#doramas_menu', 31),
            ('#doramas_list=', 6),
            ('#animes_menu', 22),
            ('#series_list=', 6),
            ('#animes_list=', 6),
            ('#novelas_list=', 6),
            ('#movies_pages=', 27),
            ('#series_pages=', 27),
            ('#trilogias_list', 3),
            ('#hub_categorias', 2),
            ('#search_hub', 2),
            ('#hub_menu', 2),
            ('serie3=', 26),
            ('bunnycdn_tvshows=', 31),
            ('resolver1_tvshows=', 31),
            ('resolver2_tvshows=', 31),
            ('resolver3_tvshows=', 31),
            ('resolver4_tvshows=', 31),
            ('resolver5_tvshows=', 31),
            ('doramas_resolver1=', 31),
            ('onedrive=', 31),
            ('novelas=', 25),
            ('novelas2=', 25),
            ('wvmob=', 30),
            ('animes4=', 31),
            ('pornhub=', 2),
        ]
        
        menu_found = False
        for item in menu_items:
            if linkedUrl.startswith(item[0]):
                
                menu_found = True
                
                if linkedUrl.startswith('wvmob='):
                    try:
                        linkedUrl = base64.b64decode(linkedUrl.split('wvmob=')[1]).decode('utf-8')
                        linkedUrl = 'wvmob=' + linkedUrl
                    except:
                        pass
                
                elif linkedUrl.startswith('animes4='):
                    linkedUrl = 'resolver1_tvshows=%s'%linkedUrl.split('animes4=')[1]
                
                elif linkedUrl.startswith('pornhub='):
                    linkedUrl = linkedUrl.replace('pornhub=','')
                
                addDir(name.encode('utf-8', 'ignore'),linkedUrl,item[1],thumbnail,fanArt,desc,genre,date)
        
        if menu_found:
            continue
        
        if linkedUrl.startswith('animes') and '=' in linkedUrl:
            addDir(name.encode('utf-8', 'ignore'),linkedUrl,22,thumbnail,fanArt,desc,genre,date)
        else:
            addDir(name.encode('utf-8', 'ignore'),linkedUrl,1,thumbnail,fanArt,desc,genre,date)


def getItems(items, fanart):
    if epgEnabled == "true":
        epg_search = items
        try:
            for item in epg_search:
                if 'epg_active' in item:
                    epg_search = 'true'
                    break
                else:
                    break
        except:
            epg_search = 'false'
        if epg_search == 'true':
            epg_db_path = os.path.join(addon_data_path, 'epg.db')
            epg_manager = EPGManager(epg_db_path)
            epginfo = epg_manager.listar_programacao(12)
    
    for item in items:
        # Name
        name = re.compile('<title>(.*?)</title>',re.MULTILINE|re.DOTALL).findall(item)
        name = name[0].replace(';','') if name else ''
        
        # Links
        externallink = re.compile('<externallink>(.*?)</externallink>',re.MULTILINE|re.DOTALL).findall(item)
        link = re.compile('<link>(.*?)</link>',re.MULTILINE|re.DOTALL).findall(item)
        
        if not link and not externallink:
            continue
        
        if externallink:
            url = externallink[0]
        elif len(link) > 1:
            url = link
        else:
            url = link[0]
        
        if not url:
            continue
        
        # Thumb
        thumbnail = re.compile('<thumbnail>(.*?)</thumbnail>',re.MULTILINE|re.DOTALL).findall(item)
        thumbnail = thumbnail[0] if thumbnail else iconimage
        
        # Fanart
        fanArt = re.compile('<fanart>(.*?)</fanart>',re.MULTILINE|re.DOTALL).findall(item)
        fanArt = fanArt[0] if fanArt else fanart
        
        # Description
        desc = re.compile('<info>(.*?)</info>',re.MULTILINE|re.DOTALL).findall(item)
        desc = desc[0] if desc else ''
        
        # Genre
        genre = re.compile('<genre>(.*?)</genre>',re.MULTILINE|re.DOTALL).findall(item)
        genre = genre[0] if genre else ''
        
        # Date
        date = re.compile('<date>(.*?)</date>',re.MULTILINE|re.DOTALL).findall(item)
        date = date[0] if date else ''
        
        # EPG
        if epgEnabled == "true":
            if url == 'here' and 'CANAIS ABERTOS' in name or 'CANAIS ABERTOS' in name or 'DOCUMENTÁRIOS' in name or 'ESPORTES' in name or 'FILMES & SÉRIES' in name or 'INFATIL' in name or 'MÚSICAS & VARIEDADES' in name or 'NOTÍCIAS' in name:
                name = name + ' [COLOR blue]●[/COLOR] [B]ATUALIZAR EPG[/B]'
        
        try:
            if (epgEnabled == "true" and 'epgid' in item) and (not '.mp4' in url):
                EPG_Get = getID_EPG(name)
                if EPG_Get:
                    epg, desc_epg = epg_manager.get_epg(epginfo, EPG_Get)
                    name = name + epg
                    desc = desc_epg
        except:
            pass
        
        try:
            if thumbnail.startswith('movie=') and '.mp4' in thumbnail:
                mvid = thumbnail.split('movie=')[1].replace('.mp4','')
                thumbnail = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x66\x69\x6c\x6d\x65\x73\x6f\x6e\x6c\x69\x6e\x65\x76\x69\x7a\x65\x72\x2e\x63\x6f\x6d\x2f\x63\x6f\x6e\x74\x65\x6e\x74\x2f\x6d\x6f\x76\x69\x65\x73\x2f\x70\x6f\x73\x74\x65\x72\x50\x74\x2f\x33\x34\x32\x2f\x25\x73\x2e\x77\x65\x62\x70'%mvid
                fanArt = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x66\x69\x6c\x6d\x65\x73\x6f\x6e\x6c\x69\x6e\x65\x76\x69\x7a\x65\x72\x2e\x63\x6f\x6d\x2f\x63\x6f\x6e\x74\x65\x6e\x74\x2f\x6d\x6f\x76\x69\x65\x73\x2f\x62\x61\x63\x6b\x67\x72\x6f\x75\x6e\x64\x2f\x31\x32\x38\x30\x2f\x25\x73\x2e\x77\x65\x62\x70'%mvid
        except:
            pass
        
        try:
            if externallink:
                if url.startswith('#movies_pages='):
                    addDir(name.encode('utf-8', 'ignore'),url,27,thumbnail,fanArt,desc,genre,date)
                else:
                    addDir(name.encode('utf-8', 'ignore'),url,1,thumbnail,fanArt,desc,genre,date)
            elif isinstance(url, list) and len(url) > 1:
                name_resolve = name + '[B][COLOR gold][B] (' + str(len(url)) + ' OPÇÕES )[/COLOR][/B]'
                addLink(name_resolve.encode('utf-8', 'ignore'),'|'.join(url).replace(',','||').replace('$$'+playlist_command+'','#'+playlist_command+''),11,thumbnail,fanArt,desc,genre,date)
            else:
                addLink(name.encode('utf-8', 'ignore'),url,16,thumbnail,fanArt,desc,genre,date)
        except:
            notify('[COLOR red]Ocorreu um problema ao carregar os items![/COLOR]')


def adult_password_checker():
    arquivo = os.path.join(profile, "pass.txt")
    exists = os.path.isfile(arquivo)
    keyboard = xbmcaddon.Addon().getSetting("keyboard")
    if exists == False:
        parental_password()
        xbmc.sleep(10)
        p_file = open(arquivo,'r+', encoding='utf-8')
        p_file_read = p_file.read()
        p_file_b64_decode = base64.b64decode(p_file_read).decode('utf-8')
        dialog = xbmcgui.Dialog()
        ps = dialog.numeric(0, 'Insira a senha atual:')
        if not ps == p_file_b64_decode:
            notify('[B]Senha invalida![/B]')
            return False
    else:
        p_file = open(arquivo,'r+', encoding='utf-8')
        p_file_read = p_file.read()
        p_file_b64_decode = base64.b64decode(p_file_read).decode('utf-8')
        dialog = xbmcgui.Dialog()
        ps = dialog.numeric(0, 'Insira a senha atual:')
        if not ps == p_file_b64_decode:
            notify('[B]Senha invalida![/B]')
            return False
    return True


def playlist(name, url, iconimage, description):
    CheckUpdate()
    check_player()
    channel_mode, channel_proxy = False, ''
    links = url.split('|')
    links_names = ['%s - OPÇÃO %s'%(link.split('lsname=')[1], idx) for idx,link in enumerate(links, 1)]
    
    if not links !=[] and not links_names !=[]:
        return
    
    dialog = xbmcgui.Dialog()
    index = dialog.select('ESCOLHA UMA OPÇÃO', links_names)
    
    if not index >= 0:
        return
    
    playname = links_names[index] or ''
    playlink = links[index] or ''
    
    if '#lsname=' in playlink:
        playlink = playlink.split("#lsname=")[0]
    
    if not playlink:
        return
    
    if 'ffmpeg_off' in playlink:
        ffmpeg_input = 'true'
        playlink = playlink.replace('?ffmpeg_off','')
    else:
        ffmpeg_input = 'false'
    
    if playlink.startswith('plus_channel='):
        url = plus_channels(playlink)
        url = url.replace(';','')
        channel_mode = True
    elif playlink.startswith('chresolver1='):
        if '#' in playlink:
            link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x63\x68\x61\x6e\x6e\x65\x6c\x73\x2e\x78\x6d\x6c'
            html = getMovieData(link)
            find_id = playlink.split('#')[1]
            find_hostname = re.findall('\x3c\x68\x6f\x73\x74\x6e\x61\x6d\x65\x5f\x25\x73\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x68\x6f\x73\x74\x6e\x61\x6d\x65\x5f\x25\x73\x3e'%(find_id,find_id), html)
            find_users = re.findall('\x3c\x75\x73\x65\x72\x73\x5f\x25\x73\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x75\x73\x65\x72\x73\x5f\x25\x73\x3e'%(find_id,find_id), html)
            host,accounts='',[]
            if find_hostname and find_users:
                host = base64.b64decode(find_hostname[0]).decode('utf-8')
                accounts = base64.b64decode(find_users[0]).decode('utf-8').split('|')
            dialog = xbmcgui.Dialog()
            channel_proxy = False
            accounts = M3U8_Verify(host,channel_proxy,accounts)
            if accounts:
                channel = playlink.split('chresolver1=')[1].split('#')[0]
                url = host%(accounts,channel)
                channel_mode = True
                if url and not '|' in url:
                    url = '\x25\x73\x7c\x55\x73\x65\x72\x2d\x41\x67\x65\x6e\x74\x3d\x58\x43\x2d\x49\x50\x54\x56'%url
            else:
                xbmcplugin.endOfDirectory(int(sys.argv[1]), succeeded=False, updateListing=False, cacheToDisc=False)
        else:
            url = '\x68\x74\x74\x70\x3a\x2f\x2f\x73\x2e\x61\x70\x6b\x77\x75\x76\x2e\x78\x79\x7a\x2f\x6c\x69\x76\x65\x2f\x64\x65\x6d\x6f\x70\x61\x64\x65\x78\x63\x68\x61\x6e\x67\x65\x2f\x64\x65\x6d\x6f\x70\x61\x64\x2f\x25\x73\x2e\x6d\x33\x75\x38\x7c\x55\x73\x65\x72\x2d\x41\x67\x65\x6e\x74\x3d\x44\x61\x6c\x76\x69\x6b\x2f\x32\x2e\x31\x2e\x30\x20\x28\x4c\x69\x6e\x75\x78\x3b\x20\x55\x3b\x20\x41\x6e\x64\x72\x6f\x69\x64\x20\x39\x3b\x20\x53\x4d\x2d\x53\x39\x30\x38\x45\x20\x42\x75\x69\x6c\x64\x2f\x54\x50\x31\x41\x2e\x32\x32\x30\x36\x32\x34\x2e\x30\x31\x34\x29'%playlink.split('chresolver1=')[1]
            channel_mode = True
        url = url.replace(';','')
    else:
        url = playlink
    
    if not url == '' or not url == None:
        li = xbmcgui.ListItem(playname, path=url)
        li.setArt({'fanart': fanart, 'thumb': iconimage, 'icon': "DefaultFolder.png"})
        li.setProperty('http-reconnect','true')
        li.setProperty('ForceResolvePlugin', 'true')
        if int(xbmc.getInfoLabel('System.BuildVersion').split(".")[0]) > 19:
            info = li.getVideoInfoTag()
            info.setTitle(playname)
            info.setMediaType('video')
            info.setPlot(description)
        else:
            li.setInfo(type="Video", infoLabels={"Title": playname, 'mediatype': 'video', "Plot": description})
        playlist = xbmc.PlayList(xbmc.PLAYLIST_VIDEO)
        playlist.clear()
        try:
            if channel_mode:
                host = urlparse(url.split('|')[0]).netloc
                if ':' in host and any(c.isalpha() for c in host):
                    host_check = ''
                    if '|' in url:
                        host_check = url.split('|')[0]
                    elif '%7C' in url:
                        host_check = url.split('%7C')[0]
                    req = get_headers(url)
                    checker = Check_M3U8(host_check,req,channel_proxy)
                    if checker:
                        url = checker
                import codec
                url = codec.URL_PROXY + string_encoder(url)
                li.setPath(url)
                codec.code().init()
                playlist.add(url, li)
                xbmc.Player().play(playlist)
                xbmc.executebuiltin('PlayerControl(RepeatOne)')
            elif ffmpeg_opt == "false" and ffmpeg_input == "false":
                #TESTES
                li.setContentLookup(True)
                #li.setMimeType('application/vnd.apple.mpegurl')
                li.setProperty('inputstream', 'inputstream.ffmpegdirect')
                li.setProperty('inputstream.ffmpegdirect.stream_mode', 'catchup')
                li.setProperty('inputstream.ffmpegdirect.is_realtime_stream', 'true')
                li.setProperty('inputstream.ffmpegdirect.is_catchup_stream', 'catchup')
                li.setProperty('inputstream.ffmpegdirect.catchup_granularity', '60')
                li.setProperty('inputstream.ffmpegdirect.catchup_terminates', 'true')            
                #li.setProperty('inputstream.ffmpegdirect.open_mode', 'ffmpeg')
                #li.setProperty('inputstream.ffmpegdirect.manifest_type','hls')           
                li.setProperty('inputstream.ffmpegdirect.default_url',url)
                li.setProperty('inputstream.ffmpegdirect.catchup_url_format_string',url)
                li.setProperty('inputstream.ffmpegdirect.programme_start_time','1')
                li.setProperty('inputstream.ffmpegdirect.programme_end_time','19')
                li.setProperty('inputstream.ffmpegdirect.catchup_buffer_start_time','1')
                li.setProperty('inputstream.ffmpegdirect.catchup_buffer_offset','1') 
                li.setProperty('inputstream.ffmpegdirect.default_programme_duration','19')
                #TESTES
                playlist.add(url, li)
                xbmc.Player().play(playlist)
                if repeat_opt == 'false':
                    xbmc.executebuiltin('PlayerControl(RepeatOne)')
                #xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, li)
            else:
                playlist.add(url, li)
                xbmc.Player().play(playlist)
                if repeat_opt == 'false':
                    xbmc.executebuiltin('PlayerControl(RepeatOne)')
        except:
            pass
    else:
        custom_error_log = ['\x23\x6d\x6f\x76\x69\x65\x73\x5f\x6c\x69\x73\x74\x3d','\x6d\x6f\x76\x69\x65\x32\x3d','\x6d\x6f\x76\x69\x65\x63\x64\x6e\x3d','\x73\x65\x72\x69\x65\x3d','\x73\x65\x72\x69\x65\x63\x64\x6e\x3d', '\x75\x72\x6c\x72\x65\x73\x6f\x6c\x76\x65\x72\x3d']
        if not any(playlink.startswith(x) for x in custom_error_log):
            SendErrorLog(playlink)


def valide_v2(url,referer=False,origin=False,custom_useragent=False,post=False,head=False,cookies=False,getcookies=False,replace_headers=False,get_mode=False,proxy=False,remove_forcelist=None,retry=True,timeout=TIMEOUT_DEFAULT):
    try:
        request_headers = replace_headers if replace_headers else {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'sec-ch-ua': sec_ch_ua,
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': custom_useragent or useragent
        }
        if referer:
            request_headers = update_dict(request_headers, 3, 'Referer', referer)
        if origin:
            request_headers = update_dict(request_headers, 3, 'Origin', origin)
        if 'mp4' in url:
            request_headers.update({'Range':'bytes=0-100'})
        status_forcelist = [429, 500, 502, 503, 504]
        if remove_forcelist:
            status_forcelist = [x for x in status_forcelist if x not in remove_forcelist]
        session = create_retry_session(status_forcelist=status_forcelist) if retry else requests
        if get_mode:
            request = session.get(url, headers=request_headers, timeout=timeout)
        else:
            request = session.head(url, headers=request_headers, timeout=timeout)
        if request:
            return True
        return False
    except:
        return False

def get_headers(url):
    headers_default = {'User-Agent': 'XC-IPTV'}
    headers = {}
    
    query = url.split('|', 1)
    if len(query) == 2:
        params = parse_qs(query[1])
        for key in ['User-Agent', 'Referer', 'Origin']:
            if key in params:
                headers[key] = urllib.unquote_plus(params[key][0])

    return headers if headers else headers_default

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def string_encoder(url):
    result = ""
    for character in url:
        result = result + "%" + hex(ord(character))[2:]
    return result

def natural_sort(items, key=lambda s: s):
    def get_alphanum_key_func(key):
        convert = lambda text: int(text) if text.isdigit() else text.lower()
        return lambda s: [convert(c) for c in re.split('([0-9]+)', key(s))]
    sort_key = get_alphanum_key_func(key)
    items.sort(key=sort_key)

def StringCharCode(unpack):
    try:
        filtro = re.compile('\x53\x74\x72\x69\x6e\x67\x2e\x66\x72\x6f\x6d\x43\x68\x61\x72\x43\x6f\x64\x65\x5c\x28\x28\x2e\x2b\x3f\x29\x5c\x29', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(unpack)
        for delete in filtro:
            novo = chr(int(delete) & 0xffff)
            unpack = unpack.replace('String.fromCharCode('+delete+')',"'"+novo+"'")
        filtro = re.compile("(\\\\u0.+?)'", re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(unpack)
        for delete in filtro:
            if six.PY3: novo = str.encode(delete).decode('unicode_escape')
            if six.PY2: novo = novo = delete.decode('unicode_escape')
            unpack = unpack.replace(delete,novo)
        unpack = 'https:' + unpack.replace("+",'').replace("'",'')
        return unpack
    except:
        return ''

def plus_channels(channel):
    try:
        channel,host_resolver = channel.split('plus_channel=')[1].split('#')
        try:
            if six.PY3: import hashlib
            if six.PY3: from hmac import compare_digest
            if six.PY2: import hashlib
            if six.PY2: from hmac import compare_digest
            if six.PY2: import binascii
            hashed_pw = features_checker()
            decrypt = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw + features_pass + 'chlist'
        except:
            pass
        host = getMovieData(decrypt)
        host = re.compile('\x3c\x68\x6f\x73\x74\x5f\x72\x65\x73\x6f\x6c\x76\x65\x72\x25\x73\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x68\x6f\x73\x74\x5f\x72\x65\x73\x6f\x6c\x76\x65\x72\x25\x73\x3e'%(host_resolver,host_resolver)).findall(host)[0]
        stream = decode(features_pass,str(host))
        if host_resolver == '2':
            stream, refer = stream.split('|')
            stream = plus_channels_resolver1(stream%channel, refer)
            if not stream:
                return 'stop'
        elif 'User-Agent=%s' in stream:
            stream = stream%(channel,useragent)
        else:
            stream = stream%channel
        return stream
    except:
        notify('[B]Canal indisponível![/B]')
        return 'stop'

def plus_channels_resolver1(url, referer):
    referer = getRedirect(url, referer)
    res = getMovieData(url, referer)
    if not '\x69\x6e\x64\x65\x78\x2e\x6d\x33\x75\x38' in res:
        res = custom_proxy(url, referer, cache={'format': 'minutes', 'limit': 10})
    match = re.findall('\x73\x6f\x75\x72\x63\x65\x3a\x2e\x2a\x22\x28\x2e\x2a\x3f\x29\x22',res)
    match2 = re.findall('\x72\x65\x74\x75\x72\x6e\x20\x6e\x75\x6c\x6c\x3d\x3d\x63\x5c\x3f\x22\x28\x2e\x2a\x3f\x29\x22',res)
    match3 = re.findall('\x71\x5c\x28\x27\x73\x72\x63\x27\x2c\x5c\x73\x2a\x27\x28\x5b\x5e\x27\x5d\x2b\x29\x27\x5c\x29',res)
    if match2:
        match = match2
    if match3:
        match = match3
    if match:
        stream = match[0] + '|User-Agent=%s&Referer=%s'%(useragent, referer)
        return stream
    return None

def extrair_sk_stream(dados):
    # 1. Definir o peso seguindo a regra exata do JS
    def obter_peso(qualidade):
        q = (qualidade or "").upper()
        if q == "SD" or "1080" in q:
            return 3  # 1080p
        elif q == "LD" or "720" in q:
            return 2  # 720p
        elif q == "FD":
            return 1  # 360p
        return 0
    
    # Obter a stream com a melhor qualidade
    stream = ""
    midias = dados.get("midias") or []
    if midias:
        melhor_midia = max(
            midias,
            key=lambda m: obter_peso(m.get("qualidade"))
        )
        stream = melhor_midia.get("url")
    
    # 2. Obter a legenda em portugues
    sub = ""
    legendas = dados.get("legendas") or []
    for leg in legendas:
        label = leg.get("label") or ""
        if isinstance(label, bytes):
            label = label.decode("utf-8", "ignore")
        
        import unicodedata
        label_norm = unicodedata.normalize("NFKD", label)
        label_norm = u"".join(c for c in label_norm if not unicodedata.combining(c)).lower().strip()
        url = (leg.get("url") or "").lower()
        
        if (
            "portugues" in label_norm
            or label_norm in ("pt", "pt-br", "pt-pt", "pob", "brazilian")
            or any(p in url for p in ("-pt.", "-pt-", "_pt."))
        ):
            sub = leg.get("url")
            break
    
    return stream, sub

def doramas_resolver1(url):
    try:
        error_msg = 1
        link = url.split('doramas_resolver1=')[1]
        html = getMovieData(link).replace("'",'"').replace('="//','="https://')
        if not '\x69\x66\x72\x61\x6d\x65' in html and not '\x73\x72\x63\x3d\x22' in html:
            html = custom_proxy(link, cache={'format': 'minutes', 'limit': 10}).replace("'",'"').replace('="//','="https://')
        stream = ''
        status_error = False
        hosts = re.compile('\x3c\x64\x69\x76\x20\x69\x64\x3d\x22\x73\x6f\x75\x72\x63\x65\x2d\x70\x6c\x61\x79\x65\x72\x5b\x5e\x22\x5d\x2a\x22\x5b\x5e\x3e\x5d\x2a\x3e\x2e\x2a\x3f\x28\x3f\x3a\x3c\x69\x66\x72\x61\x6d\x65\x5b\x5e\x3e\x5d\x2a\x73\x72\x63\x3d\x22\x7c\x3c\x61\x5b\x5e\x3e\x5d\x2a\x68\x72\x65\x66\x3d\x22\x29\x28\x5b\x5e\x22\x5d\x2b\x29\x2e\x2a\x3f\x3c\x2f\x64\x69\x76\x3e',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)
        if not hosts:
            hosts_alter = re.compile('\x73\x6f\x75\x72\x63\x65\x2d\x70\x6c\x61\x79\x65\x72\x2d\x5c\x64\x2e\x2b\x3f\x22\x70\x66\x72\x61\x6d\x65\x22\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x64\x69\x76\x3e',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)
            hosts = [host for host in hosts_alter if host.startswith('http')]
        for player in hosts:
            if '.php?auth=' in player:
                player = player.split('.php?auth=')[1]
                player = base64.b64decode(player).decode('utf-8')
                player = json.loads(player).get('url')
                player = urllib.unquote(player)
            if '/aviso/?url=' in player:
                player = player.split('url=')[1]
                player = urllib.unquote(player)
            if '/daycdn/' in player:
                player = 'https://www.dailymotion.com/embed/video/%s'%player.split('key=')[1]
            if player.startswith('https://rumble.com'):
                status_error = True
                continue
            elif 'mega.nz' in player:
                status_error = True
                continue
            elif player.startswith('https://q1n.net/off/?url='):
                status_error = True
                continue
            elif player.startswith('https://doramas.upns.ink'):
                status_error = True
                continue
            elif player.startswith('https://sk-api.alibabacdn.net/'):
                stream, sub = resolvers.alibabacdn(player)
                if valide_v2(stream):
                    return stream, sub
            if 'sk-boyceta' in player:
                sk_headers = {
                    "User-Agent": useragent,
                    "Referer": player
                }
                sk_refer = "https://{hostname}".format(hostname=urlparse(player).netloc)
                html = getMovieData('%s&mode=to-salvando-seu-ip'%player, append_headers=sk_headers)
                stream_json = json.loads(html)
                stream, sub = extrair_sk_stream(stream_json)
                if not stream:
                    continue
                sk_headers["Origin"] = sk_refer
                sk_headers["Referer"] = sk_refer + "/"
                stream_headers = helpers.append_headers(sk_headers)
                if sub:
                    sub = sub + stream_headers
                return stream + stream_headers, sub
            elif player.startswith('https://streamingverde.com'):
                origin = 'https://streamingverde.com'
                referer = '%s/'%origin
                html = getMovieData(player.replace('#', ''))
                match = re.search('\x76\x61\x72\x5c\x73\x2b\x76\x69\x64\x65\x6f\x53\x6f\x75\x72\x63\x65\x5c\x73\x2a\x3d\x5c\x73\x2a\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22', html)
                if not match:
                    continue
                stream = match.group(1)
                if valide_v2(stream, referer, origin):
                    return '%s|User-Agent=%s&Origin=%s&Referer=%s'%(stream, useragent, origin, referer),''
            elif player.startswith('https://csst.online'):
                html = getMovieData(player, '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x64\x6f\x72\x61\x6d\x61\x73\x6f\x6e\x6c\x69\x6e\x65\x2e\x6e\x65\x74\x2f')
                pattern = 'file:"\[.*?\].*,'
                if not re.findall(pattern,html):
                    pattern = 'file:"(.*?)"'
                    if re.findall(pattern,html):
                        stream = re.findall(pattern,html)[-1].replace('"','')
                        refer = 'https://%s'%urlparse(stream).netloc
                        if valide_v2(stream,refer):
                            return '%s|User-Agent=%s&Referer=%s'%(stream,useragent,refer),''
                if re.findall(pattern,html):
                    stream_links = re.findall(pattern,html)[-1]
                    pattern = '\[.*?\](.*?),'
                    if re.findall(pattern,stream_links):
                        stream = re.findall(pattern,stream_links)[-1].replace('"','')
                        refer = 'https://%s'%urlparse(stream).netloc
                        if valide_v2(stream,refer):
                            return '%s|User-Agent=%s&Referer=%s'%(stream,useragent,refer),''
            elif player.startswith('https://embedrise.com'):
                html = getMovieData(player)
                if '\x3c\x74\x69\x74\x6c\x65\x3e\x4e\x6f\x74\x20\x46\x6f\x75\x6e\x64\x3c\x2f\x74\x69\x74\x6c\x65\x3e' in html:
                    continue
                stream = re.findall('\x73\x6f\x75\x72\x63\x65\x2e\x73\x72\x63\x3d\x22\x28\x2e\x2a\x3f\x29\x22',html)
                host = urlparse(player).netloc
                refer,origin = 'https://%s/'%host,'https://%s'%host
                if stream:
                    stream = stream[-1]
                    if valide_v2(stream,refer,origin):
                        return '%s|Origin=%s&Referer=%s&User-Agent=%s'%(stream,origin,refer,useragent),''
            elif player.startswith('https://rogeriobetin.com'):
                html = getMovieData(player, '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x64\x6f\x72\x61\x6d\x61\x73\x6f\x6e\x6c\x69\x6e\x65\x2e\x6e\x65\x74\x2f', remove_forcelist=[500])
                pattern = '\x22\x66\x69\x6c\x65\x22\x2e\x2a\x3f\x3a\x2e\x2a\x3f\x22\x28\x2e\x2a\x3f\x29\x22'
                if re.findall(pattern,html):
                    stream = re.findall(pattern,html)[-1]
                    stream = stream.replace('\\/', '/')
                    refer = 'https://rogeriobetin.com/'
                    if ('.m3u8' in stream) and (valide_v2(stream,refer) or valide_v2(stream,refer,get_mode=True)):
                        # Adiciona proxy + parâmetros ao final de cada link
                        stream_m3u = getMovieData(stream,refer)
                        stream_m3u = re.sub(
                            r'^(https?://[^\s]+)',
                            lambda m: "http://127.0.0.1:55333/?url={}&Referer={}&User-Agent={}".format(
                                string_encoder(m.group(1)), string_encoder(refer), string_encoder(useragent)
                            ),
                            stream_m3u,
                            flags=re.MULTILINE
                        )
                        py = os.path.join(home, "Playlist.m3u8")
                        file = open(py, "w", encoding="utf-8")
                        file.write(stream_m3u)
                        file.close()
                        if six.PY3: return home + 'Playlist.m3u8',''
                        if six.PY2: return home + '\Playlist.m3u8',''
                    elif ('.mp4' in stream) and (valide_v2(stream,refer) or valide_v2(stream,refer,get_mode=True)):
                        return '%s|User-Agent=%s&Referer=%s'%(stream,useragent,refer),''
            elif 'doramasonline' in player and 'odacdn' in player:
                refer = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x64\x6f\x72\x61\x6d\x61\x73\x6f\x6e\x6c\x69\x6e\x65\x2e\x6e\x65\x74\x2f'
                html = getMovieData(player, refer)
                file_video = '\x22\x66\x69\x6c\x65\x22\x5c\x73\x2a\x3a\x5c\x73\x2a\x22\x28\x2e\x2a\x3f\x29\x22'
                get_link = re.search(file_video, html)
                stream = get_link.group(1) if get_link else None
                if stream:
                    if 'cdn_stream.m3u8' in stream:
                        if not valide_v2(stream,refer) or not valide_v2(stream,refer,get_mode=True):
                            continue
                        stream_m3u = getMovieData(stream, refer)
                        stream_checker = re.search(
                            r'^(https?://[^\s]+)',
                            stream_m3u,
                            flags=re.MULTILINE
                        )
                        if stream_checker:
                            stream_checker = stream_checker.group(1)
                            if not valide_v2(stream_checker, refer, timeout=TIMEOUT_DEFAULT, retry=False):
                                continue
                        stream_m3u = re.sub(
                            r'^(https?://[^\s]+)',
                            lambda m: "http://127.0.0.1:55333/?url={}&Referer={}&User-Agent={}".format(
                                string_encoder(m.group(1)), string_encoder(refer), string_encoder(useragent)
                            ),
                            stream_m3u,
                            flags=re.MULTILINE
                        )
                        py = os.path.join(home, "Playlist.m3u8")
                        file = open(py, "w", encoding="utf-8")
                        file.write(stream_m3u)
                        file.close()
                        if six.PY3: return home + 'Playlist.m3u8',''
                        if six.PY2: return home + '\Playlist.m3u8',''
                    if valide_v2(stream,refer) or valide_v2(stream,refer,get_mode=True):
                        return '%s|User-Agent=%s&Referer=%s'%(stream,useragent,refer),''
            elif 'watch.brplayer' in player or 'watch.brstream' in player:
                player = player.replace('.site','.cc')
                host = urlparse(player).netloc
                media_id = player.split('=')[1]
                stream = resolvers.brplayer(host,media_id)
                if not stream == 'not found':
                    return stream,''
            elif player.startswith('https://play.vidyard.com'):
                if not '/player/' in player:
                    player = player.replace('https://play.vidyard.com/','https://play.vidyard.com/player/').replace('?','.json?')
                html = getMovieData(player)
                if not 'Video Not Found' in html:
                    source = json.loads(html).get('payload').get('chapters')[0].get('sources').get('mp4')[0].get('url')
                    if source:
                        return '%s|User-Agent=%s&Origin=https://play.vidyard.com&Referer=%s'%(source,useragent,player),''
                status_error = True
            elif player.startswith('https://player.jmvstream.com'):
                html = getMovieData(player)
                if not 'Transmissão não disponível' in html:
                    try:
                        stream = re.findall('\x70\x6c\x61\x79\x65\x72\x2e\x2a\x3f\x73\x72\x63\x22\x3a\x22\x28\x2e\x2a\x3f\x29\x22',html)[0]
                        if stream:
                            return '%s|User-Agent=%s&Referer=https://player.jmvstream.com/'%(stream,useragent),''
                    except:
                        pass
            elif player.startswith('https://ok.ru'):
                stream,sub = resolvers.detect(player)
                if stream and not stream == 'not found':
                    return stream,sub
                status_error = True
            elif 'dailymotion.com' in player or 'vimeo.com' in player:
                stream = resolvers.detect(player)
                if stream and not stream == 'not found':
                    return stream,''
                status_error = True
            elif 'video.wixstatic' in player and player[-4:] == '.mp4':
                if valide_v2(player):
                    return '%s|User-Agent=%s'%(player,useragent),''
            elif player.endswith('.mp4'):
                if valide_v2(player):
                    return '%s|User-Agent=%s'%(player,useragent),''
            else:
                status_error = False
                if '/anicx.link/' in player:
                    player = player.replace('/anicx.link/','/anicx.links6/') + '&playvideo'
                if '/ACX3/oncx.php' in player:
                    player = player.replace('/ACX3/oncx.php','/acx/oncx6.php')
                if '/playerscx/pla.php?id=' in player:
                    player = player.replace('/playerscx/pla.php?id=','/playcxs1/pla.php?id=') + '&playvideo'
                error_msg = 2
                html = getMovieData(player,link).replace("'",'"')
                file_video = '\x22\x66\x69\x6c\x65\x22\x5c\x73\x2a\x3a\x5c\x73\x2a\x22\x28\x2e\x2a\x3f\x29\x22'
                if 'drive.google.com/file' in html:
                    html = re.compile('\x69\x66\x72\x61\x6d\x65\x2e\x2b\x3f\x73\x72\x63\x3d\x22\x28\x2e\x2b\x3f\x29\x22',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)[0]
                    media_id = re.findall('(?:\/\/|\.)((?:.+)\.(?:.+))\/(?:d)\/(.+)\/',html)[0][1]
                    html = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x64\x72\x69\x76\x65\x2e\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x67\x6f\x6f\x67\x6c\x65\x2e\x63\x6f\x6d\x2f\x64\x6f\x77\x6e\x6c\x6f\x61\x64\x3f\x69\x64\x3d\x25\x73\x26\x65\x78\x70\x6f\x72\x74\x3d\x64\x6f\x77\x6e\x6c\x6f\x61\x64\x26\x61\x75\x74\x68\x75\x73\x65\x72\x3d\x30'%media_id)
                    uuid_stream = re.findall('\x6e\x61\x6d\x65\x3d\x22\x75\x75\x69\x64\x22\x20\x76\x61\x6c\x75\x65\x3d\x22\x28\x2e\x2a\x3f\x29\x22',html)
                    if uuid_stream:
                        stream_ = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x64\x72\x69\x76\x65\x2e\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x67\x6f\x6f\x67\x6c\x65\x2e\x63\x6f\x6d\x2f\x64\x6f\x77\x6e\x6c\x6f\x61\x64\x3f\x69\x64\x3d\x25\x73\x26\x65\x78\x70\x6f\x72\x74\x3d\x64\x6f\x77\x6e\x6c\x6f\x61\x64\x26\x63\x6f\x6e\x66\x69\x72\x6d\x3d\x74\x26\x75\x75\x69\x64\x3d\x25\x73'%(media_id,uuid_stream[0])
                        return '%s|User-Agent=%s'%(stream_,useragent),''
                    status_error = True
                    continue
                if 'vimeo.com' in html:
                    html = re.compile('\x69\x66\x72\x61\x6d\x65\x2e\x2b\x3f\x73\x72\x63\x3d\x22\x28\x2e\x2b\x3f\x29\x22',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)[0]
                    stream = resolvers.detect(html)
                    if stream and not stream == 'not found':
                        return stream,''
                    status_error = True
                    continue
                if 'drm:' in html and 'clearKeys:' in html:
                    status_error = True
                    continue
                if not re.search(file_video, html) or not '\x74\x68\x69\x73\x2e\x73\x72\x63\x28\x5b\x7b\x73\x72\x63\x3a\x22' in html:
                    html = custom_proxy(player, link, cache={'format': 'minutes', 'limit': 10}).replace("'",'"')
                if 'drm:' in html and 'clearKeys:' in html:
                    status_error = True
                    continue
                status_error = False
                if '\x74\x68\x69\x73\x2e\x73\x72\x63\x28\x5b\x7b\x73\x72\x63\x3a\x22' in html:
                    pattern = '\x74\x68\x69\x73\x5c\x2e\x73\x72\x63\x5c\x28\x5c\x5b\x5c\x7b\x73\x72\x63\x3a\x22\x28\x2e\x2a\x3f\x29\x22'
                    matches = re.findall(pattern, html)
                    stream = matches[0] if matches else ''
                elif re.search(file_video, html):
                    stream = re.compile(file_video,re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)[0].replace('\/','/')
                else:
                    stream = ''
                sub = ''
                try:
                    sub = re.compile('\x66\x69\x6c\x65\x3a\x20\x22\x28\x2e\x2a\x3f\x29\x22',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)[0]
                except:
                    pass
                if valide_v2(stream,link):
                    if sub:
                        sub = '%s|User-Agent=%s&Referer=%s'%(sub,useragent,link)
                    if 'googleusercontent.com' in stream:
                        return '%s|User-Agent=%s'%(stream,useragent),sub
                    return '%s|User-Agent=%s&Referer=%s'%(stream,useragent,link),sub
                status_error = True
        if len(hosts) == 1:
            status_error = True
        if status_error:
            return 'not found',''
        return '',''
    except:
        xbmcgui.Dialog().ok('Aviso:', '[B]Avise um moderador sobre esse problema.[CR][COLOR gold]Doramas Resolver 1 - Código: %s[/COLOR][/B]'%error_msg)
        return '',''

def animes3_resolver(url):
    def clean_html(html):
        return html.replace(
            '\x63\x6c\x61\x73\x73\x3d\x22\x69\x63\x6f\x6e\x2d\x70\x6c\x61\x79\x5f\x61\x72\x72\x6f\x77\x22\x3e\x3c\x2f\x62\x3e\x20',
            '\x63\x6c\x61\x73\x73\x3d\x22\x69\x63\x6f\x6e\x2d\x70\x6c\x61\x79\x5f\x61\x72\x72\x6f\x77\x22\x3e\x3c\x2f\x62\x3e'
        ).replace(
            '\x20\x3c\x2f\x61\x3e\x3c\x2f\x6c\x69\x3e',
            '\x3c\x2f\x61\x3e\x3c\x2f\x6c\x69\x3e'
        )
    def extract_links_and_languages(html):
        link_pattern = re.compile(
            '\x3c\x64\x69\x76\x20\x69\x64\x3d\x22\x6f\x70\x74\x69\x6f\x6e\x2d\x2e\x2a\x3f\x73\x72\x63\x3d\x22\x28\x2e\x2a\x3f\x29\x22\x2e\x2a\x3f\x3c\x2f\x64\x69\x76\x3e',
            re.MULTILINE | re.DOTALL | re.IGNORECASE
        )
        lang_pattern = re.compile(
            '\x3c\x6c\x69\x3e\x3c\x61\x20\x63\x6c\x61\x73\x73\x3d\x22\x6f\x70\x74\x69\x6f\x6e\x73\x2e\x2a\x3f\x3c\x62\x20\x63\x6c\x61\x73\x73\x3d\x22\x69\x63\x6f\x6e\x2d\x70\x6c\x61\x79\x5f\x61\x72\x72\x6f\x77\x22\x3e\x3c\x2f\x62\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x61\x3e\x3c\x2f\x6c\x69\x3e',
            re.MULTILINE | re.DOTALL | re.IGNORECASE
        )
        return link_pattern.findall(html), lang_pattern.findall(html)
    def prompt_language_selection():
        dialog = xbmcgui.Dialog()
        return dialog.select('ESCOLHA O IDIOMA', ['[B]ASSISTIR DUBLADO[/B]', '[B]ASSISTIR LEGENDADO[/B]'])
    try:
        error_msg = 1
        html = clean_html(getMovieData(url))
        if not re.search('\x3c\x64\x69\x76\x20\x69\x64\x3d\x22\x6f\x70\x74\x69\x6f\x6e\x2d\x2e\x2a\x3f\x73\x72\x63\x3d\x22\x2e\x2a\x3f\x22\x2e\x2a\x3f\x3c\x2f\x64\x69\x76\x3e', html, re.MULTILINE | re.DOTALL | re.IGNORECASE):
            html = clean_html(custom_proxy(url, cache={'format': 'minutes', 'limit': 10}))
        error_msg = 2
        links, languages = extract_links_and_languages(html)
        if len(languages) > 1:
            for i in range(min(2, len(languages))):
                if re.search('FullHD', languages[i], re.IGNORECASE):
                    languages.pop(i)
                    links.pop(i)
                    break
        if len(links) > 1 and 'Legendado' in languages[0]:
            links.reverse()
            languages.reverse()
        selected = None
        if len(links) > 1:
            index = prompt_language_selection()
            if index < 0:
                notify('REPRODUÇÃO CANCELADA!')
                return 'stop'
            error_msg = 3
            selected = links[index]
        elif links:
            error_msg = 4
            selected = links[0]
        else:
            xbmcgui.Dialog().ok('Aviso:', '[B]Episódio indisponível.[CR][COLOR gold]Animes Resolver 3 - Código: 404[/COLOR][/B]')
            return 'stop'
        if 'blogger' in selected:
            resolved = resolvers.blogger(selected)
            if resolved == 'not found':
                xbmcgui.Dialog().ok('Aviso:', '[B]Episódio indisponível.[CR][COLOR gold]Animes Resolver 3 - Código: 404[/COLOR][/B]')
                return 'stop'
            return resolved if resolved else selected
        else:
            return selected
    except Exception:
        return '%s - error code %s'%(url, error_msg)

def overflix_domain():
    html = getMovieData('https://%s'%OVERFLIXTV_HOST).replace('\n','').replace('\r','').replace("'",'"')
    bloco_alert = re.search(r'<div[^>]*class="alert alert-info"[^>]*>(.*?)</div>', html, re.DOTALL | re.IGNORECASE)
    if bloco_alert:
        conteudo = bloco_alert.group(1)
        link_match = re.search(r'<a[^>]*href="([^"]+)"', conteudo, re.IGNORECASE)
        if link_match:
            url = link_match.group(1)
            dominio = urlparse(url).netloc
            if dominio.lower() != OVERFLIXTV_HOST.lower():
                return dominio
    
    payload_match = re.search(r'window\.domainAlertPayload\s*=\s*"([^"]+)"', html)
    if payload_match:
        b64_str = payload_match.group(1)
        try:
            decoded = base64.b64decode(b64_str).decode("utf-8")
            data = json.loads(decoded)
            
            if "baseUrl" in data:
                base64_url = data["baseUrl"]
                url = base64.b64decode(base64_url).decode("utf-8")
                dominio = urlparse(url).netloc
                if dominio.lower() != OVERFLIXTV_HOST.lower():
                    return dominio
        except Exception as e:
            pass
        
    return OVERFLIXTV_HOST

def overflix_resolver(url):
    try:
        OVERFLIXTV_HOST_LOCAL = overflix_domain()
        if url.startswith('movie2='):
            url = 'https://%s/filmes/online/%s/'%(OVERFLIXTV_HOST,url.split('movie2=')[1])
        else:
            url = url.split('serie3=')[1]
        
        video_id = url.rstrip('/').split('-')[-1]
        base_api = "https://{hostname}/index.php?app=videobox&module=video&controller=view&do=playerData&id={video_id}".format(
            hostname=OVERFLIXTV_HOST_LOCAL,
            video_id=video_id
        )
        
        json_str = getMovieData(base_api, url, append_headers={"X-Requested-With": "XMLHttpRequest"})
        data = json.loads(json_str)
        
        if data.get("redirect"):
            json_str = getMovieData(data["redirect"], url, append_headers={"X-Requested-With": "XMLHttpRequest"})
            data = json.loads(json_str)
        
        # Links base fixos
        players_base = {
            "mixdrop": "https://mixdrop.ps/e/",
            "streamtape": "https://streamtape.com/e/",
            #"byse": "https://bysebuho.com/e/",
            "doodstream": "https://myvidplay.com/e/"
        }
        
        # Títulos padrão dos servidores
        server_titles = {
            "mixdrop": "[B]MIXDROP - RÁPIDO[/B]",
            "streamtape": "[B]STREAMTAPE - A ÚLTIMA ESPERANÇA[/B]",
            "byse": "[B]BYSE - ANTIGO FILEMOON[/B]",
            "doodstream": "[B]DOODSTREAM - INDICADO PARA INTERNET LENTA[/B]"
        }
        
        # Função para converter string de servidores em dict
        def parse_servers(servers_str):
            servers_str = servers_str.replace("&amp;", "&")
            pairs = servers_str.split("&")
            result = {}
            for p in pairs:
                if "=" in p:
                    k, v = p.split("=", 1)
                    result[k.strip().lower()] = v.strip()
            return result
        
        servers_dub = parse_servers(data["servers_dub"])
        servers_leg = parse_servers(data["servers_leg"])
        
        # Construir dicionário final com links base e IDs
        players_dict = {}
        for nome, url in players_base.items():
            players_dict[nome] = {
                "url": url,
                "idiomas": {}
            }
            if nome in servers_dub:
                players_dict[nome]["idiomas"]["dublado"] = servers_dub[nome]
            if nome in servers_leg:
                players_dict[nome]["idiomas"]["legendado"] = servers_leg[nome]

        # Verificar se há dual audio
        tem_dublado = any("dublado" in p["idiomas"] for p in players_dict.values())
        tem_legendado = any("legendado" in p["idiomas"] for p in players_dict.values())
        
        idioma_escolhido = None
        
        if tem_dublado and tem_legendado:
            # Diálogo de escolha de idioma
            dialog = xbmcgui.Dialog()
            idiomas = []
            if tem_dublado:
                idiomas.append("[B]ASSISTIR DUBLADO[/B]")
            if tem_legendado:
                idiomas.append("[B]ASSISTIR LEGENDADO[/B]")

            index_idioma = dialog.select("ESCOLHA O IDIOMA", idiomas)
            if index_idioma == -1:
                notify("[B]REPRODUÇÃO CANCELADA![/B]", 200)
                return 'stop'
            idioma_escolhido = "dublado" if "DUBLADO" in idiomas[index_idioma] else "legendado"
        else:
            # Se não houver dual audio, define direto o idioma disponível
            idioma_escolhido = "dublado" if tem_dublado else "legendado"
        
        # Diálogo de escolha de servidor (somente os que têm o idioma escolhido)
        if idioma_escolhido:
            servidores_opcoes = []
            servidores_map = []
            for nome, dados in players_dict.items():
                if idioma_escolhido in dados["idiomas"]:
                    servidores_opcoes.append(server_titles[nome])
                    servidores_map.append(nome)
            
            dialog = xbmcgui.Dialog()
            index_server = dialog.select("ESCOLHA O SERVIDOR", servidores_opcoes)
            
            if index_server == -1:
                notify("[B]REPRODUÇÃO CANCELADA![/B]", 200)
                return 'stop'
            
            servidor_escolhido = servidores_map[index_server]
            id_final = players_dict[servidor_escolhido]["idiomas"].get(idioma_escolhido)
            
            if not id_final:
                notify("[B]REPRODUÇÃO CANCELADA![/B]", 200)
                return 'stop'
            
            link_final = players_dict[servidor_escolhido]["url"] + id_final
            return link_final
        
    except Exception:
        xbmcgui.Dialog().ok(
        'Aviso:',
        '[B]Não foi possível obter o link.'
        '[CR][COLOR gray]Operadoras bloqueando?[CR]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]'
        )
        return 'stop'

def bunnycdn_resolver(url):
    try:
        from urllib.parse import urljoin, urlparse
        
        if url.startswith("bunnycdn_episodes="):
            url = url.split("bunnycdn_episodes=")[1]
        elif url.startswith("bunnycdn_mv="):
            url = url.split("bunnycdn_mv=")[1]
        
        html = getMovieData(url)
        
        if not html:
            xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![/B]")
            return 'stop'
        
        parsed = urlparse(url)
        domain_base = "{scheme}://{netloc}/".format(scheme=parsed.scheme, netloc=parsed.netloc)

        padrao_iframe = re.compile(r'<iframe[^>]+src=["\'](.*?)["\']', re.IGNORECASE)
        iframes = padrao_iframe.findall(html)

        links = {"dublado": "", "legendado": ""}

        for src in iframes:
            src_lower = src.lower()
            full_url = urljoin(domain_base, src)
            if "dub" in src_lower and not links["dublado"]:
                links["dublado"] = full_url
            elif "leg" in src_lower and not links["legendado"]:
                links["legendado"] = full_url

        dialog = xbmcgui.Dialog()

        if links["dublado"] and links["legendado"]:
            escolha = dialog.select(
                'ESCOLHA O IDIOMA',
                ['[B]ASSISTIR DUBLADO[/B]', '[B]ASSISTIR LEGENDADO[/B]']
            )
            if escolha == 0:
                stream = resolvers.bunnycdn(links["dublado"])
            elif escolha == 1:
                stream = resolvers.bunnycdn(links["legendado"])
            else:
                stream = None
        else:
            link = links["dublado"] or links["legendado"]
            stream = resolvers.bunnycdn(link) if link else None

        if not stream or stream == 'not found':
            xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![/B]")
            return 'stop'

        stream_headers = get_headers(stream)
        if not valide_v2(stream.split('|')[0], replace_headers=stream_headers):
            xbmcgui.Dialog().ok('Aviso:', '[B]BunnyCDN: [COLOR gold]Tente novamente, se o mesmo aviso for exibido, significa que o conteúdo está offline![/COLOR][/B]')
            return 'stop'
        
        return stream
    except:
        xbmcgui.Dialog().ok('Aviso:','[B]Avise um moderador sobre esse problema.[CR][COLOR gold]BunnyCDN - Código: 404[/COLOR][/B]')
        return ''

def wovy_seasonslinks(url,season,custom_useragent):
    try:
        manage_cloudrequest()
        import cloudrequest, html
        WOVY_URI = decode(features_pass, WOVY_URL)
        livewire_url = "\x25\x73\x2f\x6c\x69\x76\x65\x77\x69\x72\x65\x2f\x75\x70\x64\x61\x74\x65"%WOVY_URI
        headers = {
            'Host':urlparse(WOVY_URI).netloc,
            'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language':'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding':'gzip, deflate',
            'X-Requested-With':'\x63\x6f\x6d\x2e\x61\x70\x70\x2e\x77\x61\x74\x63\x68\x75\x67',
            'Sec-Fetch-Site':'same-origin',
            'Sec-Fetch-Mode':'navigate',
            'Sec-Fetch-User':'?1',
            'Sec-Fetch-Dest':'document',
            'Referer':'\x25\x73\x2f\x74\x76\x2d\x73\x68\x6f\x77\x73'%WOVY_URI,
            'Upgrade-Insecure-Requests':'1',
            'User-Agent':custom_useragent
        }
        session = cloudrequest.create_scraper(browser={'browser': 'firefox','platform': 'windows','mobile': False})
        # Requisição GET para obter o HTML da página
        res = session.get(page_url, headers=headers)
        html_content = res.text
        # Extrai o token CSRF da meta tag
        csrf_match = re.search('\x3c\x6d\x65\x74\x61\x20\x6e\x61\x6d\x65\x3d\x22\x63\x73\x72\x66\x2d\x74\x6f\x6b\x65\x6e\x22\x20\x63\x6f\x6e\x74\x65\x6e\x74\x3d\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22', html_content)
        csrf_token = csrf_match.group(1) if csrf_match else None
        # Extrai todos os snapshots
        snapshot_matches = re.findall('\x77\x69\x72\x65\x3a\x73\x6e\x61\x70\x73\x68\x6f\x74\x5c\x73\x2a\x3d\x5c\x73\x2a\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22', html_content)
        snapshots = [html.unescape(s) for s in snapshot_matches]
        # Filtra o snapshot do componente principal
        main_snapshot = None
        for s in snapshots:
            try:
                data = json.loads(s)
                if data.get("memo", {}).get("name") == "theme.default.tv":
                    main_snapshot = s
                    break
            except Exception:
                continue
        # Monta o corpo da requisição
        payload = {
            "_token": csrf_token,
            "components": [
                {
                    "snapshot": main_snapshot,
                    "updates": {
                        "selected": season
                    },
                    "calls": []
                }
            ]
        }
        # Cabeçalhos necessários
        headers.update({
            "Origin": WOVY_URI,
            "Referer": page_url,
            "X-CSRF-TOKEN": csrf_token
        })
        # Envia a requisição POST
        dados = session.post(livewire_url, json=payload, headers=headers).json()
        # Extrai o HTML
        html_renderizado = dados["components"][0]["effects"]["html"]
        # Salva em um arquivo HTML
        return html_renderizado
    except:
        pass
    return None

def wovy_streamlink(url,custom_useragent):
    try:
        manage_cloudrequest()
        import cloudrequest, html
        WOVY_URI = decode(features_pass, WOVY_URL)
        livewire_url = "\x25\x73\x2f\x6c\x69\x76\x65\x77\x69\x72\x65\x2f\x75\x70\x64\x61\x74\x65"%WOVY_URI
        headers = {
            'Host':urlparse(WOVY_URI).netloc,
            'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language':'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            'Accept-Encoding':'gzip, deflate',
            'X-Requested-With':'\x63\x6f\x6d\x2e\x61\x70\x70\x2e\x77\x61\x74\x63\x68\x75\x67',
            'Sec-Fetch-Site':'same-origin',
            'Sec-Fetch-Mode':'navigate',
            'Sec-Fetch-User':'?1',
            'Sec-Fetch-Dest':'document',
            'Referer':url,
            'Upgrade-Insecure-Requests':'1',
            'User-Agent':custom_useragent
        }
        session = cloudrequest.create_scraper(browser={'browser': 'firefox','platform': 'windows','mobile': False})
        # Requisição GET
        res = session.get(url, headers=headers)
        html_content = res.text
        # Extrai o token CSRF
        csrf_match = re.search('\x3c\x6d\x65\x74\x61\x20\x6e\x61\x6d\x65\x3d\x22\x63\x73\x72\x66\x2d\x74\x6f\x6b\x65\x6e\x22\x20\x63\x6f\x6e\x74\x65\x6e\x74\x3d\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22', html_content)
        csrf_token = csrf_match.group(1) if csrf_match else None
        # Extrai o snapshot do componente 'theme.default.episode'
        snapshot = None
        for match in re.findall('\x77\x69\x72\x65\x3a\x73\x6e\x61\x70\x73\x68\x6f\x74\x5c\x73\x2a\x3d\x5c\x73\x2a\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22', html_content):
            decoded = html.unescape(match)
            try:
                data = json.loads(decoded)
                if data.get("memo", {}).get("name") == "theme.default.episode":
                    snapshot = decoded
                    break
            except:
                continue
        # Monta o payload completo
        if snapshot and csrf_token:
            payload = {
                "_token": csrf_token,
                "components": [
                    {
                        "snapshot": snapshot,
                        "updates": {},
                        "calls": [
                            {
                                "path": "",
                                "method": "watching",
                                "params": []
                            }
                        ]
                    }
                ]
            }
            headers = {
                "Content-Type": "application/json",
                "X-Livewire": "",
                "X-CSRF-TOKEN": csrf_token,
                "X-Requested-With": "XMLHttpRequest",
                "Referer": url,
                "User-Agent": custom_useragent
            }
            res = session.post(livewire_url, headers=headers, json=payload)
            if res.ok:
                scripts = res.json()["components"][0]["effects"]["html"]
                match = re.search(r'<script[^>]*data-shaka-config[^>]*>(.*?)</script>', scripts, re.DOTALL)
                if match:
                    json_text = match.group(1)
                    data = json.loads(json_text)
                    m3u8_url = data.get("m3u8Url", "")
                    if not m3u8_url:
                        m3u8_url = data.get("proxiedSrc", "")
                    return m3u8_url.replace("\\/", "/")
    except:
        pass
    return None

def wvmob_resolver(url):
    try:
        if features_enable == 'true' and not features_pass == '':
            if not features_checker():
                xbmcgui.Dialog().ok('Aviso:', '[B]Opção indisponível - Reinicie seu Kodi.[/B]')
                return 'stop',''
        else:
            xbmcgui.Dialog().ok('Aviso:', '[B]Opção indisponível - Reinicie seu Kodi.[/B]')
            return 'stop',''
        import ast
        url = ast.literal_eval(url)
        wvmob_user = url[2]
        refer = url[1]
        url = url[0]
        WOVY_URI = decode(features_pass, WOVY_URL)
        stream_link = wovy_streamlink(url,wvmob_user)
        if not stream_link:
            return "",""
        refer_stream = '%s://%s'%(urlparse(stream_link).scheme,urlparse(stream_link).netloc)
        link = ''
        try:
            link = getWVMData(stream_link,refer_stream,wvmob_user)
            stream_pkg = re.compile('\x45\x58\x54\x2d\x58\x2d\x53\x54\x52\x45\x41\x4d\x2d\x49\x4e\x46\x2e\x2b\x3f\x28\x68\x74\x74\x70\x2e\x2b\x3f\x5c\x2e\x6d\x33\x75\x38\x29',re.MULTILINE|re.DOTALL).findall(link)[0]
        except:
            wvmob_user = ''
            if not xbmcaddon.Addon().getSetting("wvmob_user"):
                wvmob_time = str(time.time()).split('.')[0]
                wvmob_time = datetime.fromtimestamp(int(wvmob_time)) + timedelta(hours=5)
                params = '\x7b\x27\x77\x76\x6d\x6f\x62\x27\x3a\x20\x31\x7d'
                wvmob_user = resolver_api(params).get('result')
                addon.setSetting("wvmob_user",str(wvmob_user))
                addon.setSetting("wvmob_time",str(wvmob_time.timestamp()).split('.')[0])
            elif int(xbmcaddon.Addon().getSetting("wvmob_time")) <= int(str(time.time()).split('.')[0]):
                wvmob_time = str(time.time()).split('.')[0]
                wvmob_time = datetime.fromtimestamp(int(wvmob_time)) + timedelta(hours=5)
                params = '\x7b\x27\x77\x76\x6d\x6f\x62\x27\x3a\x20\x31\x7d'
                wvmob_user = resolver_api(params).get('result')
                addon.setSetting("wvmob_user",str(wvmob_user))
                addon.setSetting("wvmob_time",str(wvmob_time.timestamp()).split('.')[0])
            else:
                wvmob_user = xbmcaddon.Addon().getSetting("wvmob_user")
            link = getWVMData(stream_link,refer_stream,wvmob_user)
        stream_pkg = re.compile('\x45\x58\x54\x2d\x58\x2d\x53\x54\x52\x45\x41\x4d\x2d\x49\x4e\x46\x2e\x2b\x3f\x28\x68\x74\x74\x70\x2e\x2b\x3f\x5c\x2e\x6d\x33\x75\x38\x29',re.MULTILINE|re.DOTALL).findall(link)[0]
        stream_lang = re.compile('\x4c\x41\x4e\x47\x55\x41\x47\x45\x3d\x22\x70\x74\x22\x2c\x55\x52\x49\x3d\x22\x28\x2e\x2a\x3f\x29\x22').findall(link)
        if link == '':
            xbmcgui.Dialog().ok('Aviso:', '[B]Episódio ou Temporada não disponível.[/B]')
            return '',''
        sub = ''
        if stream_lang:
            sub = stream_lang[0]
            get_sub = getWVMData(sub,refer_stream,wvmob_user)
            try:
                get_sub = re.findall('.*?.vtt',get_sub)[0]
                sub = get_sub + '|User-Agent=%s&Referer=%s'%(wvmob_user,refer_stream)
            except:
                sub = ''
        link = link.replace('\x55\x52\x49\x3d\x22\x22','\x55\x52\x49\x3d\x22\x52\x45\x4d\x4f\x56\x45\x22')
        stream_fix = re.compile('\x55\x52\x49\x3d\x22\x28\x2e\x2b\x3f\x29\x22',re.MULTILINE|re.IGNORECASE|re.DOTALL).findall(link)
        for replace in stream_fix:
            if not "REMOVE" in replace:
                link = link.replace(replace, 'http://127.0.0.1:55333/?url=' + urllib.quote_plus(replace) + '&Referer=%s&User-Agent=%s'%(urllib.quote_plus(refer_stream),urllib.quote_plus(wvmob_user)))
        if six.PY3: link = link.replace(stream_pkg,home + 'PlaylistTemp.m3u8').replace('\x55\x52\x49\x3d\x22\x52\x45\x4d\x4f\x56\x45\x22','\x55\x52\x49\x3d\x22\x22')
        if six.PY2: link = link.replace(stream_pkg,home + '\PlaylistTemp.m3u8').replace('\x55\x52\x49\x3d\x22\x52\x45\x4d\x4f\x56\x45\x22','\x55\x52\x49\x3d\x22\x22')
        py = os.path.join(home, "Playlist.m3u8")
        file = open(py, "w", encoding="utf-8")
        file.write(link.replace('\r',''))
        file.close()
        link = ''
        link = getWVMData(stream_pkg,refer_stream,wvmob_user).replace('\r','')
        #####
        stream_fix = re.compile('\x28\x68\x74\x74\x70\x73\x2e\x2b\x3f\x2e\x74\x73\x29', re.MULTILINE|re.IGNORECASE).findall(link)
        for replace in stream_fix:
            link = link.replace(replace,urllib.quote_plus(replace))
        link = link.replace('https%3A%2F%2F','http://127.0.0.1:55333/?url=https://')
        #rem = re.compile('\x5c\x23\x45\x58\x54\x49\x4e\x46\x5c\x3a\x2e\x2b\x3f\x2c\x2e\x2b\x3f\x5c\x2e\x74\x73\x0a', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(link)[0]
        #link = link.replace(rem,'')
        link = link.replace('.ts','.ts&Referer=%s&User-Agent=%s'%(urllib.quote_plus(refer_stream),urllib.quote_plus(wvmob_user)))
        py = os.path.join(home, "PlaylistTemp.m3u8")
        file = open(py, "w", encoding="utf-8")
        file.write(link)
        file.close()
        #return
        if six.PY3: return home + 'Playlist.m3u8',sub
        if six.PY2: return home + '\PlaylistTemp.m3u8',sub
    except:
        return '',''

def wvmob_req(url,refer,user):
    req = {
        'Host':urlparse(url).netloc,
        'user-agent':user,
        'accept':'*/*',
        'origin':refer,
        'x-requested-with':'\x63\x6f\x6d\x2e\x61\x70\x70\x2e\x77\x61\x74\x63\x68\x75\x67',
        'sec-fetch-site':'same-site',
        'sec-fetch-mode':'cors',
        'sec-fetch-dest':'empty',
        'referer':refer + '/',
        'accept-encoding':'gzip, deflate',
        'accept-language':'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7'
    }
    return req

def resolver1_episodes(url):
    try:
        link = ''
        params = ''
        if url.startswith('resolver1_episodes='):
            #xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 1: [COLOR gold]Habilitado para filmes apenas[/COLOR][/B]')
            #return 'stop',''
            link = url.split('resolver1_episodes=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x31\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x65\x70\x69\x73\x6f\x64\x65\x73\x3d\x25\x73\x27\x7d'%link
        else:
            link = url.split('resolver1_mv=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x31\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x6d\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Resolver 1 - Código: 404[/COLOR][/B]')
            return 'stop',''
        html = html.get('result')
        sub = ''
        if html == 'API Under Maintenance':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 1: [COLOR gold]API em manutenção[/COLOR][/B]')
            return 'stop',''
        if html == 'episode not found!':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 1: [COLOR gold]Episódio não encontrado![/COLOR][/B]')
            return 'stop',''
        stream = base64.b64decode(html.encode('utf-8')).decode('utf-8')
        if '#' in stream:
            stream,sub = stream.split('#')
            sub = sub + '\x7c\x55\x73\x65\x72\x2d\x41\x67\x65\x6e\x74\x3d\x25\x73'%useragent
        if not valide_v2(stream.split('|')[0]):
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 1: [COLOR gold]Conteúdo offline![/COLOR][/B]')
            return 'stop',''
        return stream,sub
    except:
        xbmcgui.Dialog().ok(
        'Aviso:',
        '[B]Não foi possível obter o link.'
        '[CR][COLOR gold]Resolver 1 - Código: 404[/COLOR]'
        '[CR][COLOR gray]Operadoras bloqueando?[CR]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]'
        )
        return 'stop', ''

def resolver2_episodes(url):
    try:
        #xbmcgui.Dialog().ok('Aviso:', '[B]Servidor em manutenção.[CR][COLOR gold]Não há previsão para retorno dessa opção.[/COLOR][/B]')
        #return 'stop'
        link = ''
        params = ''
        if url.startswith('resolver2_episodes='):
            link = url.split('resolver2_episodes=')[1]
            # Se já for um link http direto antigo (retrocompatibilidade)
            if link.startswith('http'):
                if not valide_v2(link):
                    xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 2: [COLOR gold]Conteúdo offline![/COLOR][/B]')
                    return 'stop'
                return '%s|User-Agent=%s' % (link, useragent)
            
            params = json.dumps({'resolver': 2, 'request': 'episodes=%s' % link})
        else:
            link = url.split('resolver2_mv=')[1]
            params = json.dumps({'resolver': 2, 'request': 'mvshows=%s' % link})

        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Resolver 2 - Código: 404[/COLOR][/B]')
            return 'stop'
        
        result = html.get('result')
        if result == 'API Under Maintenance':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 2: [COLOR gold]API em manutenção[/COLOR][/B]')
            return 'stop'
        if result == 'episode not found!':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 2: [COLOR gold]Episódio não encontrado![/COLOR][/B]')
            return 'stop'
        
        stream = base64.b64decode(result.encode('utf-8')).decode('utf-8')
        if not valide_v2(stream.split('|')[0]):
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 2: [COLOR gold]Conteúdo offline![/COLOR][/B]')
            return 'stop'
        return stream

    except Exception:
        xbmcgui.Dialog().ok(
            'Aviso:',
            '[B]Não foi possível obter o link.'
            '[CR][COLOR gold]Resolver 2 - Código: 404[/COLOR]'
            '[CR][COLOR gray]Operadoras bloqueando?[CR]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]'
        )
        return 'stop'

def resolver3_episodes(url):
    try:
        link = ''
        params = ''
        if url.startswith('resolver3_episodes='):
            link = url.split('resolver3_episodes=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x33\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x65\x70\x69\x73\x6f\x64\x65\x73\x3d\x25\x73\x27\x7d'%link
        else:
            link = url.split('resolver3_mv=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x33\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x6d\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Resolver 3 - Código: 404[/COLOR][/B]')
            return 'stop'
        html = html.get('result')
        if html == 'API Under Maintenance':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 3: [COLOR gold]API em manutenção[/COLOR][/B]')
            return 'stop'
        if html == 'episode not found!':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 3: [COLOR gold]Episódio não encontrado![/COLOR][/B]')
            return 'stop'
        stream = base64.b64decode(html.encode('utf-8')).decode('utf-8')
        if not valide_v2(stream, get_mode=True):
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 3: [COLOR gold]Conteúdo offline![/COLOR][/B]')
            return 'stop'
        return stream
    except:
        xbmcgui.Dialog().ok(
        'Aviso:',
        '[B]Não foi possível obter o link.'
        '[CR][COLOR gold]Resolver 3 - Código: 404[/COLOR]'
        '[CR][COLOR gray]Operadoras bloqueando?[CR]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]'
        )
        return 'stop'

def resolver4_episodes(url):
    try:
        link = ''
        params = ''
        if url.startswith('resolver4_episodes='):
            link = url.split('resolver4_episodes=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x34\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x65\x70\x69\x73\x6f\x64\x65\x73\x3d\x25\x73\x27\x7d'%link
        else:
            link = url.split('resolver4_mv=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x34\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x6d\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Resolver 4 - Código: 404[/COLOR][/B]')
            return 'stop'
        html = html.get('result')
        if html == 'API Under Maintenance':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 4: [COLOR gold]API em manutenção[/COLOR][/B]')
            return 'stop'
        if html == 'episode not found!':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 4: [COLOR gold]Episódio não encontrado![/COLOR][/B]')
            return 'stop'
        html = base64.b64decode(html.encode('utf-8')).decode('utf-8')
        res,useragent = html.split('|')
        if '\x3c\x70\x3e\x56\x69\x64\x65\x6f\x20\x6e\x6f\x74\x20\x66\x6f\x75\x6e\x64\x2e\x3c\x2f\x70\x3e' in res:
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 4: [COLOR gold]Episódio não encontrado![/COLOR][/B]')
            return 'stop'
        host = urlparse(res).netloc
        referer = res
        headers = {
            'Sec-Fetch-Dest':'iframe',
            'Sec-Fetch-Mode':'navigate',
            'Sec-Fetch-Site':'cross-site',
            'Sec-Fetch-Storage-Access': 'active',
            'Sec-GPC':'1'
        }
        res = getMovieData(res, referer='\x68\x74\x74\x70\x73\x3a\x2f\x2f\x72\x65\x6e\x6f\x76\x61\x74\x65\x63\x70\x6c\x75\x73\x2e\x63\x6f\x6d\x2f', append_headers=headers)
        # Regex para capturar o atributo src dentro da tag iframe
        pattern = '\x3c\x69\x66\x72\x61\x6d\x65\x5b\x5e\x3e\x5d\x2b\x73\x72\x63\x3d\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22'
        match = re.search(pattern, res)
        if match:
            player = match.group(1)
            headers.update({
                'Sec-Fetch-Site':'same-origin',
                'Sec-Fetch-Storage-Access': 'none'
            })
            headers.pop('Sec-GPC')
            response = getMovieData(player, referer=referer, append_headers=headers)
            # Regex para capturar URLs que terminam em .m3u8
            pattern = '\x68\x74\x74\x70\x73\x3f\x3a\x2f\x2f\x5b\x5e\x5c\x73\x22\x5d\x2b\x5c\x2e\x28\x3f\x3a\x6d\x33\x75\x38\x7c\x6d\x70\x34\x29\x5b\x5e\x5c\x73\x22\x5d\x2a'
            matches = re.findall(pattern, response)
            for url in matches:
                url = url.replace(r"\u0026", "&").replace('\\', '')
                refer = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x73\x75\x70\x65\x72\x65\x6d\x62\x65\x64\x73\x2e\x63\x6f\x6d'
                if not valide_v2(url, referer=refer + '/', origin=refer, get_mode=True):
                    xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 4: [COLOR gold]Conteúdo offline![/COLOR][/B]')
                    return 'stop'
                return '{}|User-Agent={}&Referer={}&Origin={}'.format(url, useragent, refer + '/', refer)
        if '\x3c\x70\x3e\x56\x69\x64\x65\x6f\x20\x6e\x6f\x74\x20\x66\x6f\x75\x6e\x64\x2e\x3c\x2f\x70\x3e' in res or 'Vídeo não encontrado' in res or 'Página não encontrada' in res:
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 4: [COLOR gold]Episódio não encontrado![/COLOR][/B]')
            return 'stop'
        res = helpers.get_packed_data(res).replace("'",'"')
        data = re.findall('\x46\x69\x72\x65\x50\x6c\x61\x79\x65\x72\x5c\x28\x22\x28\x2e\x2a\x3f\x29\x22',res)[0]
        params = {'\x68\x61\x73\x68':data,'\x72':''}
        res = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x25\x73\x2f\x70\x6c\x61\x79\x65\x72\x2f\x69\x6e\x64\x65\x78\x2e\x70\x68\x70\x3f\x64\x61\x74\x61\x3d\x25\x73\x26\x64\x6f\x3d\x67\x65\x74\x56\x69\x64\x65\x6f'%(host,data), origin='https://%s'%host, referer='https://%s'%host, post=params, replace_headers={'X-Requested-With':'XMLHttpRequest'}).replace("'",'"')
        stream = json.loads(res).get('\x73\x65\x63\x75\x72\x65\x64\x4c\x69\x6e\x6b')
        if not valide_v2(stream):
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 4: [COLOR gold]Conteúdo offline![/COLOR][/B]')
            return 'stop'
        return stream
    except:
        xbmcgui.Dialog().ok(
        'Aviso:',
        '[B]Não foi possível obter o link.'
        '[CR][COLOR gold]Resolver 4 - Código: 404[/COLOR]'
        '[CR][COLOR gray]Operadoras bloqueando?[CR]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]'
        )
        return 'stop'

def resolver5_episodes(url):
    try:
        #xbmcgui.Dialog().ok('Aviso:', '[B]Servidor em manutenção.[CR][COLOR gold]Não há previsão para retorno dessa opção.[/COLOR][/B]')
        #return 'stop'
        link, params, stream, sub = '', '', '', ''
        if url.startswith('resolver5_episodes='):
            link = url.split('resolver5_episodes=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x35\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x65\x70\x69\x73\x6f\x64\x65\x73\x3d\x25\x73\x27\x7d'%link
        else:
            link = url.split('resolver5_mv=')[1]
            params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x35\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x6d\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Resolver 5 - Código: 404[/COLOR][/B]')
            return 'stop', sub
        html = html.get('result')
        if html == 'API Under Maintenance':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 5: [COLOR gold]API em manutenção[/COLOR][/B]')
            return 'stop', sub
        if html == 'episode not found!':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 5: [COLOR gold]Episódio não encontrado![/COLOR][/B]')
            return 'stop', sub
        json_str = base64.b64decode(html.encode('utf-8')).decode('utf-8')
        import ast
        try:
            json_dict = ast.literal_eval(json_str) if json_str else {}
        except:
            json_dict = {}
        urls = sorted(json_dict.values(), key=lambda v: ".mp4" not in v.lower())
        for url in urls:
            if 'blogger.com' in url and '?url=' in url:
                url = urllib.unquote(url.split('?url=')[1])
                url = resolvers.blogger(url)
                if len(urls) == 1 and not url == 'not found':
                    return url, ''
            if not '\x2e\x6d\x70\x34' in url:
                html = getMovieData(url)
                match_var = re.search('\x76\x61\x72\x5c\x73\x2b\x70\x6c\x61\x79\x65\x72\x6a\x73\x53\x75\x62\x74\x69\x74\x6c\x65\x5c\x73\x2a\x3d\x5c\x73\x2a\x22\x28\x5b\x5e\x22\x5d\x2b\x29\x22', html)
                if match_var:
                    subtitles_str = match_var.group(1)
                    subtitles = dict(re.findall('\x5c\x5b\x28\x2e\x2a\x3f\x29\x5c\x5d\x28\x68\x74\x74\x70\x73\x3f\x3a\x2f\x2f\x5b\x5e\x5c\x73\x2c\x5d\x2b\x29', subtitles_str))
                    sub = '{}|{}'.format(subtitles.get('Portuguese', ''), useragent)
                html = helpers.get_packed_data(html)
                key = re.compile('\x46\x69\x72\x65\x50\x6c\x61\x79\x65\x72\x5c\x28\x22\x28\x2e\x2a\x3f\x29\x22', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(html)
                hash_id = key[0] if key else ''
                if hash_id:
                    host_pase = urlparse(url)
                    host = '\x25\x73\x3a\x2f\x2f\x25\x73'%(host_pase.scheme, host_pase.netloc)
                    link = '\x25\x73\x2f\x70\x6c\x61\x79\x65\x72\x2f\x69\x6e\x64\x65\x78\x2e\x70\x68\x70\x3f\x64\x61\x74\x61\x3d\x25\x73\x26\x64\x6f\x3d\x67\x65\x74\x56\x69\x64\x65\x6f'%(host, hash_id)
                    payload = {'\x68\x61\x73\x68': hash_id, '\x72': ''}
                    headers = {
                        '\x58\x2d\x52\x65\x71\x75\x65\x73\x74\x65\x64\x2d\x57\x69\x74\x68': '\x58\x4d\x4c\x48\x74\x74\x70\x52\x65\x71\x75\x65\x73\x74',
                        '\x4f\x72\x69\x67\x69\x6e': host,
                        '\x53\x65\x63\x2d\x46\x65\x74\x63\x68\x2d\x53\x69\x74\x65': '\x73\x61\x6d\x65\x2d\x6f\x72\x69\x67\x69\x6e',
                        '\x53\x65\x63\x2d\x46\x65\x74\x63\x68\x2d\x4d\x6f\x64\x65': '\x63\x6f\x72\x73',
                        '\x53\x65\x63\x2d\x46\x65\x74\x63\x68\x2d\x44\x65\x73\x74': '\x65\x6d\x70\x74\x79',
                        '\x53\x65\x63\x2d\x46\x65\x74\x63\x68\x2d\x53\x74\x6f\x72\x61\x67\x65\x2d\x41\x63\x63\x65\x73\x73': '\x61\x63\x74\x69\x76\x65',
                        '\x55\x73\x65\x72\x2d\x41\x67\x65\x6e\x74': useragent
                    }
                    html = getMovieData(link, post=payload, append_headers=headers)
                    json_dict = json.loads(html)
                    links = [json_dict.get('\x76\x69\x64\x65\x6f\x53\x6f\x75\x72\x63\x65', ''), json_dict.get('\x73\x65\x63\x75\x72\x65\x64\x4c\x69\x6e\x6b', '')]
                    for source in links:
                        path = urlparse(source).path
                        if path.endswith('\x2e\x6d\x33\x75\x38'):
                            url = source
                        elif path.endswith('\x2e\x74\x78\x74'):
                            # Regex para encontrar os links e adicionar os cabeçalhos como query string
                            def set_ptbr_default_and_useragent(m3u8_text):
                                out = []
                                for l in m3u8_text.splitlines():
                                    if l.startswith("#EXT-X-MEDIA:") and "TYPE=AUDIO" in l:
                                        l = l.replace("DEFAULT=YES", "DEFAULT=NO")
                                        if "LANGUAGE=\"pt-BR\"" in l or ("LANGUAGE=\"por\"" in l and "pt-BR" not in m3u8_text):
                                            l = l.replace("DEFAULT=NO", "DEFAULT=YES")
                                        if "URI=\"" in l:
                                            url = l.split('URI="')[1].split('"')[0]
                                            l = l.replace(url, "{}?|User-Agent={}".format(url, string_encoder(useragent)))
                                    elif l.startswith("http"):
                                        l = "{}?|User-Agent={}".format(l, string_encoder(useragent))
                                    out.append(l)
                                return "\n".join(out)
                            def make_m3u(url):
                                try:
                                    res = getMovieData(url, replace_headers=headers)
                                    pattern = "\x23\x45\x58\x54\x2d\x58\x2d\x53\x54\x52\x45\x41\x4d\x2d\x49\x4e\x46\x2e\x2a\x5c\x6e\x28\x68\x74\x74\x70\x73\x3f\x3a\x2f\x2f\x5b\x5e\x5c\x73\x5d\x2b\x29"
                                    links = re.findall(pattern, res)
                                    res = set_ptbr_default_and_useragent(res)
                                    py = os.path.join(home, "Playlist.m3u8")
                                    file = open(py, "w", encoding="utf-8")
                                    file.write(res)
                                    file.close()
                                    return links[0]
                                except:
                                    pass
                                return None
                            json_base = make_m3u(source)
                            headers.pop('\x58\x2d\x52\x65\x71\x75\x65\x73\x74\x65\x64\x2d\x57\x69\x74\x68')
                            headers.pop('\x4f\x72\x69\x67\x69\x6e')
                            if valide_v2(json_base, replace_headers=headers):
                                if six.PY3: return home + 'Playlist.m3u8', sub
                                if six.PY2: return home + '\Playlist.m3u8', sub
            if valide_v2(url):
                stream = url
                break
        if not stream:
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 5: [COLOR gold]Conteúdo offline![/COLOR][/B]')
            return 'stop', ''
        return '%s|User-Agent=%s'%(stream, useragent), sub
    except:
        xbmcgui.Dialog().ok(
        'Aviso:',
        '[B]Não foi possível obter o link.'
        '[CR][COLOR gold]Resolver 3 - Código: 404[/COLOR]'
        '[CR][COLOR gray]Operadoras bloqueando?[CR]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]'
        )
        return 'stop', ''

def novelas_resolver(episode):
    try:
        def extrair_payload(html):
            dados = {}

            for campo in ("token", "issued", "admin_bypass"):
                regex = r'<input\b[^>]*\bname=["\']{0}["\'][^>]*\bvalue=["\']([^"\']*)["\']'.format(campo)

                match = re.search(regex, html, re.IGNORECASE)

                if match:
                    valor = match.group(1)

                    if campo in ("issued", "admin_bypass"):
                        valor = int(valor)

                    dados[campo] = valor
                else:
                    dados[campo] = None
            
            return dados
        def extrair_stream(html):
            """Procura por MP4_URL, manifestos HLS/DASH ou propriedades de players JS."""
            # 1. Padrão específico do nflixpainel (MP4_URL em JS)
            mp4_match = re.search(r'(?:const|var|let)\s+MP4_URL\s*=\s*["\']([^"\']+)["\']', html)
            if mp4_match:
                return mp4_match.group(1)
            
            # 2. Manifestos diretos m3u8 ou mpd
            m3u8_search = re.search(r'["\'](https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*)["\']', html)
            if m3u8_search:
                return m3u8_search.group(1)
            
            mpd_search = re.search(r'["\'](https?://[^\s"\'<>]+\.mpd[^\s"\'<>]*)["\']', html)
            if mpd_search:
                return mpd_search.group(1)
            
            # 3. Propriedades de players comuns
            source_match = re.search(r'(?:file|source|src|playbackUrl)\s*:\s*["\'](https?://[^"\']+)["\']', html)
            if source_match:
                return source_match.group(1)
            
            return None
        
        episode = episode.replace(r"video/", "liberar.php?slug=")
        
        # Headers iniciais obrigatórios para passar pela proteção
        headers = {
            "User-Agent": useragent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
            "Upgrade-Insecure-Requests": "1",
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none"
        }
        
        html = getMovieData(episode, append_headers=headers)
        
        headers["Origin"] = "https://{hostname}".format(hostname=urlparse(episode).netloc)
        headers["Referer"] = episode
        headers["Sec-Fetch-Site"] = "same-origin"
        headers["Sec-Fetch-Dest"] = "document"
        payload = extrair_payload(html)
        
        html = getMovieData(episode, append_headers=headers, post=payload)
        
        # 1. Tenta extrair a stream diretamente da página atual
        stream = extrair_stream(html)
        
        # 2. Se não encontrar direto, verifica se existe um iframe (fallback para outros servidores)
        if not stream:
            match_iframe = re.search(r'<iframe\s*[^>]*src=["\']([^"\']+)["\']', html, re.IGNORECASE)
            if match_iframe:
                iframe_url = match_iframe.group(1)
                parsed_iframe = urlparse(iframe_url)
                iframe_hostname = "{}://{}".format(parsed_stream.scheme, parsed_stream.netloc)
                
                headers["Referer"] = episode
                html_iframe = getMovieData(iframe_url, append_headers=headers)
                stream = extrair_stream(html_iframe)
        
        if not stream:
            return ''
        
        # Cabeçalhos necessários para o player do Kodi reproduzir a stream
        parsed_stream = urlparse(stream)
        stream_host = "{}://{}".format(parsed_stream.scheme, parsed_stream.netloc)
        
        play_headers = {
            "User-Agent": useragent,
            "Referer": "{}/".format(stream_host)
        }
        
        return stream + helpers.append_headers(play_headers)
        
    except Exception as e:
        xbmcgui.Dialog().ok(addon_name, "[B]Falha ao resolver ou indisponível no momento.[/B]")
        return ''

def askflix(episode):
    try:
        html = getMovieData(episode).replace("'",'"')
        if not re.findall('\x3c\x6c\x69\x2e\x2b\x3f\x64\x61\x74\x61\x2d\x74\x79\x70\x65\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x2e\x2b\x3f\x64\x61\x74\x61\x2d\x70\x6f\x73\x74\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x2e\x2b\x3f\x64\x61\x74\x61\x2d\x6e\x75\x6d\x65\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x2e\x2b\x3f\x22\x74\x69\x74\x6c\x65\x22\x3e\x28\x2e\x2b\x3f\x29\x3c',html,re.MULTILINE|re.DOTALL):
            html = custom_proxy(episode).replace("'",'"')
        if '<h1>Página não encontrada</h1>' in html:
            xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![/B]")
            return 'stop'
        players = re.compile('\x3c\x6c\x69\x2e\x2b\x3f\x64\x61\x74\x61\x2d\x74\x79\x70\x65\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x2e\x2b\x3f\x64\x61\x74\x61\x2d\x70\x6f\x73\x74\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x2e\x2b\x3f\x64\x61\x74\x61\x2d\x6e\x75\x6d\x65\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x2e\x2b\x3f\x22\x74\x69\x74\x6c\x65\x22\x3e\x28\x2e\x2b\x3f\x29\x3c',re.MULTILINE|re.DOTALL).findall(html)
        if not players:
            xbmcgui.Dialog().ok("Aviso:", "%s [B]não encontrado![CR][COLOR gold]Siga para o próximo capítulo.[/COLOR][/B]"%corrigir_texto(name, 'title'))
            return 'stop'
        data_type, data_post, data_nume, data_name = players[0]
        params = {'action': 'doo_player_ajax', 'post': data_post, 'nume': data_nume, 'type': data_type}
        html = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x77\x77\x77\x2e\x61\x73\x6b\x66\x6c\x69\x78\x2e\x63\x6c\x75\x62\x2f\x77\x70\x2d\x61\x64\x6d\x69\x6e\x2f\x61\x64\x6d\x69\x6e\x2d\x61\x6a\x61\x78\x2e\x70\x68\x70', post=params)
        if not '{' in html and not 'embed_url' in html:
            html = custom_proxy('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x77\x77\x77\x2e\x61\x73\x6b\x66\x6c\x69\x78\x2e\x63\x6c\x75\x62\x2f\x77\x70\x2d\x61\x64\x6d\x69\x6e\x2f\x61\x64\x6d\x69\x6e\x2d\x61\x6a\x61\x78\x2e\x70\x68\x70', post=params)
        player = json.loads(html).get('embed_url')
        html = getMovieData(player)
        if '<title>404 Página não encontrada</title>' in html:
            xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![/B]")
            return 'stop'
        data_id, data_hash = re.compile('\x64\x61\x74\x61\x2d\x69\x64\x3d\x22\x28\x2e\x2a\x3f\x29\x22\x2e\x2b\x3f\x64\x61\x74\x61\x2d\x68\x61\x73\x68\x3d\x22\x28\x2e\x2a\x3f\x29\x22', re.MULTILINE).findall(html)[0]
        params = {'action': 'getPlayer', 'data_id': data_id, 'data_hash': data_hash}
        host = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x25\x73'%urlparse(player).netloc
        html = getMovieData('%s/api'%host, player, host, post=params)
        if not '{' in html and not 'video_url' in html:
            #old '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x66\x73\x68\x64\x2e\x6c\x69\x6e\x6b\x2f\x61\x70\x69'
            html = custom_proxy('%s/api'%host, player, host, post=params)
        player_ = json.loads(html).get('data').get('video_url')
        html = getMovieData(player_, player)
        if not '\x44\x69\x76\x4c\x69\x6e\x6b\x43\x6f\x6e\x76\x65\x72\x74\x65\x72' in html and not re.findall('\x28\x65\x76\x61\x6c\x5c\x28\x2e\x2b\x3f\x29\x3c\x2f\x73\x63\x72\x69\x70\x74\x3e',html):
            html = custom_proxy(player_, player)
        if '\x44\x69\x76\x4c\x69\x6e\x6b\x43\x6f\x6e\x76\x65\x72\x74\x65\x72' in html:
            player__ = re.compile('\x44\x69\x76\x4c\x69\x6e\x6b\x43\x6f\x6e\x76\x65\x72\x74\x65\x72\x2e\x2b\x3f\x68\x72\x65\x66\x3d\x22\x28\x2e\x2a\x3f\x29\x22',re.DOTALL|re.MULTILINE).findall(html)[0]
            html = getMovieData(player__, player_)
            if '\x3c\x74\x69\x74\x6c\x65\x3e\x41\x63\x63\x6f\x75\x6e\x74\x20\x53\x75\x73\x70\x65\x6e\x64\x65\x64\x3c\x2f\x74\x69\x74\x6c\x65\x3e' in html:
                xbmcgui.Dialog().ok("Aviso:", "[B]Aguarde uma correção - use outra opção.[CR][COLOR gold]Link removido por direitos autorais.[/COLOR][/B]")
                return 'stop'
            #getplayer_redirects_1
            action_1,value = re.compile('\x61\x63\x74\x69\x6f\x6e\x3d\x22\x28\x2e\x2a\x3f\x29\x22\x2e\x2b\x3f\x76\x61\x6c\x75\x65\x3d\x22\x28\x2e\x2a\x3f\x29\x22',re.DOTALL|re.MULTILINE).findall(html)[0]
            html = getMovieData(action_1, action_1, post={'token': value})
            #getplayer_redirects_2
            action_2,value = re.compile('\x61\x63\x74\x69\x6f\x6e\x3d\x22\x28\x2e\x2a\x3f\x29\x22\x2e\x2b\x3f\x76\x61\x6c\x75\x65\x3d\x22\x28\x2e\x2a\x3f\x29\x22',re.DOTALL|re.MULTILINE).findall(html)[0]
            html,cookies = getMovieData(action_2, action_1, post={'token': value}, getcookies=True, use_cloudrequest=True)
            #getplayer_redirects_3
            action_3,value = re.compile('\x61\x63\x74\x69\x6f\x6e\x3d\x22\x28\x2e\x2a\x3f\x29\x22\x2e\x2b\x3f\x76\x61\x6c\x75\x65\x3d\x22\x28\x2e\x2a\x3f\x29\x22',re.DOTALL|re.MULTILINE).findall(html)[0]
            html = getMovieData(action_3, action_2, cookies=cookies, post={'token': value}, use_cloudrequest=True)
            ###
            player = re.compile('\x63\x6f\x6e\x74\x65\x75\x64\x6f\x22\x3e\x2e\x2b\x3f\x73\x72\x63\x3d\x22\x28\x2e\x2a\x3f\x29\x22',re.DOTALL|re.MULTILINE).findall(html)[0]
            html = getMovieData(player, action_3, cookies=cookies, use_cloudrequest=True)
        html = helpers.get_hunter_data(html)
        decoded = helpers.get_packed_data(html).replace("'",'"')
        player = re.compile('\x72\x65\x74\x75\x72\x6e\x22\x28\x2e\x2b\x3f\x29\x22',re.DOTALL|re.MULTILINE).findall(decoded)[0]
        html,cookies = getMovieData(player, getcookies=True, use_cloudrequest=True)
        if helpers.get_hunter_data(html):
            html = helpers.get_hunter_data(html)
        if helpers.get_packed_data(html):
            html = helpers.get_packed_data(html)
        html = html.replace("'",'"')
        if '\x3c\x70\x3e\x56\x69\x64\x65\x6f\x20\x6e\x6f\x74\x20\x66\x6f\x75\x6e\x64\x2e\x3c\x2f\x70\x3e' in html:
            xbmcgui.Dialog().ok("Aviso:", "%s [B]não encontrado![CR][COLOR gold]Siga para o próximo capítulo.[/COLOR][/B]"%corrigir_texto(name, 'title'))
            return 'stop'
        stream,server = '',''
        if re.findall('\x76\x69\x64\x65\x6f\x55\x72\x6c\x3a\x22\x28\x2e\x2a\x3f\x29\x22\x2c\x76\x69\x64\x65\x6f\x53\x65\x72\x76\x65\x72\x3a\x22\x28\x2e\x2a\x3f\x29\x22',html):
            stream,server = re.findall('\x76\x69\x64\x65\x6f\x55\x72\x6c\x3a\x22\x28\x2e\x2a\x3f\x29\x22\x2c\x76\x69\x64\x65\x6f\x53\x65\x72\x76\x65\x72\x3a\x22\x28\x2e\x2a\x3f\x29\x22',html)[0]
            stream = stream.replace('\/','/')
            host = urlparse(player).netloc
            return '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x25\x73\x25\x73\x3f\x73\x3d\x25\x73\x26\x64\x3d\x7c\x55\x73\x65\x72\x2d\x41\x67\x65\x6e\x74\x3d\x25\x73\x26\x52\x65\x66\x65\x72\x65\x72\x3d\x25\x73'%(host,stream,server,useragent,player)
        elif re.findall('\x22\x76\x69\x64\x65\x6f\x55\x72\x6c\x22\x3a\x22\x28\x2e\x2a\x3f\x29\x22\x2c\x22\x76\x69\x64\x65\x6f\x53\x65\x72\x76\x65\x72\x22\x3a\x22\x28\x2e\x2a\x3f\x29\x22',html):
            stream,server = re.findall('\x22\x76\x69\x64\x65\x6f\x55\x72\x6c\x22\x3a\x22\x28\x2e\x2a\x3f\x29\x22\x2c\x22\x76\x69\x64\x65\x6f\x53\x65\x72\x76\x65\x72\x22\x3a\x22\x28\x2e\x2a\x3f\x29\x22',html)[0]
            stream = stream.replace('\/','/')
            host = urlparse(player).netloc
            headers = {'Referer':player,'User-Agent':useragent}
            html = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x25\x73\x25\x73\x3f\x73\x3d\x31\x26\x64\x3d'%(host,stream),replace_headers=headers)
            link = re.compile('RESOLUTION=.*x(.*)\n(.*)',re.MULTILINE|re.IGNORECASE).findall(html)[0][1]
            html = getMovieData(link,replace_headers=headers)
            stream_m3u = re.sub(
                r'^(https?://[^\s]+)',
                lambda m: "http://127.0.0.1:55333/?url={}&Referer={}&User-Agent={}".format(
                    string_encoder(m.group(1)), string_encoder(player), string_encoder(useragent)
                ),
                html,
                flags=re.MULTILINE
            )
            py = os.path.join(home, "PlaylistTemp.m3u8")
            file = open(py, "w", encoding="utf-8")
            file.write(stream_m3u)
            file.close()
            if six.PY3: return home + 'PlaylistTemp.m3u8'
            if six.PY2: return home + '\PlaylistTemp.m3u8'
        elif re.findall('\x68\x6f\x73\x74\x4c\x69\x73\x74\x3a\x7b\x31\x3a\x5c\x5b\x22\x28\x2e\x2a\x3f\x29\x22\x5c\x5d\x2e\x2b\x3f\x76\x69\x64\x65\x6f\x55\x72\x6c\x3a\x22\x28\x2e\x2a\x3f\x29\x22',html):
            server,stream = re.findall('\x68\x6f\x73\x74\x4c\x69\x73\x74\x3a\x7b\x31\x3a\x5c\x5b\x22\x28\x2e\x2a\x3f\x29\x22\x5c\x5d\x2e\x2b\x3f\x76\x69\x64\x65\x6f\x55\x72\x6c\x3a\x22\x28\x2e\x2a\x3f\x29\x22',html)[0]
            host = urlparse(player).netloc
            headers = {'Referer':player,'User-Agent':useragent}
            html = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x25\x73\x25\x73\x3f\x73\x3d\x31\x26\x64\x3d'%(host,stream),replace_headers=headers)
            link = re.compile('RESOLUTION=.*x(.*)\n(.*)',re.MULTILINE|re.IGNORECASE).findall(html)[0][1]
            html = getMovieData(link,replace_headers=headers)
            stream_m3u = re.sub(
                r'^(https?://[^\s]+)',
                lambda m: "http://127.0.0.1:55333/?url={}&Referer={}&User-Agent={}".format(
                    string_encoder(m.group(1)), string_encoder(player), string_encoder(useragent)
                ),
                html,
                flags=re.MULTILINE
            )
            py = os.path.join(home, "PlaylistTemp.m3u8")
            file = open(py, "w", encoding="utf-8")
            file.write(stream_m3u)
            file.close()
            if six.PY3: return home + 'PlaylistTemp.m3u8'
            if six.PY2: return home + '\PlaylistTemp.m3u8'
        xbmcgui.Dialog().ok(addon_name, "[B]Falha ao resolver ou indisponível no momento.[/B]")
        return 'stop'
    except:
        return ''

def getIP():
    try:
        import ast
        checker = ['\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x70\x76\x34\x2e\x73\x65\x65\x69\x70\x2e\x6f\x72\x67\x2f\x6a\x73\x6f\x6e\x69\x70','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x70\x76\x34\x2e\x6a\x73\x6f\x6e\x69\x70\x2e\x63\x6f\x6d\x2f','\x68\x74\x74\x70\x3a\x2f\x2f\x61\x70\x69\x2e\x69\x70\x69\x66\x79\x2e\x6f\x72\x67\x2f\x3f\x66\x6f\x72\x6d\x61\x74\x3d\x6a\x73\x6f\x6e']
        for site in checker:
            my_ip = ast.literal_eval(getMovieData(site))
            if my_ip.get('ip'):
                return my_ip.get('ip')
        return ''
    except:
        return ''

def hub_resolver(channel):
    try:
        html = getMovieData(channel, cookies={'accessAgeDisclaimerPH': '2', 'accessAgeDisclaimerUK': '2'})
        if '\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x67\x65\x6f\x42\x6c\x6f\x63\x6b\x65\x64\x22\x3e' in html:
            return 'notavailable'
        if '\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x72\x65\x6d\x6f\x76\x65\x64\x22\x3e' in html or '\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x72\x65\x6d\x6f\x76\x65\x64\x56\x69\x64\x65\x6f\x43\x6f\x6e\x74\x65\x6e\x74\x22\x3e' in html:
            return 'removed'
        if '<title>Página não encontrada 404' in html:
            return 'notavailable'
        sources = []
        qvars = re.search(r'qualityItems_[^\[]+([^;]+)', html)
        if qvars:
            sources = json.loads(qvars.group(1))
            sources = [(src.get('text'), src.get('url')) for src in sources if src.get('url')]
        if not sources:
            sections = re.findall(r'(var\sra[a-z0-9]+=.+?);flash', html)
            for section in sections:
                pvars = re.findall(r'var\s(ra[a-z0-9]+)=([^;]+)', section)
                link = re.findall(r'var\smedia_\d+=([^;]+)', section)[0]
                link = re.sub(r"/\*.+?\*/", '', link)
                for key, value in pvars:
                    link = re.sub(key, value, link)
                link = link.replace('"', '').split('+')
                link = [i.strip() for i in link]
                link = ''.join(link)
                if 'urlset' not in link:
                    r = re.findall(r'(\d+p)', link, re.I)
                    if r:
                        sources.append((r[0], link))
        if not sources:
            fvars = re.search(r'flashvars_\d+\s*=\s*(.+?});\s', html)
            if fvars:
                sources = json.loads(fvars.group(1)).get('mediaDefinitions')
                sources = [(src.get('quality'), src.get('videoUrl')) for src in sources if
                           type(src.get('quality')) is not list and src.get('videoUrl')]
        if sources:
            return sources[0][1] + '|User-Agent=%s&Referer=%s'%(urllib.quote_plus(useragent), urllib.quote_plus(HUB_DOMAIN))
        return ''
    except:
        xbmcgui.Dialog().ok(addon_name, "[B]Falha ao resolver ou indisponível no momento.[/B]")
        return ''

def InstallPlugin():
    inputstreams = ['inputstream.ffmpegdirect', 'inputstream.adaptive']
    for inputstream in inputstreams:
        try:
            inputstream = translate('special://home/addons/%s'%inputstream)
            if os.path.exists(inputstream)==False:
                xbmc.executebuiltin('InstallAddon(%s)'%inputstream)
                xbmc.executebuiltin('SendClick(11)')
        except:
            pass

def check_player():
    try:
        player_file = '\x50\x48\x42\x73\x59\x58\x6c\x6c\x63\x6d\x4e\x76\x63\x6d\x56\x6d\x59\x57\x4e\x30\x62\x33\x4a\x35\x50\x67\x6f\x67\x49\x43\x41\x67\x50\x48\x42\x73\x59\x58\x6c\x6c\x63\x6e\x4d\x2b\x43\x69\x41\x67\x49\x43\x41\x67\x49\x43\x41\x67\x50\x48\x42\x73\x59\x58\x6c\x6c\x63\x69\x42\x75\x59\x57\x31\x6c\x50\x53\x4a\x4e\x57\x46\x42\x73\x59\x58\x6c\x6c\x63\x69\x49\x67\x59\x58\x56\x6b\x61\x57\x38\x39\x49\x6d\x5a\x68\x62\x48\x4e\x6c\x49\x69\x42\x30\x65\x58\x42\x6c\x50\x53\x4a\x46\x65\x48\x52\x6c\x63\x6d\x35\x68\x62\x46\x42\x73\x59\x58\x6c\x6c\x63\x69\x49\x67\x64\x6d\x6c\x6b\x5a\x57\x38\x39\x49\x6e\x52\x79\x64\x57\x55\x69\x50\x67\x6f\x67\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x38\x5a\x6d\x6c\x73\x5a\x57\x35\x68\x62\x57\x55\x2b\x63\x47\x78\x68\x65\x57\x56\x79\x58\x32\x6c\x6b\x50\x43\x39\x6d\x61\x57\x78\x6c\x62\x6d\x46\x74\x5a\x54\x34\x4b\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x67\x50\x47\x68\x70\x5a\x47\x56\x34\x59\x6d\x31\x6a\x50\x6e\x52\x79\x64\x57\x55\x38\x4c\x32\x68\x70\x5a\x47\x56\x34\x59\x6d\x31\x6a\x50\x67\x6f\x67\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x38\x63\x47\x78\x68\x65\x57\x4e\x76\x64\x57\x35\x30\x62\x57\x6c\x75\x61\x57\x31\x31\x62\x58\x52\x70\x62\x57\x55\x2b\x4d\x54\x49\x77\x50\x43\x39\x77\x62\x47\x46\x35\x59\x32\x39\x31\x62\x6e\x52\x74\x61\x57\x35\x70\x62\x58\x56\x74\x64\x47\x6c\x74\x5a\x54\x34\x4b\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x38\x4c\x33\x42\x73\x59\x58\x6c\x6c\x63\x6a\x34\x4b\x49\x43\x41\x67\x49\x44\x77\x76\x63\x47\x78\x68\x65\x57\x56\x79\x63\x7a\x34\x4b\x49\x43\x41\x67\x49\x44\x78\x79\x64\x57\x78\x6c\x63\x79\x42\x68\x59\x33\x52\x70\x62\x32\x34\x39\x49\x6e\x42\x79\x5a\x58\x42\x6c\x62\x6d\x51\x69\x50\x67\x6f\x67\x49\x43\x41\x67\x49\x43\x41\x67\x49\x44\x78\x79\x64\x57\x78\x6c\x49\x48\x42\x73\x59\x58\x6c\x6c\x63\x6a\x30\x69\x54\x56\x68\x51\x62\x47\x46\x35\x5a\x58\x49\x69\x49\x48\x42\x79\x62\x33\x52\x76\x59\x32\x39\x73\x63\x7a\x30\x69\x63\x32\x31\x69\x49\x69\x38\x2b\x43\x69\x41\x67\x49\x43\x41\x67\x49\x43\x41\x67\x50\x48\x4a\x31\x62\x47\x55\x67\x5a\x48\x5a\x6b\x61\x57\x31\x68\x5a\x32\x55\x39\x49\x6e\x52\x79\x64\x57\x55\x69\x49\x48\x42\x73\x59\x58\x6c\x6c\x63\x6a\x30\x69\x54\x56\x68\x51\x62\x47\x46\x35\x5a\x58\x49\x69\x4c\x7a\x34\x4b\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x38\x63\x6e\x56\x73\x5a\x53\x42\x77\x62\x47\x46\x35\x5a\x58\x49\x39\x49\x6b\x31\x59\x55\x47\x78\x68\x65\x57\x56\x79\x49\x69\x42\x77\x63\x6d\x39\x30\x62\x32\x4e\x76\x62\x48\x4d\x39\x49\x6e\x4a\x30\x62\x58\x41\x69\x4c\x7a\x34\x4b\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x38\x63\x6e\x56\x73\x5a\x53\x42\x77\x62\x47\x46\x35\x5a\x58\x49\x39\x49\x6b\x31\x59\x55\x47\x78\x68\x65\x57\x56\x79\x49\x69\x42\x77\x63\x6d\x39\x30\x62\x32\x4e\x76\x62\x48\x4d\x39\x49\x6e\x4a\x30\x63\x33\x41\x69\x4c\x7a\x34\x4b\x49\x43\x41\x67\x49\x43\x41\x67\x49\x43\x41\x38\x63\x6e\x56\x73\x5a\x53\x42\x77\x62\x47\x46\x35\x5a\x58\x49\x39\x49\x6b\x31\x59\x55\x47\x78\x68\x65\x57\x56\x79\x49\x69\x42\x77\x63\x6d\x39\x30\x62\x32\x4e\x76\x62\x48\x4d\x39\x49\x6e\x4e\x76\x63\x43\x49\x76\x50\x67\x6f\x67\x49\x43\x41\x67\x49\x43\x41\x67\x49\x44\x78\x79\x64\x57\x78\x6c\x49\x47\x6c\x75\x64\x47\x56\x79\x62\x6d\x56\x30\x63\x33\x52\x79\x5a\x57\x46\x74\x50\x53\x4a\x30\x63\x6e\x56\x6c\x49\x69\x42\x77\x62\x47\x46\x35\x5a\x58\x49\x39\x49\x6b\x31\x59\x55\x47\x78\x68\x65\x57\x56\x79\x49\x69\x38\x2b\x43\x69\x41\x67\x49\x43\x41\x67\x49\x43\x41\x67\x50\x48\x4a\x31\x62\x47\x55\x67\x63\x47\x78\x68\x65\x57\x56\x79\x50\x53\x4a\x4e\x57\x46\x42\x73\x59\x58\x6c\x6c\x63\x69\x49\x67\x64\x6d\x6c\x6b\x5a\x57\x38\x39\x49\x6e\x52\x79\x64\x57\x55\x69\x4c\x7a\x34\x4b\x49\x43\x41\x67\x49\x44\x77\x76\x63\x6e\x56\x73\x5a\x58\x4d\x2b\x43\x6a\x77\x76\x63\x47\x78\x68\x65\x57\x56\x79\x59\x32\x39\x79\x5a\x57\x5a\x68\x59\x33\x52\x76\x63\x6e\x6b\x2b'
        player_file = base64.b64decode(player_file).decode('utf-8')
        Path = translate('special://home/userdata')
        arquivo = os.path.join(Path, "playercorefactory.xml")
        exists = os.path.isfile(arquivo)
        if xbmc.getCondVisibility('system.platform.android'):
            if int(player_opt) == 0:
                try:
                    os.remove(arquivo)
                except:
                    pass
            elif int(player_opt) == 1:
                player_file = player_file.replace('player_id','com.mxtech.videoplayer.ad')
                if exists == False:
                    py = os.path.join(Path, "playercorefactory.xml")
                    file = open(py, "w", encoding="utf-8")
                    file.write(player_file)
                    file.close()
                else:
                    try:
                        with open(arquivo, encoding='utf-8') as f:
                            content = f.read()
                            if 'com.instantbits.cast.webvideo' in content:
                                py = os.path.join(Path, "playercorefactory.xml")
                                file = open(py, "w", encoding="utf-8")
                                file.write(player_file)
                                file.close()
                    except:
                        pass
            elif int(player_opt) == 2:
                player_file = player_file.replace('player_id','com.instantbits.cast.webvideo')
                if exists == False:
                    py = os.path.join(Path, "playercorefactory.xml")
                    file = open(py, "w", encoding="utf-8")
                    file.write(player_file)
                    file.close()
                else:
                    try:
                        with open(arquivo, encoding='utf-8') as f:
                            content = f.read()
                            if 'com.mxtech.videoplayer.ad' in content:
                                py = os.path.join(Path, "playercorefactory.xml")
                                file = open(py, "w", encoding="utf-8")
                                file.write(player_file)
                                file.close()
                    except:
                        pass
        else:
            try:
                os.remove(arquivo)
            except:
                pass
    except:
        pass

def convert_to_m3u8(url):
    def basename(p):
        """Returns the final component of a pathname"""
        i = p.rfind("/") + 1
        return p[i:]
    if "|" in url:
        url = url.split("|")[0]
    elif "%7C" in url:
        url = url.split("%7C")[0]
    if (
        not ".m3u8" in url
        and not "/hl" in url
        and int(url.count("/")) > 4
        and not ".mp4" in url
        and not ".avi" in url
    ):
        parsed_url = urlparse(url)
        try:
            host_part1 = "%s://%s" % (parsed_url.scheme, parsed_url.netloc)
            host_part2 = url.split(host_part1)[1]
            url = host_part1 + "/live" + host_part2
            file = basename(url)
            if ".ts" in file:
                file_new = file.replace(".ts", ".m3u8")
                url = url.replace(file, file_new)
            else:
                url = url + ".m3u8"
        except:
            pass
    return url

def Check_M3U8(url,headers,proxy):
    for i in range(3):
        try:
            s = create_retry_session()
            r = s.get(url, headers=headers, allow_redirects=False, timeout=TIMEOUT_DEFAULT)
            url_proxy = r.headers['Location']
            if not '.m3u8' in url_proxy and not '/auth/' in url_proxy:
                return convert_to_m3u8(url_proxy)
        except:
            pass
    return ''

def M3U8_Verify(host,proxy,accounts):
    try:
        host = "%s://%s" % (urlparse(host).scheme, urlparse(host).netloc)
        link_params = '%s/player_api.php?username=%s&password=%s&type=m3u&output=m3u8'
        errors = ['"auth":0','user expire','<title>404 Not Found</title>','<h1>500 Internal Server Error</h1>', 'Line is invalid', '<title>Forbidden</title>']
        for account in accounts:
            url = link_params%(host,account.split('/')[0],account.split('/')[1])
            response = getMovieData(url, replace_headers={'User-Agent': 'XC-IPTV'})
            if response and not any(x in response for x in errors):
                return account
        return ''
    except Exception as e:
        return accounts[0]

def formatar_device_id(device_id):
    """
    Garante que o deviceId esteja no formato UUID padrão (8-4-4-4-12).
    Exemplo: 443197838c704536a9becc7de27ba2f5 -> 44319783-8c70-4536-a9be-cc7de27ba2f5
    """
    if "-" in device_id:
        return device_id
    if len(device_id) == 32:
        return "%s-%s-%s-%s-%s" % (
            device_id[0:8],
            device_id[8:12],
            device_id[12:16],
            device_id[16:20],
            device_id[20:]
        )
    raise ValueError("deviceId inválido, deve ter 32 caracteres ou estar no formato UUID.")

def criar_sessao_pluto(channel_url):
    """
    Cria uma sessão na API e retorna o link do canal com o JWT incluído.
    """
    # Extrair channelID
    path_parts = urlparse(channel_url).path.split("/")
    try:
        channel_id = path_parts[path_parts.index("channel") + 1]
    except (ValueError, IndexError):
        raise ValueError("URL inválida, não foi possível extrair channelID.")

    # Extrair deviceId
    query_params = parse_qs(urlparse(channel_url).query)
    device_id_raw = query_params.get("deviceId", [None])[0]
    if not device_id_raw:
        raise ValueError("URL inválida, não contém deviceId.")
    device_id = formatar_device_id(device_id_raw)

    # Datas com milissegundos (compatível com Python 2 e 3)
    agora = datetime.utcnow()
    last_app_launch_date = agora - timedelta(seconds=12)
    def isoformat_ms(dt):
        return dt.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    last_app_launch_date = isoformat_ms(last_app_launch_date)
    client_time = isoformat_ms(agora)

    # URL base da API
    base_url = "https://boot.pluto.tv/v4/start"

    # Parâmetros da requisição
    params = {
        "appName": "web",
        "appVersion": "9.21.0-bf9f5b4369933742859f3b2581c935110922f642",
        "deviceVersion": "148.0.0",
        "deviceModel": "web",
        "deviceMake": "edge-chromium",
        "deviceType": "web",
        "clientID": device_id,
        "clientModelNumber": "1.0.0",
        "channelID": channel_id,
        "serverSideAds": "false",
        "drmCapabilities": "widevine:L3",
        "blockingMode": "",
        "notificationVersion": "1",
        "appLaunchCount": "5",
        "lastAppLaunchDate": last_app_launch_date,
        "clientTime": client_time
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Referer": "https://pluto.tv/",
        "Origin": "https://pluto.tv"
    }

    # Fazer requisição
    response = requests.get(base_url, params=params, headers=headers)
    data = response.json()

    session_token = data.get("sessionToken")
    if not session_token:
        raise ValueError("Não foi possível obter sessionToken da resposta da API.")

    # Montar link final
    if "?" in channel_url:
        novo_link = "%s&jwt=%s&masterJWTPassthrough=true" % (channel_url, session_token)
    else:
        novo_link = "%s?jwt=%s&masterJWTPassthrough=true" % (channel_url, session_token)

    return 'inputstream_adaptive={}'.format(novo_link + helpers.append_headers(headers))

def player_normal(name, url, iconimage, description):
    CheckUpdate()
    CheckPlugin()
    check_player()
    hls = ''
    sub = ''
    sub_off = ''
    notffmpeg = ''
    playtemp1 = ''
    playtemp2 = ''
    channel_mode = False
    is_livechannel = False
    channel_proxy = ''
    global ffmpeg_opt
    if six.PY3: playtemp1 = home + 'Playlist.m3u8'
    if six.PY3: playtemp2 = home + 'PlaylistTemp.m3u8'
    if six.PY2: playtemp1 = home + '\Playlist.m3u8'
    if six.PY2: playtemp2 = home + '\PlaylistTemp.m3u8'
    if '$$lsname=' in url:
        url = url.split('$$lsname=')[0]
    if 'ffmpeg_off' in url:
        ffmpeg_input = 'true'
        url = url.replace('?ffmpeg_off','')
    else:
        ffmpeg_input = 'false'
    if url.startswith('#movies_list='): #MOVIES
        url = url.split('#movies_list=')[1].split('|')
        total = len(url) + 1
        players = ['[B]SERVIDOR %s[/B]'%play for play in range(1,total)]
        dialog = xbmcgui.Dialog()
        index = dialog.select('ESCOLHA O SERVIDOR', players)
        if index >= 0:
            url = url[index]
        else:
            url = 'stop'
    error = url
    if watch_later_checker():
        url = localizar_water_later(url)
    if url.startswith('plutotv='):
        url = criar_sessao_pluto(url.split('plutotv=')[1])
    elif url.startswith('movie2='):
        url = overflix_resolver(url)
        if url.endswith('/e/'):
            xbmcgui.Dialog().ok('Aviso:', '[B]Servidor indisponível - [COLOR gold]Escolha outro servidor.[/COLOR][/B]')
            url = 'stop'
        if url == 'stop':
            exit()
        if url:
            error = 'urlresolver=' + error
            url = resolvers.detect(url)
            if url == 'not found':
                xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![CR][COLOR gold]Pode ter sido removido por direitos autorais.[/COLOR][/B]")
            if not url:
                xbmcgui.Dialog().ok('Aviso:', '[B]Verifique se há bloqueios em sua conexão.[CR][COLOR gold]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]')
        ffmpeg_opt = 'true'
        ffmpeg_input = 'true'
        notffmpeg = 'false'
    elif url.startswith('serie3='):
        url = overflix_resolver(url)
        if url == 'stop':
            exit()
        if url:
            error = 'urlresolver=' + error
            url = resolvers.detect(url)
            if url == 'not found':
                xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![CR][COLOR gold]Pode ter sido removido por direitos autorais.[/COLOR][/B]")
            if not url:
                xbmcgui.Dialog().ok('Aviso:', '[B]Verifique se há bloqueios em sua conexão.[CR][COLOR gold]Use DNS ou o APP 1.1.1.1 + WARP da Playstore.[/COLOR][/B]')
        ffmpeg_opt = 'true'
        ffmpeg_input = 'true'
        notffmpeg = 'false'
    elif '\x77\x61\x74\x63\x68\x75\x67\x2e\x77\x61\x74\x63\x68' in url:
        url,sub = wvmob_resolver(url)
        if sub:
            sub = urllib.unquote(sub)
            sub_off = 'true'
        hls = 'run'
    elif url.startswith('bunnycdn_episodes=') or url.startswith('bunnycdn_mv='):
        url = bunnycdn_resolver(url)
    elif url.startswith('resolver1_episodes=') or url.startswith('resolver1_mv='):
        url,sub = resolver1_episodes(url)
        ffmpeg_opt = 'true'
        ffmpeg_input = 'true'
        notffmpeg = 'false'
    elif url.startswith('resolver2_episodes=') or url.startswith('resolver2_mv='):
        url = resolver2_episodes(url)
        if ".mp4" in url:
            channel_mode = True
        notffmpeg = 'true'
    elif url.startswith('resolver3_episodes=') or url.startswith('resolver3_mv='):
        url = resolver3_episodes(url)
        if ".mp4" in url:
            channel_mode = True
        notffmpeg = 'true'
    elif url.startswith('resolver4_episodes=') or url.startswith('resolver4_mv='):
        url = resolver4_episodes(url)
        if ".mp4" in url:
            channel_mode = True
        notffmpeg = 'true'
    elif url.startswith('resolver5_episodes=') or url.startswith('resolver5_mv='):
        url, sub = resolver5_episodes(url)
        if ".mp4" in url:
            channel_mode = True
        notffmpeg = 'true'
    elif url.startswith('chresolver1='):
        if '#' in url:
            link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x63\x68\x61\x6e\x6e\x65\x6c\x73\x2e\x78\x6d\x6c'
            html = getMovieData(link)
            find_id = url.split('#')[1]
            find_hostname = re.findall('\x3c\x68\x6f\x73\x74\x6e\x61\x6d\x65\x5f\x25\x73\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x68\x6f\x73\x74\x6e\x61\x6d\x65\x5f\x25\x73\x3e'%(find_id,find_id), html)
            find_users = re.findall('\x3c\x75\x73\x65\x72\x73\x5f\x25\x73\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x75\x73\x65\x72\x73\x5f\x25\x73\x3e'%(find_id,find_id), html)
            host,accounts='',[]
            if find_hostname and find_users:
                host = base64.b64decode(find_hostname[0]).decode('utf-8')
                accounts = base64.b64decode(find_users[0]).decode('utf-8').split('|')
            dialog = xbmcgui.Dialog()
            channel_proxy = False
            accounts = M3U8_Verify(host,channel_proxy,accounts)
            if accounts:
                channel = url.split('chresolver1=')[1].split('#')[0]
                url = host%(accounts,channel)
                #if not valide_v2(url,custom_useragent='XC-IPTV',get_mode=True):
                #    url = 'stop'
                #    xbmcgui.Dialog().ok('Aviso: Verificação falhou!', '[B]O acesso pode estar sendo bloqueado pela sua internet.[CR][COLOR gold]Use DNS ou o APP 1.1.1.1 + WARP da Playstore[/COLOR][CR][COLOR grey]Fazemos verificações diárias nos canais para garantir o funcionamento.[/COLOR][/B]')
                #else:
                channel_mode = True
                is_livechannel = True
                if url and not '|' in url:
                    url = '\x25\x73\x7c\x55\x73\x65\x72\x2d\x41\x67\x65\x6e\x74\x3d\x58\x43\x2d\x49\x50\x54\x56'%url
            else:
                url = 'stop'
                xbmcplugin.endOfDirectory(int(sys.argv[1]), succeeded=False, updateListing=False, cacheToDisc=False)
        else:
            channel_mode = True
            is_livechannel = True
            url = '\x68\x74\x74\x70\x3a\x2f\x2f\x73\x2e\x61\x70\x6b\x77\x75\x76\x2e\x78\x79\x7a\x2f\x6c\x69\x76\x65\x2f\x64\x65\x6d\x6f\x70\x61\x64\x65\x78\x63\x68\x61\x6e\x67\x65\x2f\x64\x65\x6d\x6f\x70\x61\x64\x2f\x25\x73\x2e\x6d\x33\x75\x38\x7c\x55\x73\x65\x72\x2d\x41\x67\x65\x6e\x74\x3d\x44\x61\x6c\x76\x69\x6b\x2f\x32\x2e\x31\x2e\x30\x20\x28\x4c\x69\x6e\x75\x78\x3b\x20\x55\x3b\x20\x41\x6e\x64\x72\x6f\x69\x64\x20\x39\x3b\x20\x53\x4d\x2d\x53\x39\x30\x38\x45\x20\x42\x75\x69\x6c\x64\x2f\x54\x50\x31\x41\x2e\x32\x32\x30\x36\x32\x34\x2e\x30\x31\x34\x29'%url.split('chresolver1=')[1]
    elif url.startswith('onedrive='):
        url = url.split('onedrive=')[1]
        notffmpeg = 'true'
    elif url.startswith('novelas_play='): #NOVELAS
        url = novelas_resolver(url.replace('novelas_play=',''))
        ffmpeg_input = 'true'
        notffmpeg = 'true'
    elif '\x77\x77\x77\x2e\x61\x73\x6b\x66\x6c\x69\x78' in url:
        url = askflix(url)
        if 'PlaylistTemp.m3u8' in url:
            hls = 'run'
        notffmpeg = 'true'
    elif url.startswith('doramas_resolver1='):
        url,sub = doramas_resolver1(url)
        padrao = '\x28\x73\x65\x63\x76\x69\x64\x65\x6f\x5c\x64\x2a\x5c\x2e\x6f\x6e\x6c\x69\x6e\x65\x2e\x2a\x67\x65\x74\x5f\x66\x69\x6c\x65\x2e\x2a\x5c\x2e\x6d\x70\x34\x7c\x76\x69\x64\x65\x6f\x2e\x2a\x5c\x2e\x6d\x70\x34\x2e\x2a\x53\x69\x67\x6e\x65\x64\x48\x65\x61\x64\x65\x72\x73\x29'
        if re.search(padrao, url):
            channel_mode = True
        if 'Playlist.m3u8' in url:
            hls = 'run'
        if url == 'not found':
            xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![CR][COLOR gold]Pode ter sido removido por direitos autorais.[/COLOR][/B]")
        notffmpeg = 'true'
    elif '\x61\x6e\x69\x6d\x65\x73\x6f\x6e\x6c\x69\x6e\x65\x63\x63\x2e\x74\x6f' in url:
        url = animes3_resolver(url)
        if '- error code' in url:
            error = url
            url = ''
        notffmpeg = 'true'
    elif 'pornhub' in url: #PORNHUB
        url = hub_resolver(url)
        if url == 'notavailable':
            xbmcgui.Dialog().ok("Aviso:", "[B]Este vídeo não está mais disponível.[/B]")
        if url == 'removed':
            xbmcgui.Dialog().ok("Aviso:", "[B]Este vídeo foi deletado.[/B]")
        ffmpeg_opt = 'true'
        ffmpeg_input = 'true'
        notffmpeg = 'false'
    elif url.startswith('plus_channel='):
        url = plus_channels(url)
        if url == 'stop':
            exit()
        channel_mode = True
        is_livechannel = True
    elif url == 'here' and 'CANAIS ABERTOS' in name or 'CANAIS ABERTOS' in name or 'DOCUMENTÁRIOS' in name or 'ESPORTES' in name or 'FILMES & SÉRIES' in name or 'INFATIL' in name or 'MÚSICAS & VARIEDADES' in name or 'NOTÍCIAS' in name:
        if epgEnabled == "true":
            notify('[B]Atualizando o EPG...[/B]', 1000)
            xbmc.executebuiltin("Container.Refresh")
    # Ativar Repetir
    if is_livechannel:
        xbmc.executebuiltin('PlayerControl(RepeatOne)')
    elif not is_livechannel:
        xbmc.executebuiltin('PlayerControl(RepeatOff)')
    # Verificar
    custom_error_log = ['\x23\x6d\x6f\x76\x69\x65\x73\x5f\x6c\x69\x73\x74\x3d','\x6d\x6f\x76\x69\x65\x32\x3d','\x6d\x6f\x76\x69\x65\x63\x64\x6e\x3d','\x73\x65\x72\x69\x65\x3d','\x73\x65\x72\x69\x65\x63\x64\x6e\x3d', '\x75\x72\x6c\x72\x65\x73\x6f\x6c\x76\x65\x72\x3d']
    if not url:
        if not any(error.startswith(x) for x in custom_error_log):
            SendErrorLog(error)
        exit()
    if url == 'stop' or url == 'not found':
        xbmcplugin.endOfDirectory(int(sys.argv[1]), succeeded=False, updateListing=False, cacheToDisc=False)
    li = xbmcgui.ListItem(name, path=url)
    li.setArt({'fanart': fanart, 'thumb': iconimage, 'icon': "DefaultFolder.png"})
    li.setProperty('http-reconnect','true')
    li.setProperty('ForceResolvePlugin', 'true')
    if int(xbmc.getInfoLabel('System.BuildVersion').split(".")[0]) > 19:
        info = li.getVideoInfoTag()
        info.setTitle(name)
        info.setMediaType('video')
        info.setPlot(description)
    else:
        li.setInfo(type="Video", infoLabels={"Title": name, 'mediatype': 'video', "Plot": description})
    playlist = xbmc.PlayList(xbmc.PLAYLIST_VIDEO)
    if channel_mode:
        host = urlparse(url.split('|')[0]).netloc
        if ':' in host and any(c.isalpha() for c in host):
            host_check = ''
            if '|' in url:
                host_check = url.split('|')[0]
            elif '%7C' in url:
                host_check = url.split('%7C')[0]
            req = get_headers(url)
            checker = Check_M3U8(host_check,req,channel_proxy)
            if checker:
                url = checker
            #elif channel_proxy:
            #    if url.startswith('http://'):
            #        url += '&Proxy=%s&Proxy_Host=%s'%(channel_proxy,'http://%s'%host)
            #    else:
            #        url += '&Proxy=%s&Proxy_Host=%s'%(channel_proxy,'https://%s'%host)
        import codec
        url = codec.URL_PROXY + string_encoder(url)
        li.setPath(url)
        codec.code().init()
        xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, li)
    elif url.startswith('inputstream_adaptive='):
        url = url.split('inputstream_adaptive=')[1]
        li = xbmcgui.ListItem(name, path=url)
        li.setArt({'fanart': fanart, 'thumb': iconimage, 'icon': "DefaultFolder.png"})
        li.setProperty('http-reconnect','true')
        li.setProperty('ForceResolvePlugin', 'true')
        li.setProperty('inputstream', 'inputstream.adaptive')
        li.setProperty("inputstream.adaptive.manifest_type", "hls")
        if '|' in url:
            li.setProperty("inputstream.adaptive.manifest_headers", urllib.unquote_plus(url.split('|')[1]))
        li.setProperty('inputstream.adaptive.manifest_update_parameter', 'full')
        li.setProperty('inputstream.adaptive.is_realtime_stream', 'true')
        li.setProperty('inputstream.adaptive.original_audio_language', 'pt')
        xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, li)
    elif (not url == '') and (not url == None) and (not '.mp4' in url) and (not playtemp1 == url) and (not playtemp2 == url) and (notffmpeg == ''):
        if ffmpeg_opt == "false" and ffmpeg_input == "false":
            li.setContentLookup(True)
            #li.setMimeType('application/vnd.apple.mpegurl')
            li.setProperty('inputstream', 'inputstream.ffmpegdirect')
            li.setProperty('inputstream.ffmpegdirect.stream_mode', 'catchup')
            li.setProperty('inputstream.ffmpegdirect.is_realtime_stream', 'true')
            li.setProperty('inputstream.ffmpegdirect.is_catchup_stream', 'catchup')
            li.setProperty('inputstream.ffmpegdirect.catchup_granularity', '60')
            li.setProperty('inputstream.ffmpegdirect.catchup_terminates', 'true')            
            #li.setProperty('inputstream.ffmpegdirect.open_mode', 'ffmpeg')
            #li.setProperty('inputstream.ffmpegdirect.manifest_type','hls')           
            li.setProperty('inputstream.ffmpegdirect.default_url',url)
            li.setProperty('inputstream.ffmpegdirect.catchup_url_format_string',url)
            li.setProperty('inputstream.ffmpegdirect.programme_start_time','1')
            li.setProperty('inputstream.ffmpegdirect.programme_end_time','19')
            li.setProperty('inputstream.ffmpegdirect.catchup_buffer_start_time','1')
            li.setProperty('inputstream.ffmpegdirect.catchup_buffer_offset','1') 
            li.setProperty('inputstream.ffmpegdirect.default_programme_duration','19')
            xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, li)
        else:
            if sub_off:
                li.setSubtitles([sub.replace('\x2f\x70\x74\x2f','\x2f\x66\x6f\x72\x63\x65\x64\x2f'),sub])
            elif sub:
                li.setSubtitles([sub])
            xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, li)
    elif not url == '' and not url == None:
        if ffmpeg_opt == "false" and ffmpeg_input == "false":
            li.setProperty('inputstream', 'inputstream.ffmpegdirect')
            li.setProperty('inputstream.ffmpegdirect.open_mode', 'ffmpeg')
            if sub_off:
                li.setSubtitles([sub.replace('\x2f\x70\x74\x2f','\x2f\x66\x6f\x72\x63\x65\x64\x2f'),sub])
            elif sub:
                li.setSubtitles([sub])
            xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, li)
        else:
            if sub_off:
                li.setSubtitles([sub.replace('\x2f\x70\x74\x2f','\x2f\x66\x6f\x72\x63\x65\x64\x2f'),sub])
            elif sub:
                li.setSubtitles([sub])
            xbmcplugin.setResolvedUrl(int(sys.argv[1]), True, li)
    else:
        xbmcplugin.endOfDirectory(int(sys.argv[1]), succeeded=False, updateListing=False, cacheToDisc=False)
    if hls == 'run':
        try:
            start_hls()
        except:
            pass

def updateEPG():
    try:
        arquivo = os.path.join(profile, "epg.db")
        exists = os.path.isfile(arquivo)
        uversao = proxied_update('4664b973aba74f1bfef7f2f92c2acbbb/raw/version_epg.txt')
        uversao = re.compile('[a-zA-Z\.\d]+').findall(uversao)[0]
        if exists == False:
            downloadEPG(uversao)
        else:
            if epgLast == "":
                downloadEPG(uversao)
            else:
                if uversao != epgLast:
                    downloadEPG(uversao)
                else:
                    InstallPlugin()
    except:
        notify('[COLOR red]Erro ao atualizar EPG![/COLOR]')

def downloadEPG(data):
    try:
        import downloader
        arquivo = os.path.join(profile, "epg.db")
        exists = os.path.isfile(arquivo)
        dp = xbmcgui.DialogProgress()
        dp.create('Baixando EPG...','Por favor aguarde...')
        if exists:
            try:
                os.remove(arquivo)
            except:
                pass
        downloader.download(epg_url, arquivo, dp)
        xbmc.sleep(100)
        xbmcaddon.Addon().setSetting("epg_last", data)
    except:
        notify('[COLOR red]Erro ao atualizar EPG![/COLOR]')

def getID_EPG(name):
    name_lower = name.lower()
    channel_id = ""
    if "a&e" in name_lower:
        channel_id = "Ae.br"
    elif "amc" in name_lower:
        channel_id = "Amc.br"
    elif "animal planet" in name_lower:
        channel_id = "Animalplanet.br"
    elif "arte 1" in name_lower:
        channel_id = "Arte1.br"
    elif "axn" in name_lower:
        channel_id = "Axn.br"
    elif "babytv" in name_lower or "baby tv" in name_lower:
        channel_id = "BabyTV.br"
    elif "band" in name_lower and not ("band news" in name_lower or "band sports" in name_lower):
        channel_id = "BandRede.br"
    elif "band news" in name_lower:
        channel_id = "Bandnews.br"
    elif "band sports" in name_lower:
        channel_id = "Bandsportshd.br"
    elif "bis" in name_lower:
        channel_id = "Bishd.br"
    elif "boomerang" in name_lower:
        channel_id = "Boomerang.br"
    elif "canal brasil" in name_lower:
        channel_id = "Canalbrasil.br"
    elif "canção nova" in name_lower or "cancao nova" in name_lower:
        channel_id = "CancaoNova.br"
    elif "cartoon network" in name_lower:
        channel_id = "Cartoonnetwork.br"
    elif "cinemax" in name_lower:
        channel_id = "Cinemax.br"
    elif "combate" in name_lower:
        channel_id = "Combatehd.br"
    elif "comedy central" in name_lower:
        channel_id = "Comedycentral.br"
    elif "cultura" in name_lower:
        channel_id = "Tvcultura.br"
    elif "curta" in name_lower:
        channel_id = "Curta.br"
    elif "discovery channel" in name_lower:
        channel_id = "Discovery.br"
    elif "discovery civilization" in name_lower:
        channel_id = "DiscoveryCivilization.br"
    elif "discovery home" in name_lower or "h&h" in name_lower:
        channel_id = "Homehealth.br"
    elif "discovery kids" in name_lower:
        channel_id = "Discoverykids.br"
    elif "discovery science" in name_lower:
        channel_id = "DiscoveryScience.br"
    elif "discovery turbo" in name_lower:
        channel_id = "Discturbohd.br"
    elif "discovery world" in name_lower:
        channel_id = "Discoveryworldhd.br"
    elif "disney junior" in name_lower or "disney jr" in name_lower:
        channel_id = "Disneyjrhd.br"
    elif "disney xd" in name_lower:
        channel_id = "Disneyxd.br"
    elif "disney channel" in name_lower and "plus" not in name_lower and "+" not in name_lower:
        channel_id = "Disneychannel.br"
    elif "e!" in name_lower:
        channel_id = "E.br"
    elif re.search(r"\bespn\b(?! 2| 3| 4| 5| 6| brasil| extra)", name_lower):
        channel_id = "ESPNInternational.br"
    elif "espn 2" in name_lower:
        channel_id = "ESPN+.br"
    elif "espn brasil" in name_lower:
        channel_id = "Espnbrasil.br"
    elif "espn extra" in name_lower:
        channel_id = "Espnextra.br"
    elif "fish tv" in name_lower:
        channel_id = "Fishtv.br"
    elif "food network" in name_lower:
        channel_id = "Foodnetworkhd.br"
    elif 'fox' in name_lower and not re.search(r"(life|premium|sports|news|25)", name_lower):
        channel_id = "Fox.br"
    elif "fox life" in name_lower or "star life" in name_lower:
        channel_id = "Foxlife.br"
    elif "fox premium 1" in name_lower or "star hits 1" in name_lower:
        channel_id = "Foxpremium1.br"
    elif "fox premium 2" in name_lower or "star hits 2" in name_lower:
        channel_id = "Foxpremium2.br"
    elif "fox sports 2" in name_lower:
        channel_id = "Foxsports2.br"
    elif "fox sports" in name_lower:
        channel_id = "Foxsports.br"
    elif "fx" in name_lower and "us" not in name_lower:
        channel_id = "Fx.br"
    elif "film & arts" in name_lower:
        channel_id = "FilmArts.br"
    elif "globo sp" in name_lower or ("globo" in name_lower and "mais globosat" not in name_lower and "nordeste" not in name_lower):
        channel_id = "Globosp.br"
    elif "globo news" in name_lower:
        channel_id = "Globonews.br"
    elif "gloobinho" in name_lower:
        channel_id = "Gloobinho.br"
    elif "gloob" in name_lower:
        channel_id = "Gloob.br"
    elif "gnt" in name_lower:
        channel_id = "Gnt.br"
    elif "hbo 2" in name_lower:
        channel_id = "Hbo2.br"
    elif "hbo family" in name_lower:
        channel_id = "Hbofamily.br"
    elif "hbo plus" in name_lower:
        channel_id = "Hboplus.br"
    elif "hbo signature" in name_lower:
        channel_id = "Hbosignature.br"
    elif "hbo" in name_lower:
        channel_id = "Hbo.br"
    elif "history" in name_lower:
        channel_id = "Historychannel.br"
    elif "id" in name_lower and "kids" not in name_lower:
        channel_id = "Investigacaodiscoveryid.br"
    elif "lifetime" in name_lower:
        channel_id = "Lifetime.br"
    elif "megapix" in name_lower:
        channel_id = "Megapix.br"
    elif "mtv" in name_lower and "us" not in name_lower:
        channel_id = "Mtv.br"
    elif "multishow" in name_lower:
        channel_id = "Multishow.br"
    elif "nat geo kids" in name_lower:
        channel_id = "Natgeokids.br"
    elif "nat geo wild" in name_lower:
        channel_id = "Natgeowildhd.br"
    elif "nat geo" in name_lower or "national geographic" in name_lower:
        channel_id = "Nationalgeographic.br"
    elif "nick jr" in name_lower or "nick junior" in name_lower:
        channel_id = "NickJr.br"
    elif "nick" in name_lower:
        channel_id = "Nickelodeon.br"
    elif "off" in name_lower and "cnn" not in name_lower:
        channel_id = "Off.br"
    elif "playboy" in name_lower:
        channel_id = "Playboytv.br"
    elif "paramount" in name_lower:
        channel_id = "Paramounthd.br"
    elif re.search(r"\bpremiere\b(?! \d)", name_lower):
        channel_id = "Premierefchd.br"
    elif "prime box" in name_lower:
        channel_id = "Primeboxbrazil.br"
    elif "record news" in name_lower:
        channel_id = "Recordnews.br"
    elif "record" in name_lower:
        channel_id = "Rederecord.br"
    elif "rede brasil" in name_lower:
        channel_id = "Redebrasil.br"
    elif "rede tv" in name_lower:
        channel_id = "Redetv.br"
    elif "rede vida" in name_lower:
        channel_id = "Redevida.br"
    elif "sbt" in name_lower:
        channel_id = "Sbt.br"
    elif "sexy hot" in name_lower:
        channel_id = "Sexyhot.br"
    elif "sony" in name_lower:
        channel_id = "Sony.br"
    elif "space" in name_lower:
        channel_id = "Space.br"
    elif "sportv 3" in name_lower:
        channel_id = "Sportv3.br"
    elif "sportv 2" in name_lower:
        channel_id = "Sportv2.br"
    elif re.search(r"\bsportv\b(?! 2| 3| 4| 5| 6| 7)", name_lower):
        channel_id = "Sportv.br"
    elif "studio universal" in name_lower:
        channel_id = "Studiouniversal.br"
    elif "universal" in name_lower:
        channel_id = "Universalchannel.br"
    elif "syfy" in name_lower or "usa network" in name_lower:
        channel_id = "Syfy.br"
    elif "tbs" in name_lower:
        channel_id = "Tbs.br"
    elif "tcm" in name_lower:
        channel_id = "Tcm.br"
    elif "telecine action" in name_lower:
        channel_id = "Tcaction.br"
    elif "telecine cult" in name_lower:
        channel_id = "Tccult.br"
    elif "telecine fun" in name_lower:
        channel_id = "Tcfun.br"
    elif "telecine pipoca" in name_lower:
        channel_id = "Tcpipoca.br"
    elif "telecine premium" in name_lower:
        channel_id = "Tcpremium.br"
    elif "telecine touch" in name_lower:
        channel_id = "Tctouch.br"
    elif "tlc" in name_lower:
        channel_id = "Tlc.br"
    elif "tnt s.rie" in name_lower or "tnt série" in name_lower:
        channel_id = "TNTSerie.br"
    elif "tnt" in name_lower and "serie" not in name_lower and "novela" not in name_lower:
        channel_id = "Tnt.br"
    elif "tooncast" in name_lower:
        channel_id = "Tooncast.br"
    elif "trutv" in name_lower:
        channel_id = "Trutv.br"
    elif "tv gazeta" in name_lower:
        channel_id = "TVGazeta.br"
    elif "vh1 megahits" in name_lower:
        channel_id = "VH1MegaHits.br"
    elif "vh1" in name_lower:
        channel_id = "VH1HD.br"
    elif "viva" in name_lower or "globoplay novelas" in name_lower:
        channel_id = "Viva.br"
    elif "warner" in name_lower:
        channel_id = "Warnerchannel.br"
    elif "woohoo" in name_lower:
        channel_id = "Woohoo.br"
    elif "zoomoo" in name_lower:
        channel_id = "Zoomoo.br"
    elif "cnn brasil" in name_lower:
        channel_id = "Cnnbrasil.br"
    elif "h2" in name_lower:
        channel_id = "H2.br"
    elif "hgtv" in name_lower:
        channel_id = "Hgtv.br"
    else:
        channel_id = ""
    return channel_id

def remove_repetidos(keys):
    l = []
    for i in keys:
        if i not in l:
            l.append(i)
    l.sort()
    return l

def editar_txt(txt):
    keys = {}
    x = {'&Aacute;':'Á','&aacute;':'á','&Acirc;':'Â','&acirc;':'â','&Agrave;':'À','&agrave;':'à','&Aring;':'Å','&aring;':'å','&Atilde;':'Ã','&atilde;':'ã','&Auml;':'Ä','&auml;':'ä','&AElig;':'Æ','&aelig;':'æ','&Eacute;':'É','&eacute;':'é','&Ecirc;':'Ê','&ecirc;':'ê','&Egrave;':'È','&egrave;':'è','&Euml;':'Ë','&euml;':'ë','&ETH;':'Ð','&eth;':'ð','&Iacute;':'Í','&iacute;':'í','&Icirc;':'Î','&icirc;':'î','&Igrave;':'Ì','&igrave;':'ì','&Iuml;':'Ï','&iuml;':'ï','&Oacute;':'Ó','&oacute;':'ó','&Ocirc;':'Ô','&ocirc;':'ô','&Ograve;':'Ò','&ograve;':'ò','&Oslash;':'Ø','&oslash;':'ø','&Otilde;':'Õ','&otilde;':'õ','&Ouml;':'Ö','&ouml;':'ö','&Uacute;':'Ú','&uacute;':'ú','&Ucirc;':'Û','&ucirc;':'û','&Ugrave;':'Ù','&ugrave;':'ù','&Uuml;':'Ü','&uuml;':'ü','&Ccedil;':'Ç','&ccedil;':'ç','&Ntilde;':'Ñ','&ntilde;':'ñ','&lt;':'<','&gt;':'>','&amp;':'&','&quot;':'"','&reg;':'®','&copy;':'©','&Yacute;':'Ý','&yacute;':'ý','&THORN;':'Þ','&thorn;':'þ','&szlig;':'ß','&ndash;':'-','&acute;':'D´','&acirc;':'â','&Acirc;':'Â','&ldquo;':'`','&rdquo;':'`','&ordf;':'ª','&nbsp;':'-','&rsquo;':"´",'&sup2;':'²','&sup3;':'³','&hellip;':'...','&ordm;':'º','&deg;':'°'}
    z = re.compile('&.*?;').findall(str(txt))
    keys = remove_repetidos(z)
    for name, age in x.items():
        txt = txt.replace(name,age)
    return txt

def pornhub(name,url,fanart):
    try:
        if not HUB_DOMAIN in url:
            url = '%s/%s'%(HUB_DOMAIN, url)
        base = getMovieData(url, cookies={'accessAgeDisclaimerPH': '2', 'accessAgeDisclaimerUK': '2'})
        link = base.replace('\n','').replace('\r','').replace('data-thumb_url = "','data-thumb_url="')
        nome = re.compile('data-video-vkey="(.+?)".+?data-poster="(.+?)".+?alt="(.+?)"').findall(link)
        for url, thumb, title in nome:
            if not 'javascript:void(0)' in url:
                title = editar_txt(title)
                title = title.replace("&#039;","'").upper()
                thumb += "|Referer=%s"%HUB_DOMAIN
                addLink('[B]'+title+'[/B]','%s/view_video.php/?viewkey=%s'%(HUB_DOMAIN,url),16,thumb,fanart,'','','')
        #PageNavigation
        page = re.compile('<li class="page_current.+?<li class="page_number"><a class="greyButton" href="(.+?)">(.+?)</a></li>').findall(link)
        #page = re.findall('',base,re.DOTALL)[0]
        for url, page_id in page:
            url = url.replace('&amp;','&')
            addDir('[B][COLOR gold]PRÓXIMA PÁGINA %s[/COLOR][/B]'%page_id,HUB_DOMAIN+url,2,'',fanart,'','','')
    except:
        xbmcgui.Dialog().ok('Aviso:', '[B]Avise um moderador sobre esse problema.[/B]')


try:
    if 'PESQUISE POR FILMES' in xbmc.getInfoLabel('ListItem.Label') or 'PESQUISAR VÍDEOS' in xbmc.getInfoLabel('ListItem.Label') or 'PESQUISAR SÉRIES' in xbmc.getInfoLabel('ListItem.Label') or 'PESQUISAR NOVELAS' in xbmc.getInfoLabel('ListItem.Label') or 'PESQUISAR ANIMES' in xbmc.getInfoLabel('ListItem.Label') or 'PESQUISAR DORAMAS' in xbmc.getInfoLabel('ListItem.Label') or 'PESQUISAR DESENHOS' in xbmc.getInfoLabel('ListItem.Label'):
        global pesquisa_desativar
        global search
        pesquisa_desativar = 'false'
        search = ''
except:
    pass


def remover_acentos(txt, codif='utf-8'):
    from unicodedata import normalize
    return normalize('NFKD', txt).encode('ascii', 'ignore')


def search_clean(title):
    try:
        title = remover_acentos(title).decode('utf-8')
        return re.sub(r'\W', '', title)
    except:
        return ''


def limpar_titulo(title):
    title = (title.replace('[B][COLOR white]', '')
                  .replace('[COLOR gold]', '')
                  .replace('[/COLOR][/B]', '')
                  .replace('[/COLOR]', '')
                  .replace('(', '')
                  .replace(')', '')
                  .replace(' [COLOR gold](LEG)[/COLOR]', ''))
    title = search_clean(title)

    substituicoes = {
        u"[àáâãäå]": 'a',
        u"[èéêë]": 'e',
        u"[ìíîï]": 'i',
        u"[òóôõö]": 'o',
        u"[ùúûü]": 'u',
        u"[ýÿ]": 'y',
        u"[ß]": 'ss',
        u"[ñ]": 'n',
        u"[&]": 'e'
    }
    for padrao, repl in substituicoes.items():
        title = re.sub(padrao, repl, title)

    return title.lower()


def selecionar_mode(url, title, option=None):
    prefixo_base = "[B][COLOR {cor}]●[/COLOR][/B] "
    
    if option:
        prefixo_base = "[B][COLOR {cor}]OPÇÃO {option} ●[/COLOR][/B] "
    
    modos = {
        # Séries
        '#series_list=': ("white", 6),
        'serie3=': ("dodgerblue", 26),
        'wvmob=': ("yellow", 30),

        # Novelas
        '#novelas_list=': ("white", 6),
        'novelas=': ("gold", 25),
        'novelas2=': ("blue", 25),

        # Animes
        '#animes_list=': ("white", 6),
        'animes2=': ("red", 31),
        'animes3=': ("lime", 22),
        'animes4=': ("yellow", 31),

        # Doramas
        '#doramas_list=': ("white", 6),
        'doramas_resolver1=': ("gold", 31),

        # Resolvers
        'resolver1_tvshows=': ("yellow", 31),
        'resolver2_tvshows=': ("lime", 31),
        'resolver3_tvshows=': ("skyblue", 31),
        'resolver4_tvshows=': ("mediumslateblue", 31),
        'resolver5_tvshows=': ("darkorange", 31),

        # Outros
        'onedrive=': ("darkorange", 31),
    }

    for chave, (cor, modo) in modos.items():
        if url.startswith(chave):
            if chave == 'animes4=':
                url = 'resolver1_tvshows=%s' % url.split('animes4=')[1]

            if chave == 'wvmob=':
                try:
                    decoded = base64.b64decode(url.split('wvmob=')[1]).decode('utf-8')
                    url = 'wvmob=' + decoded
                except Exception:
                    pass
            
            if option:
                prefixo = prefixo_base.format(cor=cor, option=option)
            else:
                prefixo = prefixo_base.format(cor=cor)
            return prefixo + title, modo, url

    return None, None, url


def pesquisar_conteudo(tipo_conteudo):
    try:
        links = {
            "#pesquisar_series": "\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x53\x65\x72\x69\x65\x73\x42\x61\x73\x65",
            "#pesquisar_novelas": "\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x30\x37\x66\x31\x66\x34\x63\x64\x31\x62\x32\x30\x33\x63\x62\x66\x32\x65\x66\x65\x63\x39\x35\x39\x63\x34\x65\x38\x36\x34\x35\x61\x2f\x72\x61\x77\x2f\x6e\x6f\x76\x65\x6c\x61\x73\x2e\x78\x6d\x6c",
            "#pesquisar_animes": "\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x41\x6e\x69\x6d\x65\x73\x42\x61\x73\x65",
            "#pesquisar_doramas": "\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x44\x6f\x72\x61\x6d\x61\x73\x42\x61\x73\x65",
            "#pesquisar_desenhos": "\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x44\x65\x73\x65\x6e\x68\x6f\x73\x42\x61\x73\x65",
            "#pesquisar_filmes": "\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x35\x62\x38\x37\x37\x39\x37\x33\x32\x39\x63\x37\x62\x34\x36\x34\x32\x32\x35\x36\x35\x66\x66\x62\x61\x61\x62\x33\x62\x65\x37\x65\x2f\x72\x61\x77\x2f\x70\x61\x67\x65\x2e\x78\x6d\x6c"
        }
        
        if tipo_conteudo not in links:
            return
        
        url = links[tipo_conteudo]
        if features_enable == 'true' and not features_pass == '':
            hashed_pw_verify = features_checker()
            if hashed_pw_verify:
                if tipo_conteudo == "#pesquisar_series":
                    url = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'srs'
                elif tipo_conteudo == "#pesquisar_desenhos":
                    url = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'des'
        xml_str = getMovieData(url).replace('\n', '').replace('\r', '')
        
        # Filmes usam regex diferente
        if tipo_conteudo == "#pesquisar_filmes":
            resultados = re.compile('<item>(.*?)</item>',re.MULTILINE|re.DOTALL).findall(xml_str)
            
            encontrado = False
            for item in resultados:
                
                title = re.compile('<title>(.*?)</title>').findall(item)
                title = title[0] if title else ''
                
                url = re.compile('<link>(.*?)</link>').findall(item)
                url = url[0] if url else ''
                
                thumb = re.compile('<thumbnail>(.*?)</thumbnail>').findall(item)
                thumb = thumb[0] if thumb else ''
                
                fanArt = re.compile('<fanart>(.*?)</fanart>').findall(item)
                fanArt = fanArt[0] if fanArt else ''
                
                info = re.compile('<info>(.*?)</info>').findall(item)
                info = info[0] if info else ''
                
                title2 = limpar_titulo(title)
                
                if (search in title2) and url != 'here':
                    addLink(title, url, 16, thumb, fanArt, info, '', '')
                    encontrado = True

            if not encontrado:
                notify('[B][COLOR gold]' + search + '[/COLOR] não encontrado![/B]')
                exit()
            
        else:
            # Séries, novelas, animes, doramas, desenhos
            resultados = re.compile('<channel>(.*?)</channel>',re.MULTILINE|re.DOTALL).findall(xml_str)
            
            encontrado = False
            for item in resultados:
                
                title = re.compile('<name>(.*?)</name>').findall(item)
                title = title[0] if title else ''
                
                url = re.compile('<externallink>(.*?)</externallink>').findall(item)
                url = url[0] if url else ''
                
                thumb = re.compile('<thumbnail>(.*?)</thumbnail>').findall(item)
                thumb = thumb[0] if thumb else ''
                
                fanArt = re.compile('<fanart>(.*?)</fanart>').findall(item)
                fanArt = fanArt[0] if fanArt else ''
                
                info = re.compile('<info>(.*?)</info>').findall(item)
                info = info[0] if info else ''
                
                title2 = limpar_titulo(title)
                
                if search in title2:
                    try:
                        thumb = base64.b64decode(thumb).decode('utf-8')
                    except Exception:
                        pass
                    
                    if not fanArt:
                        fanArt = fanart
                    
                    title_modificado, mode_select, url = selecionar_mode(url, title)
                    
                    if mode_select:
                        addDir(title_modificado, url, mode_select, thumb, fanArt, info, '', '')
                        encontrado = True
            
            if not encontrado:
                notify('[B][COLOR gold]' + search + '[/COLOR] não encontrado![/B]')
                exit()
        
    except Exception:
        pass


class ProxyHTTPRequestHandler(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.0'
    def do_GET(self, body=True):
        try:
            p = urlparse(self.path)
            q = dict(parse_qsl(p.query))
            req_headers = {'user-agent':useragent}
            if 'url' not in q:
                self.send_error(404)
                return
            u = q['url']
            with create_retry_session() as s:
                if 'Referer' in q:
                    if 'stream-' in q['Referer']:
                        req_headers = wvmob_req(u,q['Referer'],q['User-Agent'])
                    else:
                        req_headers.update({'referer':q['Referer']})
                else:
                    req_headers.update({'referer':u})
                res = s.get(u, headers=req_headers, timeout=TIMEOUT_DEFAULT)
                if 'audio/aac' in u and '.ts' in u:
                    self.send_header('Content-Type', 'video/mp2t')
                    self.send_header('user-agent', useragent)
                    self.send_header('referer', req_headers['referer'])
                    if six.PY3: self.end_headers()
                    self.wfile.write(res.content)
                    return
                elif 'audio/aac' in u and not '.ts' in u:
                    res = res.text
                    stream_lang = re.compile('(.+\/).+.m3u8').findall(u)[0]
                    stream = re.compile('EXTINF.+\n(.+).ts', re.IGNORECASE).findall(res)
                    for rep in stream:
                        res = res.replace(rep,'http://127.0.0.1:55333/?url=' + stream_lang + rep)
                    self.send_header('Content-Type', 'video/mp2t')
                    self.send_header('user-agent', useragent)
                    self.send_header('referer', req_headers['referer'])
                    if six.PY3: self.end_headers()
                    self.wfile.write(bytes(res,'utf-8'))
                    return
                else:
                    self.send_header('Content-Type', 'video/mp2t')
                    self.send_header('user-agent', useragent)
                    self.send_header('referer', req_headers['referer'])
                    if six.PY3: self.end_headers()
                    self.wfile.write(res.content[8:])
                    return
        finally:
            self.finish()

def start_hls():
    try:
        server_address = ('127.0.0.1', 55333)
        httpd = HTTPServer(server_address, ProxyHTTPRequestHandler)
        server_thread = threading.Thread(target=httpd.serve_forever)
        server_thread.start()
        monitor = xbmc.Monitor()
        while not monitor.waitForAbort(3):
            pass
        httpd.shutdown()
        server_thread.join()
    except:
        pass

def getFavorites(fav_opt=0,choose=False):
    try:
        try:
            items = json.loads(open(favorites, 'r', encoding='utf-8').read())
        except:
            items = ''
        if isinstance(items, list):
            items = {'unknown': items}
            b = open(favorites, "w", encoding="utf-8")
            if six.PY3: b.write(json.dumps(items))
            if six.PY2: b.write(json.dumps(items).decode('utf-8'))
        total = len(items)
        if total < 1:
            xbmcplugin.endOfDirectory(addon_handle,cacheToDisc=False)
        filmes,animes,series,doramas,desenhos,novelas,unknown,canais = [],[],[],[],[],[],[],[]
        if int(total) > 0:
            for key, values in items.items():
                for i in values:
                    name = i[0]
                    url = i[1]
                    try:
                        urldecode = base64.b64decode(base64.b16decode(url))
                    except:
                        urldecode = url
                    try:
                        url2 = urldecode.decode('utf-8')
                    except:
                        url2 = urldecode
                    mode = i[2]
                    subtitle = i[3]
                    try:
                        subtitledecode = base64.b64decode(base64.b16decode(subtitle))
                    except:
                        subtitledecode = subtitle
                    try:
                        sub2 = subtitledecode.decode('utf-8')
                    except:
                        sub2 = subtitledecode
                    iconimage = i[4]
                    try:
                        fanArt = i[5]
                        if fanArt == None:
                            raise
                    except:
                        if addon.getSetting('use_thumb') == "true":
                            fanArt = iconimage
                        else:
                            fanArt = fanart
                    description = i[6]
                    mode_links = int('16')
                    if mode == '0':
                        mode_links = int(mode[1:])
                        mode = 0
                    mode_links = int(mode_links)
                    mode = int(mode)
                    if key == 'filmes':
                        filmes.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif key == 'animes':
                        animes.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif key == 'series':
                        series.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif key == 'doramas':
                        doramas.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif key == 'desenhos':
                        desenhos.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif key == 'novelas':
                        novelas.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif key == 'unknown':
                        unknown.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif key == 'canais':
                        canais.append((name,url2,mode,iconimage,fanArt,description,'',''))
                    elif fav_opt:
                        pass
                    elif mode == 0:
                        try:
                            addLink(name.encode('utf-8', 'ignore'),url2,mode_links,iconimage,fanArt,description,'','')
                        except:
                            pass
                    elif mode == 11 or mode == 16:
                        try:
                            addLink(name.encode('utf-8', 'ignore'),url2,mode,iconimage,fanArt,description,'','')
                        except:
                            pass
                    elif mode > 0 and mode < 7:
                        try:
                            addDir(name.encode('utf-8', 'ignore'),url2,mode,iconimage,fanArt,description,'','')
                        except:
                            pass
                    else:
                        try:
                            addDir(name.encode('utf-8', 'ignore'),url2,mode,iconimage,fanArt,description,'','')
                        except:
                            pass
            if fav_opt:
                pattern = '\[COLOR white\]([^●].+?)\[\/COLOR\]'
                pattern_ch = '\[B\]([^●].+?)\[\/B]'
                if choose == 'filmes':
                    filmes.sort(key=lambda x: re.findall(pattern,x[0])[0])
                    for item in filmes:
                        if item[2] == 16:
                            addLink(*item)
                        else:
                            addDir(*item)
                elif choose == 'animes':
                    animes.sort(key=lambda x: re.findall(pattern,x[0])[0])
                    for item in animes:
                        addDir(*item)
                elif choose == 'series':
                    series.sort(key=lambda x: re.findall(pattern,x[0])[0])
                    for item in series:
                        addDir(*item)
                elif choose == 'doramas':
                    doramas.sort(key=lambda x: re.findall(pattern,x[0])[0])
                    for item in doramas:
                        addDir(*item)
                elif choose == 'desenhos':
                    desenhos.sort(key=lambda x: re.findall(pattern,x[0])[0])
                    for item in desenhos:
                        addDir(*item)
                elif choose == 'novelas':
                    novelas.sort(key=lambda x: re.findall(pattern,x[0])[0])
                    for item in novelas:
                        addDir(*item)
                elif choose == 'unknown':
                    unknown.sort(key=lambda x: re.findall(pattern,x[0])[0])
                    for item in unknown:
                        addDir(*item)
                elif choose == 'canais':
                    canais.sort(key=lambda x: re.findall(pattern_ch,x[0])[0])
                    for item in canais:
                        if item[2] == 16 or item[2] == 11:
                            addLink(*item)
                        else:
                            addDir(*item)
            else:
                if animes:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]ANIMES[/COLOR][/B]','animes',15,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x67\x79\x68\x49\x34\x43\x62\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x32\x74\x36\x4e\x37\x75\x6b\x2e\x6a\x70\x67','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos seus animes favoritos para uma única categoria.[/COLOR][/B]','','')
                if desenhos:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]DESENHOS[/COLOR][/B]','desenhos',15,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x58\x61\x74\x4d\x69\x6b\x4f\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x58\x32\x47\x4d\x33\x54\x68\x2e\x6a\x70\x67','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos seus desenhos favoritos para uma única categoria.[/COLOR][/B]','','')
                if doramas:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]DORAMAS[/COLOR][/B]','doramas',15,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x41\x63\x72\x6b\x5a\x6e\x45\x2e\x70\x6e\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x6d\x61\x67\x65\x2e\x74\x6d\x64\x62\x2e\x6f\x72\x67\x2f\x74\x2f\x70\x2f\x6f\x72\x69\x67\x69\x6e\x61\x6c\x2f\x37\x42\x6f\x52\x68\x67\x38\x7a\x58\x50\x30\x63\x61\x39\x5a\x71\x6c\x34\x70\x38\x6c\x6c\x43\x46\x52\x32\x50\x2e\x6a\x70\x67','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos seus doramas favoritos para uma única categoria.[/COLOR][/B]','','')
                if filmes:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]FILMES[/COLOR][/B]','filmes',15,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x64\x31\x31\x79\x37\x33\x73\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x6a\x77\x72\x31\x51\x37\x50\x2e\x6a\x70\x67','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos seus filmes favoritos para uma única categoria.[/COLOR][/B]','','')
                if novelas:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]NOVELAS[/COLOR][/B]','novelas',15,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x6e\x4a\x31\x48\x47\x71\x57\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x6f\x56\x56\x49\x39\x37\x55\x2e\x6a\x70\x67','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos suas novelas favoritas para uma única categoria.[/COLOR][/B]','','')
                if series:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]SÉRIES[/COLOR][/B]','series',15,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x43\x54\x69\x79\x65\x35\x6f\x2e\x6a\x70\x67','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x71\x49\x47\x59\x55\x77\x53\x2e\x6a\x70\x67','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos suas séries favoritas para uma única categoria.[/COLOR][/B]','','')
                if unknown:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]DESCONHECIDOS[/COLOR][/B]','unknown',15,'https://i.imgur.com/eY2nDV1.png','\x68\x74\x74\x70\x73\x3a\x2f\x2f\x69\x2e\x69\x6d\x67\x75\x72\x2e\x63\x6f\x6d\x2f\x71\x49\x47\x59\x55\x77\x53\x2e\x6a\x70\x67','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos seus os favoritos para uma única categoria.[/COLOR][/B]','','')
                if canais:
                    addDir('[B][COLOR gold]●[/COLOR] [COLOR white]TV AO VIVO[/COLOR][/B]','canais',15,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR gold]●[/COLOR] [COLOR white]Para uma melhor organização, movemos seus canais favoritos para uma única categoria.[/COLOR][/B]','','')
            xbmcplugin.setContent(addon_handle, 'movies')
            xbmcplugin.endOfDirectory(addon_handle)
            monitor_switch()
            xbmc.executebuiltin('Container.SetViewMode(54)')
        else:
            notify('[B]Não há favoritos![/B]',500)
            exit()
    except:
        exit()

def update_dict_favorite(old_dict, new_dict):
    if isinstance(old_dict, list):
        old_dict = {'unknown': old_dict}
    for key, value in new_dict.items():
        if key in old_dict:
            old_dict[key].extend([value])
        else:
            old_dict[key] = [value]
    return old_dict

def addFavorite(name,url,fav_mode,subtitle,iconimage,fanart,description):
    favList = {}
    if os.path.exists(favorites)==False:
        if os.path.exists(addon_data_path)==False:
            os.mkdir(addon_data_path)
        xbmc.sleep(7)
        favList = {content_status['active_menu']: [(name,url,fav_mode,subtitle,iconimage,fanart,description)]}
        a = open(favorites, "w", encoding="utf-8")
        if six.PY3: a.write(json.dumps(favList))
        if six.PY2: a.write(json.dumps(favList).decode('utf-8'))
        a.close()
        notify('[B]Adicionado aos Favoritos![/B]',500)
        #xbmc.executebuiltin("XBMC.Container.Refresh")
    else:
        a = open(favorites, 'r', encoding='utf-8').read()
        data = json.loads(a)
        data = update_dict_favorite(data,{content_status['active_menu']: (name,url,fav_mode,subtitle,iconimage,fanart,description)})
        b = open(favorites, "w", encoding="utf-8")
        if six.PY3: b.write(json.dumps(data))
        if six.PY2: b.write(json.dumps(data).decode('utf-8'))
        b.close()
        notify('[B]Adicionado aos Favoritos![/B]',500)
    #xbmc.executebuiltin("Container.Refresh")

def rmFavorite(name):
    data = json.loads(open(favorites, 'r', encoding='utf-8').read())
    for key,values in data.items():
        if key == content_status['active_menu']:
            for index,value in enumerate(values):
                if value[0]==name:
                    del values[index]
                    b = open(favorites, "w", encoding="utf-8")
                    if six.PY3: b.write(json.dumps(data))
                    if six.PY2: b.write(json.dumps(data).decode('utf-8'))
                    b.close()
                    break
    xbmc.executebuiltin("Container.Refresh")
    notify('[B]Favorito removido![/B]',500)

def addDir(name,url,mode,iconimage,fanart,description,genre,date,folder=True):
    if six.PY2:
        name = name.encode('utf-8','ignore')
        if not isinstance(url, list):
            url = url.encode('utf-8','ignore')
        iconimage = iconimage.encode('utf-8','ignore')
        fanart = fanart.encode('utf-8','ignore')
    if mode == 1:
        if url > '':
            u=sys.argv[0]+"?url="+urllib.quote_plus(base64.b16encode(base64.b64encode(url.encode('utf-8'))))+"&mode="+str(mode)+"&name="+urllib.quote_plus(name)+"&iconimage="+urllib.quote_plus(iconimage)+"&fanart="+urllib.quote_plus(fanart)+"&description="+urllib.quote_plus(str(description))
        else:
            u=sys.argv[0]+"?url="+urllib.quote_plus(url)+"&mode="+str(5)+"&name="+urllib.quote_plus(name)+"&iconimage="+urllib.quote_plus(iconimage)+"&fanart="+urllib.quote_plus(fanart)+"&description="+urllib.quote_plus(str(description))
    else:
        u=sys.argv[0]+"?url="+urllib.quote_plus(str(url))+"&mode="+str(mode)+"&name="+urllib.quote_plus(name)+"&iconimage="+urllib.quote_plus(iconimage)+"&fanart="+urllib.quote_plus(fanart)+"&description="+urllib.quote_plus(str(description))
    li=xbmcgui.ListItem(name)
    if date == '':
        date = None
    else:
        description += '\n\nDate: %s' %date
    li.setArt({'fanart': fanart, 'thumb': iconimage, 'icon': "DefaultFolder.png"})
    if int(xbmc.getInfoLabel('System.BuildVersion').split(".")[0]) > 19:
        info = li.getVideoInfoTag()
        info.setTitle(name)
        info.setMediaType('video')
        info.setPlot(description)
        if genre:
            info.setGenres([genre])
        if date:
            info.setDateAdded(date)
            try:
                date = int(date)
                info.setYear(date)
            except:
                pass
    else:
        li.setInfo(type="Video", infoLabels={"Title": name, 'mediatype': 'video', "Plot": description})
        if genre:
            li.setInfo('video', { 'genre': genre })
        if date:
            li.setInfo('video', { 'dateadded': date })
            try:
                date = int(date)
                li.setInfo('video', { 'year': date })
            except:
                pass
    try:
        name_decode = name.decode('utf-8')
    except:
        name_decode = name
    try:
        name_fav = json.dumps(name_decode)
    except:
        name_fav =  name_decode
    try:
        url_fav = urllib.quote_plus(base64.b16encode(base64.b64encode(url.encode('utf-8'))))
    except:
        pass
    try:
        contextMenu = []
        ignore = ['#menu_canais','#desenhos_menu','#doramas_menu','#animes_menu','#novelas_menu','#filmes_menu','#series_menu']
        ignore_mode = [4,8,9,10,12,15]
        if favoritos == 'true' and not any(x in url for x in ignore) and not any(x == mode for x in ignore_mode):
            if name_fav in FAV and '"'+url_fav+'"' in FAV:
                contextMenu.append(('[B][COLOR firebrick]-[/COLOR] FAVORITOS[/B]','RunPlugin(%s?mode=14&name=%s)'%(sys.argv[0], urllib.quote_plus(name))))
            else:
                fav_params = ('%s?mode=13&name=%s&url=%s&subtitle=%s&iconimage=%s&fanart=%s&description=%s&fav_mode=%s'%(sys.argv[0], urllib.quote_plus(name), urllib.quote_plus(base64.b16encode(base64.b64encode(url.encode('utf-8')))), '', urllib.quote_plus(iconimage), urllib.quote_plus(fanart), urllib.quote_plus(str(description)), str(mode)))
                contextMenu.append(('[B][COLOR lime]+[/COLOR] FAVORITOS[/B]','RunPlugin(%s)' %fav_params))
        li.addContextMenuItems(contextMenu)
    except:
        pass
    xbmcplugin.addDirectoryItem(handle=addon_handle,url=u,listitem=li, isFolder=folder)

def addLink(name,url,mode,iconimage,fanart,description,genre,date,folder=False):
    if six.PY2:
        name = name.encode('utf-8','ignore')
        if not isinstance(url, list):
            url = url.encode('utf-8','ignore')
        iconimage = iconimage.encode('utf-8','ignore')
        fanart = fanart.encode('utf-8','ignore')
    if mode > 1:
        u=sys.argv[0]+"?url="+urllib.quote_plus(str(url))+"&mode="+str(mode)+"&name="+urllib.quote_plus(name)+"&iconimage="+urllib.quote_plus(iconimage)+"&description="+urllib.quote_plus(str(description))
    else:
        u=url
    if date == '':
        date = None
    else:
        description += '\n\nDate: %s' %date
    if iconimage > '':
        thumbnail = iconimage
    else:
        thumbnail = 'DefaultVideo.png'
    li=xbmcgui.ListItem(name)
    li.setArt({'fanart': fanart, 'thumb': iconimage, 'icon': "DefaultFolder.png"})
    if int(xbmc.getInfoLabel('System.BuildVersion').split(".")[0]) > 19:
        info = li.getVideoInfoTag()
        info.setTitle(name)
        info.setMediaType('video')
        info.setPlot(description)
        if genre:
            info.setGenres([genre])
        if date:
            info.setDateAdded(date)
            try:
                date = int(date)
                info.setYear(date)
            except:
                pass
    else:
        li.setInfo(type="Video", infoLabels={"Title": name, 'mediatype': 'video', "Plot": description})
        if genre:
            li.setInfo('video', { 'genre': genre })
        if date:
            li.setInfo('video', { 'dateadded': date })
            try:
                date = int(date)
                li.setInfo('video', { 'year': date })
            except:
                pass
    if mode == 11 or url == 'here':
        li.setProperty('IsPlayable', 'false')
    else:
        li.setProperty('IsPlayable', 'true')
    try:
        name_fav = json.dumps(name)
    except:
        name_fav = name
    name2_fav = name
    desc_fav = description
    try:
        name_decode = name.decode('utf-8')
    except:
        name_decode = name
    try:
        name_fav = json.dumps(name_decode)
    except:
        name_fav =  name_decode
    try:
        contextMenu = []
        if favoritos == 'true' and mode == 16 and (content_status['active_menu'] == 'filmes') or (content_status['active_menu'] == 'canais'):
            if name_fav in FAV:
                contextMenu.append(('[B][COLOR firebrick]-[/COLOR] FAVORITOS[/B]','RunPlugin(%s?mode=14&name=%s)'%(sys.argv[0], urllib.quote_plus(name))))
            else:
                fav_params = ('%s?mode=13&name=%s&url=%s&subtitle=%s&iconimage=%s&fanart=%s&description=%s&fav_mode=0%s'%(sys.argv[0], urllib.quote_plus(name), urllib.quote_plus(base64.b16encode(base64.b64encode(url.encode('utf-8')))), '', urllib.quote_plus(iconimage), urllib.quote_plus(fanart), urllib.quote_plus(str(description)), str(mode)))
                contextMenu.append(('[B][COLOR lime]+[/COLOR] FAVORITOS[/B]','RunPlugin(%s)' %fav_params))
        #contextMenu.append(('Informação', 'RunPlugin(%s?mode=19&name=%s&description=%s)' % (sys.argv[0], urllib.quote_plus(name), urllib.quote_plus(description))))
        if url.startswith('watch_later='):
            contextMenu.append(('[B][COLOR gold]- Apagar Episódio[/COLOR][/B]', 'RunPlugin(%s?mode=17&name=%s&url=%s&iconimage=%s&fanart=%s&description=%s)' % (sys.argv[0], urllib.quote_plus(name), urllib.quote_plus(base64.b16encode(base64.b64encode(url.encode('utf-8')))), urllib.quote_plus(iconimage), urllib.quote_plus(fanart), urllib.quote_plus(str(description)))))
        elif any(host in url for host in watch_later_approved['episodes']):
            contextMenu.append(('[B][COLOR gold]+ Baixar Episódio[/COLOR][/B]', 'RunPlugin(%s?mode=17&name=%s&url=%s&iconimage=%s&fanart=%s&description=%s)' % (sys.argv[0], urllib.quote_plus(name), urllib.quote_plus(base64.b16encode(base64.b64encode(url.encode('utf-8')))), urllib.quote_plus(iconimage), urllib.quote_plus(fanart), urllib.quote_plus(str(description)))))
        li.addContextMenuItems(contextMenu)
    except:
        pass
    xbmcplugin.addDirectoryItem(handle=addon_handle, url=u, listitem=li, isFolder=folder)

def parental_password():
    try:
        if os.path.exists(addon_data_path)==False:
            os.mkdir(addon_data_path)
        xbmc.sleep(7)
        #Path = xbmcvfs.translatePath(xbmcaddon.Addon().getAddonInfo('profile')).decode("utf-8")
        #arquivo = os.path.join(Path, "password.txt")
        arquivo = os.path.join(addon_data_path, "pass.txt")
        exists = os.path.isfile(arquivo)
        if exists == False:
            password = '0000'
            p_encoded = base64.b64encode(password.encode()).decode('utf-8')
            p_file = open(arquivo,'w', encoding='utf-8')
            p_file.write(p_encoded)
            p_file.close()
    except:
        pass

def contador():
    try:
        versao_report = urllib.quote_plus('Brazuca Play {} {} - Update {}'.format('Omega' if six.PY3 else 'Leia', addon_version, versao))
        response = getMovieData('https://whos.amung.us/pingjs/?k=brplayrepodl&t=%s'%versao_report, 'https://www.youtube.com/%s'%versao, head=True, timeout=(2, 3), cache=False, retry=False)
    except:
        pass
contador()

def check_internet():
    import socket
    try:
        conn = socket.create_connection(("8.8.8.8", 53), timeout=5)
        conn.close()
        return True
    except (OSError, IOError):
        return False

def SaveToFolder(path, filename, source):
    try:
        py = os.path.join(path, filename)
        with open(py, "w", encoding="utf-8") as file:
            file.write(source.decode("utf-8") if isinstance(source, bytes) else source)
    except Exception as e:
        pass

def get_gist_files(url):
    try:
        """
        Retorna apenas filename e content dos arquivos de um Gist.
        """
        headers = {
            "Accept": "application/vnd.github+json"
        }
        response = getMovieData(url, replace_headers=headers)
        gist_json = json.loads(response)
        files = []
        for filename, fileinfo in gist_json["files"].items():
            files.append({
                "filename": filename,
                "content": fileinfo.get("content", "")
            })
        return files
    except Exception as e:
        return {}

def proxied_update(url):
    try:
        list_url = [
            '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x70\x69\x2e\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x6f\x6e\x6c\x69\x6e\x65\x2f\x67\x69\x73\x74\x3f\x70\x61\x74\x68\x3d\x25\x73',
            '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x66\x6c\x79\x2e\x64\x65\x76\x2f\x67\x69\x73\x74\x3f\x70\x61\x74\x68\x3d\x25\x73',
            '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x25\x73'
        ]
        errors = ['Erro ao decodificar resposta do Gist', 'Arquivo não encontrado', 'Formato inválido' , 'Token não configurado no servidor']
        for host_seek in list_url:
            response_proxied = not 'gist.githubusercontent.com' in host_seek
            if response_proxied:
                url = url.replace('/raw/', '/')
            response = getMovieData(host_seek%url)
            if response and response_proxied:
                response_match = re.compile('\x3c\x64\x69\x76\x2e\x2b\x3f\x3e\x28\x2e\x2b\x3f\x29\x3c\x5c\x2f\x64\x69\x76\x3e',re.MULTILINE|re.IGNORECASE|re.DOTALL).findall(response)
                response_match = response_match[0] if response_match else ''
                try:
                    response = base64.b64decode(response_match.encode('utf-8')).decode('utf-8')
                except:
                    pass
            if response:
                return response
        return ''
    except:
        pass

def CheckUpdate():
    update_servers = [
        '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x70\x69\x2e\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x6f\x6e\x6c\x69\x6e\x65\x2f\x75\x70\x64\x61\x74\x65\x2e\x6a\x73\x6f\x6e',
        '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x66\x6c\x79\x2e\x64\x65\x76\x2f\x75\x70\x64\x61\x74\x65\x2e\x6a\x73\x6f\x6e',
        '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x70\x69\x2e\x67\x69\x74\x68\x75\x62\x2e\x63\x6f\x6d\x2f\x67\x69\x73\x74\x73\x2f\x66\x35\x65\x36\x38\x36\x39\x37\x63\x31\x65\x66\x38\x39\x35\x61\x39\x38\x36\x64\x30\x34\x36\x32\x38\x36\x65\x61\x62\x33\x35\x35'
    ]
    for host in update_servers:
        try:
            # Escolhe a função correta dependendo do host
            cache = 30 if "api.github.com" in host else 15
            response = getMovieData(host, cache=cache) if "api.github.com" not in host else get_gist_files(host)
            json_files = json.loads(response) if "api.github.com" not in host else response

            # Se não for lista, ignora este servidor
            if not isinstance(json_files, list):
                continue

            # Busca arquivos relevantes
            version_diff = next(
                (item.get("content") for item in json_files if item.get("filename") == "default.py"),
                None
            )
            uversao = next(
                (item.get("content") for item in json_files if item.get("filename") == "version_matrix.txt"),
                None
            )

            if not uversao or not version_diff:
                continue

            # Normaliza versão
            uversao = str(uversao).replace(" ", "").replace("\n", "").replace("\r", "")
            version_ok = ("#version %s" % uversao in version_diff) or ("#version" not in version_diff)

            # Verifica se precisa atualizar
            if (versao != uversao) and version_ok:
                Update()
                return uversao # encerra após atualizar
            elif uversao and version_ok:
                return  # já está atualizado, encerra

        except Exception as e:
            # Log opcional para debug
            #xbmc.log(f"Falha ao consultar servidor {host}: {e}", xbmc.LOGERROR)
            # Continua para o próximo servidor
            continue

    # Se nenhum servidor funcionou
    xbmc.executebuiltin(
        "Notification([B][COLOR gold]CHECK UPDATE FAIL![/COLOR][/B], "
        "[COLOR white][B]Atualização indisponível no momento.[/COLOR][/B],5000," + icon + ")"
    )
    if xbmcgui.Dialog().yesno(
        addon_name,
        "[B][COLOR white]Baixar o Update manualmente?[CR][CR]"
        "Houve um erro ao tentar atualizar automaticamente, verifique sua conexão ou horário do sistema.[/COLOR][/B]"
    ):
        siteoficial()

def Update():
    update_servers = [
        '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x70\x69\x2e\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x6f\x6e\x6c\x69\x6e\x65\x2f\x75\x70\x64\x61\x74\x65\x2e\x6a\x73\x6f\x6e',
        '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x65\x65\x6b\x61\x6e\x74\x65\x6e\x61\x64\x6f\x2e\x66\x6c\x79\x2e\x64\x65\x76\x2f\x75\x70\x64\x61\x74\x65\x2e\x6a\x73\x6f\x6e',
        '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x70\x69\x2e\x67\x69\x74\x68\x75\x62\x2e\x63\x6f\x6d\x2f\x67\x69\x73\x74\x73\x2f\x66\x35\x65\x36\x38\x36\x39\x37\x63\x31\x65\x66\x38\x39\x35\x61\x39\x38\x36\x64\x30\x34\x36\x32\x38\x36\x65\x61\x62\x33\x35\x35'
    ]
    for host in update_servers:
        try:
            # Escolhe a função correta dependendo do host
            cache = 30 if "api.github.com" in host else 15
            response = getMovieData(host, cache=cache) if "api.github.com" not in host else get_gist_files(host)
            json_files = json.loads(response) if "api.github.com" not in host else response

            if not isinstance(json_files, list):
                continue

            update_list = {
                "database.py": "database.py",
                "downloader.py": "downloader.py",
                "jsunpack.py": "jsunpack.py",
                "jsunhunt.py": "jsunhunt.py",
                "extract.py": "extract.py",
                "codec.py": "codec.py",
                "default.py": "default.py",
                "settings_matrix.xml" if six.PY3 else "settings.xml": "resources/settings.xml",
                "addon_matrix.xml" if six.PY3 else "addon.xml": "addon.xml"
            }

            # Salva apenas arquivos válidos
            for item in json_files:
                filename, content = item.get("filename"), item.get("content")
                if filename in update_list:
                    if (
                        "checkintegrity23022021" in content
                        or (filename.endswith(".xml") and ("</addon>" in content or "</settings>" in content))
                    ):
                        SaveToFolder(home, update_list[filename], content)

            # Atualiza versão
            uversao = next((item.get("content") for item in json_files if item.get("filename") == "version_matrix.txt"), None)
            if uversao:
                match = re.compile(r"[a-zA-Z\.\d]+").findall(uversao)
                if match:
                    uversao = match[0]
                    xbmc.executebuiltin(
                        "Notification([B][COLOR gold]Update " + uversao + "[/COLOR][/B], "
                        "[B][COLOR white]Atualização concluída[/COLOR][/B],5000," + icon + ")"
                    )
                    return  # encerra após sucesso

        except Exception as e:
            #xbmc.log(f"Falha ao atualizar via {host}: {e}", xbmc.LOGERROR)
            continue  # tenta próximo servidor

    # Se nenhum servidor funcionou
    xbmcgui.Dialog().ok(addon_name, "[COLOR white][B]Não foi possível atualizar no momento, tente mais tarde.[/COLOR][/B]")

def CheckPlugin():
    plugins = [
        ("jsunpack.py", "f5e68697c1ef895a986d046286eab355/raw/jsunpack.py"),
        ("codec.py", "f5e68697c1ef895a986d046286eab355/raw/codec.py"),
        ("jsunhunt.py", "f5e68697c1ef895a986d046286eab355/raw/jsunhunt.py")
    ]
    for filename, url in plugins:
        try:
            arquivo = os.path.join(home, filename)
            exists = os.path.isfile(arquivo)
            if exists == False:
                source = proxied_update(url)
                if 'checkintegrity23022021' in str(source):
                    py = os.path.join(home, filename)
                    file = open(py, "w", encoding="utf-8")
                    file.write(source)
                    file.close()
            elif filename == "jsunhunt.py":
                with open(arquivo, encoding='utf-8') as f:
                    content = f.read()
                    if not '#checkintegrity23022021' in content:
                        source = proxied_update(url)
                        if source:
                            py = os.path.join(home, filename)
                            file = open(py, "w", encoding="utf-8")
                            file.write(source)
                            file.close()
        except:
            pass
    try:
        Path = translate(os.path.join('special://home/userdata'))
        arquivo = os.path.join(Path, "advancedsettings.xml")
        exists = os.path.isfile(arquivo)
        if exists == False:
            base = '\x50\x47\x46\x6b\x64\x6d\x46\x75\x59\x32\x56\x6b\x63\x32\x56\x30\x64\x47\x6c\x75\x5a\x33\x4d\x2b\x43\x67\x6b\x38\x62\x47\x39\x6e\x62\x47\x56\x32\x5a\x57\x77\x2b\x4c\x54\x45\x38\x4c\x32\x78\x76\x5a\x32\x78\x6c\x64\x6d\x56\x73\x50\x67\x6f\x38\x4c\x32\x46\x6b\x64\x6d\x46\x75\x59\x32\x56\x6b\x63\x32\x56\x30\x64\x47\x6c\x75\x5a\x33\x4d\x2b'
            base = base64.b64decode(base).decode('utf-8')
            py = os.path.join(Path, "advancedsettings.xml")
            file = open(py, "w", encoding="utf-8")
            file.write(base)
            file.close()
    except:
        pass

def time_convert(timestamp):
    try:
        if timestamp > '':
            dt_object = datetime.fromtimestamp(int(timestamp))
            time_br = dt_object.strftime('%d/%m/%Y às %H:%M:%S')
            return str(time_br)
        else:
            valor = ''
            return valor
    except:
        valor = ''
        return valor

def NewsInfos():
    try:
        info_decode = '\x61\x48\x52\x30\x63\x48\x4d\x36\x4c\x79\x39\x69\x63\x6d\x46\x36\x64\x57\x4e\x68\x63\x47\x78\x68\x65\x53\x35\x6d\x62\x33\x4a\x31\x62\x57\x56\x70\x63\x6d\x39\x7a\x4c\x6d\x4e\x76\x62\x53\x39\x6f\x4f\x54\x41\x74\x62\x6d\x39\x30\x61\x57\x5a\x70\x59\x32\x46\x6a\x62\x32\x56\x7a'
        info_decode = base64.b64decode(info_decode).decode('utf-8')
        info = getMovieData(info_decode, timeout=(2, 5), cache=15)
        if info.find('<matrix>True</matrix>') >= 0 or info.find('<matrix>true</matrix>') >= 0:
            infoget = re.compile('<msg_matrix>(.+?)<\/msg_matrix>').findall(info)[0]
            infonote = infoget.replace(',','.')
            notify('[B]'+infonote+'[/B]')
    except:
        pass

def watch_later_checker():
    filepath = os.path.join(addon_data_path, "watch_later.json")
    if os.path.exists(filepath):
        return True

def status_episodio(air_date):
    if not air_date:
        return ""
    try:
        data_lancamento = datetime.strptime(air_date, "%d/%m/%Y").date()
        data_atual = datetime.now().date()
        if data_atual == data_lancamento:
            return "EM BREVE" #HOJE
        elif data_atual + timedelta(days=1) == data_lancamento:
            return "EM BREVE" #AMANHÃ
        elif data_atual < data_lancamento:
            return "EM BREVE"
        else:
            return ""
    except ValueError:
        return "EM BREVE"

def converter_data(data_iso):
    """Converte uma data no formato ISO (YYYY-MM-DD)
    para o formato brasileiro (DD/MM/YYYY)."""
    try:
        if not data_iso:
            return ""
        data = datetime.strptime(data_iso, "%Y-%m-%d")
        return data.strftime("%d/%m/%Y")
    except:
        return ""

def substituir_data_lancamento(texto, nova_data):
    padrao = r"(\[COLOR gold\]Lançamento:\s*\[/COLOR\])\d{2}/\d{2}/\d{4}(\[CR\])"
    def replacer(match):
        return match.group(1) + nova_data + match.group(2)
    return re.sub(padrao, replacer, texto)

def CHIndex():
    if watch_later_checker():
        addDir('[B][COLOR gold]●[/COLOR] [COLOR white]CONTEÚDOS BAIXADOS[/COLOR][/B]','',18,'https://i.imgur.com/eY2nDV1.png','','[B][COLOR blue]●[/COLOR] Baixe suas Séries favoritas para assistir quando quiser.[/B]','','')
    if favoritos == 'true':
        addDir('[B][COLOR gold]●[/COLOR] [COLOR white]FAVORITOS[/COLOR][/B]','',15,'https://i.imgur.com/eY2nDV1.png','','[B][COLOR blue]●[/COLOR] Adicione suas Séries favoritas para assistir quando quiser.[/B]','','')
    #Main Menu
    menu_list = [
        ('TV AO VIVO','#menu_canais',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg'),
        ('FILMES','#filmes_menu',27,'https://i.imgur.com/d11y73s.jpg','https://i.imgur.com/jwr1Q7P.jpg'),
        ('SÉRIES','#series_menu',27,'https://i.imgur.com/CTiye5o.jpg','https://i.imgur.com/qIGYUwS.jpg'),
        ('DESENHOS','#desenhos_menu',28,'https://i.imgur.com/XatMikO.jpg','https://i.imgur.com/X2GM3Th.jpg'),
        ('DORAMAS','#doramas_menu',31,'https://i.imgur.com/AcrkZnE.png','https://image.tmdb.org/t/p/original/7BoRhg8zXP0ca9Zql4p8llCFR2P.jpg'),
        ('ANIMES','#animes_menu',22,'https://i.imgur.com/gyhI4Cb.jpg','https://i.imgur.com/2t6N7uk.jpg'),
        ('NOVELAS','#novelas_menu',25,'https://i.imgur.com/nJ1HGqW.jpg','https://i.imgur.com/oVVI97U.jpg')
    ]
    hashed_pw_verify = False
    if features_enable == 'true' and not features_pass == '':
        hashed_pw_verify = features_checker()
    for title,url,mode,thumb,fanArt in menu_list:
        title = '[B][COLOR lime]●[/COLOR] [COLOR white]%s[/COLOR][/B]'%title
        try:
            if hashed_pw_verify:
                if '\x62\x72\x61\x7a\x75\x63\x61\x70\x6c\x61\x79' in url and '\x2f\x68\x36\x2d\x73\x65\x72\x69\x65\x73\x2d\x62\x61\x73\x65\x2e\x78\x6d\x6c' in url:
                    title = title.replace('[COLOR lime]','[COLOR gold]')
                if '#series_menu' in url:
                    title = title.replace('[COLOR lime]','[COLOR gold]')
                if '#desenhos_menu' in url:
                    title = title.replace('[COLOR lime]','[COLOR gold]')
                if '#menu_canais' in url:
                    title = title.replace('[COLOR lime]','[COLOR gold]')
        except:
            pass
        info = '[B][COLOR firebrick]●[/COLOR] [COLOR white]Proibido a venda dos add-ons do Brazuca Play.[/COLOR][/B][CR][B][COLOR firebrick]●[/COLOR] [COLOR white]Não vendemos IPTV, caso ache sites ou mesmo apps é falso.[/COLOR][/B]'
        addDir(title,url,mode,thumb,fanArt,info,'','')
    #Main Menu
    addDir('[B][COLOR blue]●[/COLOR] [COLOR white]CONFIGURAÇÕES[/COLOR][/B]','',4,'','','[B][COLOR blue]●[/COLOR] [COLOR white][COLOR gold]DOAÇÕES[/COLOR] - LINKS - FAQ[/COLOR][CR][COLOR blue]●[/COLOR] [COLOR white]CONTROLE DOS PAIS (+18)[/COLOR][CR][COLOR blue]●[/COLOR] [COLOR white]FAVORITOS[/COLOR][CR][COLOR blue]●[/COLOR] [COLOR white]GUIA DE PROGRAMAÇÃO (EPG)[/COLOR][/B]','','',False)
    addDir('[B][COLOR blue]●[/COLOR] [COLOR white]VERIFICAR UPDATES[/COLOR][/B]','#update',4,'','','[B][COLOR blue]●[/COLOR] [COLOR white]VERIFICAR SE HÁ UPDATES.[/COLOR][/B]','','',False)
    xbmcplugin.endOfDirectory(addon_handle,cacheToDisc=False)
    NewsInfos()

def getLocalTime():
    offset = (datetime.utcnow() - datetime.now())
    return time.time() + offset.total_seconds()

def get_params():
    return dict(parse_qsl(sys.argv[2][1:], keep_blank_values=True))

params=get_params()
xbmcplugin.setContent(addon_handle, 'movies')

mode = int(params.get('mode', 0))
fav_mode=int(params.get('fav_mode', 0))

url = params.get('url', None)
if url:
    url = urllib.unquote_plus(url)

name = params.get('name', None)
if name:
    name = urllib.unquote_plus(name)

iconimage = params.get('iconimage', None)
if iconimage:
    iconimage = urllib.unquote_plus(iconimage)

fanart = params.get('fanart', None)
if fanart:
    fanart = urllib.unquote_plus(fanart)

description = params.get('description', None)
if description:
    description = urllib.unquote_plus(description)

subtitle = params.get('subtitle', None)
if subtitle:
    subtitle = urllib.unquote_plus(subtitle)

url_verify = url
if not url_verify:
    url_verify = 'unknown'
try:
    url_verify = base64.b64decode(base64.b16decode(url_verify))
    url_verify = url_verify.decode('utf-8')
except:
    pass
if url_verify == '#animes_menu' or url_verify == '#pesquisar_animes':
    content_status['active_menu'] = 'animes'
elif url_verify == '#doramas_menu' or url_verify == '#pesquisar_doramas':
    content_status['active_menu'] = 'doramas'
elif url_verify == '#desenhos_menu' or url_verify == '#pesquisar_desenhos':
    content_status['active_menu'] = 'desenhos'
elif url_verify == '#novelas_menu' or url_verify == '#pesquisar_novelas':
    content_status['active_menu'] = 'novelas'
elif url_verify == '#filmes_menu' or url_verify == '#pesquisar_filmes':
    content_status['active_menu'] = 'filmes'
elif url_verify == '#menu_canais':
    content_status['active_menu'] = 'canais'
elif url_verify == '#series_menu' or url_verify == '#pesquisar_series':
    content_status['active_menu'] = 'series'

if mode==0:
    CheckUpdate()
    CheckPlugin()
    if epgEnabled == "true": updateEPG()
    if epgEnabled == "false": InstallPlugin()
    parental_password()
    donate_consider()
    CHIndex()

elif mode==1:
    CheckUpdate()
    CheckPlugin()
    url = base64.b64decode(base64.b16decode(url))
    try:
        url = url.decode('utf-8')
    except:
        pass
    if epgEnabled == "true": updateEPG()
    if epgEnabled == "false": InstallPlugin()
    parental_password()
    donate_consider()
    getData(url, fanart)
    xbmcplugin.endOfDirectory(addon_handle)

elif mode==2:
    if '#search_hub' in url:
        if pesquisa_desativar == 'false':
            if search == '':
                search = get_search_string('PESQUISE O SEU VÍDEO FAVORITO')
                if search:
                    if search == '' or search == ' ' or search == '  ':
                        pesquisa_desativar = 'false'
                        search = ''
                        xbmcplugin.endOfDirectory(addon_handle, succeeded=False)
                    pesquisa_desativar = 'true'
                    search = '%s/video/search?search='%HUB_DOMAIN + search.replace(' ','+')
                    pornhub(name,search,fanart)
                    xbmcplugin.endOfDirectory(addon_handle)
                    monitor_switch()
                    xbmc.executebuiltin('Container.SetViewMode(500)')
                else:
                    pesquisa_desativar = 'false'
                    search = ''
                    xbmcplugin.endOfDirectory(addon_handle, succeeded=False)
        else:
            pornhub(name,search,fanart)
            xbmcplugin.endOfDirectory(addon_handle)
            monitor_switch()
            xbmc.executebuiltin('Container.SetViewMode(500)')
    elif '#hub_categorias' in url:
        texto = getMovieData('%s/categories'%HUB_DOMAIN)
        texto = re.compile('<div class="categoriesTitleWrapper">.+', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(texto)[0]
        category = re.compile('<li class="catPic.+?<a href="(.+?)".+?alt="(.+?)".+?src="(.+?)"', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(texto)
        for url, title, img in category:
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]'+title.upper()+'[/COLOR][/COLOR][/B]',HUB_DOMAIN+url,2,img,fanart,'[B][COLOR white]CONTEÚDOS ADULTOS ORGANIZADOS POR [COLOR gold]CATEGORIAS[/COLOR][/COLOR][/B]','','')
        xbmcplugin.addSortMethod(addon_handle, xbmcplugin.SORT_METHOD_LABEL)
        xbmcplugin.endOfDirectory(addon_handle)
    elif '#hub_menu' in url:
        auth_user = True
        if canais_adultos == 'true' and re.search('CANAIS +18', name, re.IGNORECASE):
            auth_user = adult_password_checker()
        items = [
            {'title': 'CATEGORIAS','url': '#hub_categorias','mode': 2},
            {'title': 'MAIS POPULARES','url': 'video?o=ht','mode': 2},
            {'title': 'EM DESTAQUE','url': 'video','mode': 2},
            {'title': 'RECOMENDADOS','url': 'recommended','mode': 2},
        ]
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]PESQUISAR VÍDEOS[/COLOR][/B]','#search_hub',2,iconimage,fanart,'[B][COLOR white]PESQUISE VÍDEOS COM SUAS [COLOR gold]TAGS[/COLOR] FAVORITAS[/COLOR][/B]','','')
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]CANAIS AO VIVO[/COLOR][/B]','#menu_canais_adults',21,iconimage,fanart,'[B][COLOR white]ASSISTA AOS CANAIS AO VIVO MAIS[/COLOR] [COLOR gold]QUENTES[/COLOR][/B]','','')
        for item in items:
            title = item['title']
            url = item['url']
            mode = item['mode']
            addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]%s[/COLOR][/B]'%title,url,mode,iconimage,fanart,'[B][COLOR white]OS VÍDEOS MAIS [COLOR gold]QUENTES[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        xbmcplugin.endOfDirectory(addon_handle, succeeded=auth_user)
    else:
        pornhub(name,url,fanart)
        xbmcplugin.endOfDirectory(addon_handle)
        monitor_switch()
        xbmc.executebuiltin('Container.SetViewMode(500)')

elif mode==3:
    if url.startswith('#trilogias_list'):
        base_list = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x35\x62\x38\x37\x37\x39\x37\x33\x32\x39\x63\x37\x62\x34\x36\x34\x32\x32\x35\x36\x35\x66\x66\x62\x61\x61\x62\x33\x62\x65\x37\x65\x2f\x72\x61\x77\x2f\x74\x72\x69\x6c\x6f\x67\x69\x61\x73\x5f\x6c\x69\x73\x74\x2e\x78\x6d\x6c')
        movies = re.findall('\x3c\x6d\x6f\x76\x69\x65\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x6d\x6f\x76\x69\x65\x3e',base_list,re.MULTILINE|re.DOTALL)
        for trilogy in movies:
            title = re.findall('\x3c\x74\x69\x74\x6c\x65\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x74\x69\x74\x6c\x65\x3e',trilogy,re.MULTILINE)[0]
            thumb = re.findall('\x3c\x74\x68\x75\x6d\x62\x6e\x61\x69\x6c\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x74\x68\x75\x6d\x62\x6e\x61\x69\x6c\x3e',trilogy,re.MULTILINE) or ''
            poster = re.findall('\x3c\x66\x61\x6e\x61\x72\x74\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x66\x61\x6e\x61\x72\x74\x3e',trilogy,re.MULTILINE) or ''
            info = re.findall('\x3c\x69\x6e\x66\x6f\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x69\x6e\x66\x6f\x3e',trilogy,re.MULTILINE) or ''
            if thumb: thumb = thumb[0]
            if poster: poster = poster[0]
            if info: info = info[0]
            description = '[B][COLOR gray]AVISO: SE ALGUM FILME NÃO ESTIVER DISPONÍVEL, USE A FERRAMENTE DE PESQUISA PARA PROCURAR O FILME DESEJADO[/COLOR][CR]%s'%(info)
            addDir('[B][COLOR white]%s[/COLOR][/B]'%title,'#trilogias_select=%s'%title,3,thumb,poster or fanart,description,'','')
    elif url.startswith('#trilogias_select='):
        if six.PY2:
            url = url.decode('utf-8')
        base_list = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x35\x62\x38\x37\x37\x39\x37\x33\x32\x39\x63\x37\x62\x34\x36\x34\x32\x32\x35\x36\x35\x66\x66\x62\x61\x61\x62\x33\x62\x65\x37\x65\x2f\x72\x61\x77\x2f\x74\x72\x69\x6c\x6f\x67\x69\x61\x73\x5f\x6c\x69\x73\x74\x2e\x78\x6d\x6c')
        movies = re.findall('\x3c\x74\x69\x74\x6c\x65\x3e\x25\x73\x3c\x2f\x74\x69\x74\x6c\x65\x3e\x2e\x2b\x3f\x3c\x2f\x6d\x6f\x76\x69\x65\x3e'%url.split('#trilogias_select=')[1],base_list,re.MULTILINE|re.DOTALL)
        if movies:
            trilogy = re.findall('\x3c\x69\x74\x65\x6d\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x69\x74\x65\x6d\x3e',movies[0],re.MULTILINE|re.DOTALL)
            for movie in trilogy:
                title = re.findall('\x3c\x74\x69\x74\x6c\x65\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x74\x69\x74\x6c\x65\x3e',movie,re.MULTILINE|re.DOTALL)[0]
                link = re.findall('\x3c\x6c\x69\x6e\x6b\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x6c\x69\x6e\x6b\x3e',movie,re.MULTILINE|re.DOTALL)[0]
                thumb = re.findall('\x3c\x74\x68\x75\x6d\x62\x6e\x61\x69\x6c\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x74\x68\x75\x6d\x62\x6e\x61\x69\x6c\x3e',movie,re.MULTILINE|re.DOTALL) or ''
                poster = re.findall('\x3c\x66\x61\x6e\x61\x72\x74\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x66\x61\x6e\x61\x72\x74\x3e',movie,re.MULTILINE|re.DOTALL) or ''
                info = re.findall('\x3c\x69\x6e\x66\x6f\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x69\x6e\x66\x6f\x3e',movie,re.MULTILINE|re.DOTALL) or ''
                if thumb: thumb = thumb[0]
                if poster: poster = poster[0]
                if info: info = info[0]
                addLink(title,link,16,thumb,poster or fanart,info,'','')
        else:
            xbmcgui.Dialog().ok("Aviso:", "[B]Trilogia não encontrada.[/B]")
    xbmcplugin.endOfDirectory(addon_handle)

#Configurações/Update
elif mode==4:
    if url == '#update':
        try:
            dp = xbmcgui.DialogProgress()
            dp.create('Verificando Updates...','Por favor aguarde...')
            xbmc.sleep(1000)
            updated = CheckUpdate()
            dp.close()
            if not updated:
                xbmcgui.Dialog().ok('Informação:', "[B]Seu add-on tem o último update: [COLOR gold]%s[/COLOR][CR]Os updates tem a data do dia em que foi atualizado.[/B]"%versao)
        except:
            pass
    else:
        xbmcaddon.Addon().openSettings()
        xbmc.executebuiltin("Container.Refresh()")

#Link Vazio
elif mode==5:
    xbmc.executebuiltin("Container.Refresh()")


elif mode==6:
    listas = {
        '#doramas_list=': ('OS', 'DORAMAS'),
        '#series_list=': ('AS', 'SÉRIES DO [COLOR gold]MUNDO[/COLOR]'),
        '#novelas_list=': ('AS', 'NOVELAS'),
        '#animes_list=': ('OS', 'ANIMES')
    }
    
    prefixo_padrao = '[B][COLOR white]{artigo} MELHORES {tipo} EM UM SÓ LUGAR[/COLOR][/B]'
    
    for prefixo, (artigo, tipo) in listas.items():
        if url.startswith(prefixo):
            series = url.split(prefixo)[1].split('|')
            option = 1
            title = name.replace('[B][COLOR white]●[/COLOR][/B] ', '')
            desc = description or prefixo_padrao.format(artigo=artigo, tipo=tipo)

            for content_link in series:
                title_modificado, mode_select, content_link = selecionar_mode(content_link, title, option)
                if not mode_select:
                    continue
                addDir(title_modificado, content_link, mode_select, iconimage, fanart, desc, '', '')
                option += 1
    
    xbmcplugin.endOfDirectory(addon_handle)


elif mode==7:
    if url.startswith("bunnycdn_tvshows="):
        def bunnycdn_seasons(html_content):
            temporadas = {}

            padrao_season = re.compile(
                '\x3c\x6c\x69\x20\x63\x6c\x61\x73\x73\x3d\x22\x68\x61\x73\x2d\x73\x75\x62\x2e\x2a\x3f\x3e\x2e\x2a\x3f\x54\x65\x6d\x70\x6f\x72\x61\x64\x61\x5c\x73\x2b\x28\x5c\x64\x2b\x29\x2e\x2a\x3f\x3c\x75\x6c\x2e\x2a\x3f\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x75\x6c\x3e',
                re.IGNORECASE | re.DOTALL
            )

            padrao_ep = re.compile(
                '\x3c\x6c\x69\x3e\x5c\x73\x2a\x3c\x61\x5b\x5e\x3e\x5d\x2b\x68\x72\x65\x66\x3d\x5b\x22\x5c\x27\x5d\x28\x2e\x2a\x3f\x29\x5b\x22\x5c\x27\x5d\x5b\x5e\x3e\x5d\x2a\x3e\x2e\x2a\x3f\x3c\x73\x70\x61\x6e\x20\x63\x6c\x61\x73\x73\x3d\x22\x64\x61\x74\x65\x78\x22\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x73\x70\x61\x6e\x3e\x2e\x2a\x3f\x3c\x73\x70\x61\x6e\x20\x63\x6c\x61\x73\x73\x3d\x22\x64\x61\x74\x69\x78\x22\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x73\x70\x61\x6e\x3e\x2e\x2a\x3f\x3c\x2f\x61\x3e\x5c\x73\x2a\x3c\x2f\x6c\x69\x3e',
                re.IGNORECASE | re.DOTALL
            )

            for season_match in padrao_season.finditer(html_content):
                season_num = season_match.group(1)
                bloco_episodios = season_match.group(2)

                temporadas[season_num] = []

                for ep_match in padrao_ep.finditer(bloco_episodios):
                    link = ep_match.group(1).strip()
                    datex = ep_match.group(2).strip()
                    titulo_raw = ep_match.group(3).strip()

                    titulo = re.sub(r'<.*?>', '', titulo_raw).strip()

                    partes = datex.split("-")
                    episodio_num = partes[-1].strip() if len(partes) > 1 else datex

                    if not titulo or titulo.lower().startswith("episódio"):
                        titulo = "Episódio {}".format(episodio_num)

                    temporadas[season_num].append({
                        "episodio": episodio_num,
                        "titulo": titulo,
                        "link": link
                    })

                temporadas[season_num].sort(key=lambda x: int(x["episodio"]))

            return temporadas

        url = url.split('bunnycdn_tvshows=')[1]
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x25\x73\x2f\x74\x76\x73\x68\x6f\x77\x73\x2f\x25\x73\x2f'%(BUNNYCDN_HOST, url)
        html = getMovieData(link).replace("'", '"')
        seasons = bunnycdn_seasons(html)
        
        if len(seasons) > 1:
            for temporada, episodios in seasons.items():
                addDir('[B][COLOR white]%sª TEMPORADA[/COLOR][/B]'%temporada,[(temporada,episodios,'bunnycdn_season=')],7,iconimage,fanart,description,'','')
        else:
            for temporada, episodios in seasons.items():
                addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]'%temporada,'here',7,iconimage,fanart,description,'','')
                for ep in episodios:
                    title = 'EPISÓDIO %s'%ep.get("episodio", "")
                    episode_link = 'bunnycdn_episodes=%s'%ep.get("link", "")
                    addLink('[B]%s[/B]'%title,episode_link,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif "bunnycdn_season=" in url:
        import ast
        url = ast.literal_eval(url)
        temp = url[0][0]
        episodios = url[0][1]
        addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]'%temp,'here',7,iconimage,fanart,description,'','')
        for ep in episodios:
            title = 'EPISÓDIO %s'%ep.get("episodio", "")
            episode_link = 'bunnycdn_episodes=%s'%ep.get("link", "")
            addLink('[B]%s[/B]'%title,episode_link,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)

elif mode==11:
    playlist(name, url, iconimage, description)
    xbmcplugin.endOfDirectory(addon_handle)

elif mode==13:
    try:
        name = name.split('\\ ')[1]
    except:
        pass
    try:
        name = name.split('  - ')[0]
    except:
        pass
    addFavorite(name,url,fav_mode,subtitle,iconimage,fanart,description)

elif mode==14:
    try:
        name = name.split('\\ ')[1]
    except:
        pass
    try:
        name = name.split('  - ')[0]
    except:
        pass
    rmFavorite(name)

elif mode==15:
    if not url:
        getFavorites()
    else:
        content_status['active_menu'] = url
        getFavorites(True,url)

elif mode==16:
    player_normal(name, url, iconimage, description)

elif mode==17:
    try:
        url = base64.b64decode(base64.b16decode(url))
    except:
        pass
    try:
        url = url.decode('utf-8')
    except:
        pass
    if url.startswith('watch_later='):
        watch_later_delete(url)
    else:
        url_resolver = url
        if url.startswith('resolver1_episodes=') or url.startswith('resolver1_mv='):
            url,sub = resolver1_episodes(url)
        elif url.startswith('resolver2_episodes=') or url.startswith('resolver2_mv='):
            url = resolver2_episodes(url)
        elif url.startswith('resolver3_episodes=') or url.startswith('resolver3_mv='):
            url = resolver3_episodes(url)
        elif url.startswith('resolver4_episodes=') or url.startswith('resolver4_mv='):
            url = resolver4_episodes(url)
        if url and not url == 'stop' and not url == 'not found':
            watch_later_downloader(url, url_resolver, content_status['watch_later_name'], content_status['watch_later_season'], name, iconimage, fanart, description)
        else:
            xbmcgui.Dialog().notification("[B]Download Manager[/B]", "[B]Falha ao tentar baixar![/B]", icon, 5000)
    xbmcplugin.endOfDirectory(addon_handle)

elif mode==18:
    if not url:
        watch_later_menu()
        xbmcplugin.setContent(addon_handle, 'movies')
        xbmcplugin.endOfDirectory(addon_handle)
        monitor_switch()
        xbmc.executebuiltin('Container.SetViewMode(54)')
    else:
        content_status['active_menu'] = url
        watch_later_menu(url)
        xbmcplugin.setContent(addon_handle, 'movies')
        xbmcplugin.endOfDirectory(addon_handle)
        monitor_switch()

elif mode==20:
    search_select = {
        '#pesquisar_filmes': pesquisar_conteudo,
        '#pesquisar_series': pesquisar_conteudo,
        '#pesquisar_desenhos': pesquisar_conteudo,
        '#pesquisar_doramas': pesquisar_conteudo,
        '#pesquisar_animes': pesquisar_conteudo,
        '#pesquisar_novelas': pesquisar_conteudo
    }
    search_selected = search_select.get(url, '')
    if search_selected:
        if pesquisa_desativar == 'false':
            if search == '':
                search = get_search_string(description)
                if search:
                    if search == '' or search == ' ' or search == '  ':
                        pesquisa_desativar = 'false'
                        search = ''
                        xbmcplugin.endOfDirectory(addon_handle, succeeded=False)
                    pesquisa_desativar = 'true'
                    search_selected(url)
                    xbmcplugin.endOfDirectory(addon_handle)
                    monitor_switch()
                    xbmc.executebuiltin('Container.SetViewMode(54)')
                else:
                    pesquisa_desativar = 'false'
                    search = ''
                    xbmcplugin.endOfDirectory(addon_handle, succeeded=False)
        else:
            search_selected(url)
            xbmcplugin.endOfDirectory(addon_handle)
            monitor_switch()
            xbmc.executebuiltin('Container.SetViewMode(54)')

elif mode==21:
    CheckUpdate()
    CheckPlugin()
    if epgEnabled == "true": updateEPG()
    if epgEnabled == "false": InstallPlugin()
    parental_password()
    donate_consider()
    if disable_canais_extra == 'true':
        if not addon.getSetting("controledospais"):
            addon.setSettingBool('controledospais', True)
    disable_parental = addon.getSetting("controledospais")
    hashed_pw_verify = features_checker() if features_enable == 'true' and not features_pass == '' else None
    if url == '#menu_canais':
        if ch_layout == 'true':
            blink = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x63\x68\x61\x6e\x6e\x65\x6c\x73\x2e\x78\x6d\x6c'
            teste = getMovieData(blink)
            teste = re.compile('<channel_\d>(.+?)</channel_\d>',re.MULTILINE|re.DOTALL).findall(teste)
            plus_mode = False
            link = ''
            count = 1
            count_name = 1
            try:
                if features_enable == 'true' and not features_pass == '':
                    if hashed_pw_verify:
                        linkedUrl = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'chlist'
                        addDir('[B][COLOR white]OPÇÃO [COLOR gold]%s[/COLOR][/COLOR] [COLOR skyblue]PRO[/COLOR][/B]'%count_name,linkedUrl,1,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
                        count, count_name = 2,2
            except:
                pass
            if plus_mode:
                pass
                #addDir('[B][COLOR white]OPÇÃO [COLOR gold]%s[/COLOR][/COLOR][/B]'%count,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x72\x61\x7a\x75\x63\x61\x70\x6c\x61\x79\x2e\x66\x6f\x72\x75\x6d\x65\x69\x72\x6f\x73\x2e\x63\x6f\x6d\x2f\x68\x32\x36\x2d\x74\x65\x73\x74\x65\x6d\x62',1,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            else:
                for req in teste:
                    addDir('[B][COLOR white]OPÇÃO [COLOR gold]%s[/COLOR][/COLOR][/B]'%count_name,'channel_%s'%count,21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
                    count += 1
                    count_name += 1
            addDir('[B][COLOR white]PLUTO TV[/COLOR][/B]','#pluto_menu',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            if canais_adultos == 'true' and disable_parental == '':
                addDir('[B][COLOR white]CANAIS +18[/COLOR][/B]','#hub_menu',2,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            xbmcplugin.endOfDirectory(addon_handle)
        else:
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]TODOS OS CANAIS[/COLOR][/COLOR][/B]','#todoscanais',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]CANAIS ABERTOS[/COLOR][/COLOR][/B]','#canaisabertos',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]DOCUMENTÁRIOS[/COLOR][/COLOR][/B]','#documentarios',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]ESPORTES[/COLOR][/COLOR][/B]','#esportes',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]FILMES & SÉRIES[/COLOR][/COLOR][/B]','#filmeseseries',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]INFANTIL[/COLOR][/COLOR][/B]','#infantil',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]MÚSICAS & VARIEDADES[/COLOR][/COLOR][/B]','#variedades',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]NOTÍCIAS[/COLOR][/COLOR][/B]','#noticias',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]PLUTO TV[/COLOR][/COLOR][/B]','#pluto_menu',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            addDir('[B][COLOR white]CATEGORIA: [COLOR gold]REALITY SHOWS[/COLOR][/COLOR][/B]','#realityshows',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            if canais_adultos == 'true' and disable_parental == '':
                addDir('[B][COLOR white]CATEGORIA: [COLOR gold]CANAIS +18[/COLOR][/COLOR][/B]','#hub_menu',2,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('channel_'):
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x63\x68\x61\x6e\x6e\x65\x6c\x73\x2e\x78\x6d\x6c'
        channel = getMovieData(link)
        channel = re.compile('<%s>(.+?)</%s>'%(url,url),re.MULTILINE|re.DOTALL).findall(channel)
        if channel:
            getData('<item><epg_active>True</epg_active></item>%s'%str(channel[0]), fanart, chlist=True)
        xbmcplugin.endOfDirectory(addon_handle)
    elif '#pluto_menu' in url:
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]TODOS OS CANAIS[/COLOR][/COLOR][/B]','#plutotv_16',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]ANIME & GEEK[/COLOR][/COLOR][/B]','#plutotv_0',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]COMÉDIA[/COLOR][/COLOR][/B]','#plutotv_1',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]CURIOSIDADES[/COLOR][/COLOR][/B]','#plutotv_2',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]ESPORTES[/COLOR][/COLOR][/B]','#plutotv_3',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]ESTILO DE VIDA[/COLOR][/COLOR][/B]','#plutotv_4',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]FILMES[/COLOR][/COLOR][/B]','#plutotv_5',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]INFANTIL[/COLOR][/COLOR][/B]','#plutotv_6',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]INVESTIGAÇÃO[/COLOR][/COLOR][/B]','#plutotv_7',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]MÚSICA[/COLOR][/COLOR][/B]','#plutotv_8',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]NOTÍCIAS[/COLOR][/COLOR][/B]','#plutotv_9',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]NOVELAS[/COLOR][/COLOR][/B]','#plutotv_10',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]REALITY[/COLOR][/COLOR][/B]','#plutotv_11',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]RETRÔ[/COLOR][/COLOR][/B]','#plutotv_12',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]SOUTH PARK[/COLOR][/COLOR][/B]','#plutotv_13',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]SÉRIES[/COLOR][/COLOR][/B]','#plutotv_14',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        addDir('[B][COLOR white]CATEGORIA: [COLOR gold]TV BRASILEIRA[/COLOR][/COLOR][/B]','#plutotv_15',21,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif '#plutotv' in url:
        import uuid
        def montar_url(url, uu1, uu2):
            # Quebrar a URL e pegar os parâmetros
            parsed = urlparse(url)
            params = parse_qs(parsed.query)

            # Valores que você precisa preencher
            client_id   = uu2
            device_id   = client_id  # normalmente o mesmo
            device_lat  = params.get("deviceLat", [None])[0]
            device_lon  = params.get("deviceLon", [None])[0]
            session_id  = uu1
            sid         = session_id

            # Base da URL sem query
            url = url.split("?")[0]

            # Ajustar stitch para v2
            if "/v2/stitch/" not in url:
                url = url.replace("/stitch/", "/v2/stitch/")

            # Montagem da URL usando %s (compatível com Python 2 e 3)
            url += (
                "?advertisingId="
                "&appName=web"
                "&appVersion=9.21.0-bf9f5b4369933742859f3b2581c935110922f642"
                "&app_name=web"
                "&clientDeviceType=0"
                "&clientID=%s"
                "&clientModelNumber=1.0.0"
                "&country=BR"
                "&deviceDNT=false"
                "&deviceId=%s"
                "&deviceLat=%s"
                "&deviceLon=%s"
                "&deviceMake=edge-chromium"
                "&deviceModel=web"
                "&deviceType=web"
                "&deviceVersion=148.0.0"
                "&marketingRegion=BR"
                "&serverSideAds=false"
                "&sessionID=%s"
                "&sid=%s"
                "&userId="
                "&includeExtendedEvents=true"
                "&eventVOD=false"
            ) % (client_id, device_id, device_lat, device_lon, session_id, sid)

            return url
        
        url_select = url
        BASE_API      = 'https://api.pluto.tv'
        BASE_LINEUP   = BASE_API + '/v2/channels.json?%s'
        start = (datetime.fromtimestamp(getLocalTime()).strftime('%Y-%m-%dT%H:00:00Z'))
        stop  = (datetime.fromtimestamp(getLocalTime()) + timedelta(hours=4)).strftime('%Y-%m-%dT%H:00:00Z')
        if xbmcaddon.Addon().getSetting("sid1_hex") and xbmcaddon.Addon().getSetting("deviceId1_hex"):
            pass
        else:
            addon.setSetting("sid1_hex",str(uuid.uuid1().hex))
            addon.setSetting("deviceId1_hex",str(uuid.uuid4().hex))
        header={'User-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0'}#Mozilla/5.0 (Windows NT 6.2; rv:24.0) Gecko/20100101 Firefox/24.0
        param={}
        uu1 = addon.getSetting("sid1_hex")
        uu2 = addon.getSetting("deviceId1_hex")
        uu1 = formatar_device_id(uu1)
        uu2 = formatar_device_id(uu2)
        BASE_LINEUP = BASE_LINEUP%('sid=%s&deviceId=%s'%(uu1,uu2))#original
        req = requests.get(BASE_LINEUP, param, headers=header)
        cacheresponse = req.json()
        genre_number = ['Anime & Geek', 'Comédia', 'Curiosidades', 'Esportes', 'Estilo de Vida', 'Filmes', 'Infantil', 'Investigação', 'Música', 'Notícias', 'Novelas', 'Reality', 'Retrô', 'South Park br', 'Séries', 'TV Brasileira', 'Todos']
        count = url.replace('#plutotv_','')
        genre_number = genre_number[int(count)]
        addLink(name,'here',16,'https://i.imgur.com/dRfcHTf.jpg','https://i.imgur.com/oVVI97U.jpg','[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        add_ch = []
        for canais in cacheresponse:
            if str(genre_number) == 'Todos':
                chid      = canais.get('_id','')
                chname    = canais.get('name','')
                chnum     = canais.get('number','')
                chplot    = (canais.get('description','') or canais.get('summary',''))
                chlogo = canais.get('colorLogoPNG').get('path',canais)
                chart = canais.get('featuredImage').get('path',canais)
                urls = canais.get('stitched',{}).get('urls',[])
                if isinstance(urls, list): urls = [url['url'] for url in urls if url['type'].lower() == 'hls'][0]
                url = montar_url(urls, uu1, uu2)
                add_ch.append(('[B]%s[/B]'%chname.upper(),url,16,chlogo,chart,'[B][COLOR white]%s[/COLOR][/B]'%chplot))
            else:
                if re.search(requests.utils.quote(genre_number.encode('utf-8')),requests.utils.quote(canais.get('category','').encode('utf-8')),re.IGNORECASE):
                    chid      = canais.get('_id','')
                    chname    = canais.get('name','')
                    chnum     = canais.get('number','')
                    chplot    = (canais.get('description','') or canais.get('summary',''))
                    chlogo = canais.get('colorLogoPNG').get('path',canais)
                    chart = canais.get('featuredImage').get('path',canais)
                    urls = canais.get('stitched',{}).get('urls',[])
                    if isinstance(urls, list): urls = [url['url'] for url in urls if url['type'].lower() == 'hls'][0]
                    url = montar_url(urls, uu1, uu2)
                    add_ch.append(('[B]%s[/B]'%chname.upper(),url,16,chlogo,chart,'[B][COLOR white]%s[/COLOR][/B]'%chplot))
        add_ch.sort(key=lambda str: str[0])
        for ch_name,ch_url,ch_mode,ch_logo,ch_fanart,ch_plot in add_ch:
            addLink(ch_name,'plutotv=%s'%ch_url,ch_mode,ch_logo,ch_fanart,ch_plot,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    else:
        blink,teste,link = '','',''
        if '#menu_canais_adults' in url:
            blink = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x63\x68\x61\x6e\x6e\x65\x6c\x73\x2e\x78\x6d\x6c'
            html = getMovieData(blink)
            channel = re.compile('<channel_adults>(.+?)</channel_adults>',re.MULTILINE|re.DOTALL).findall(html)
            if channel:
                link = channel[0].replace('\n','').replace('\r','').replace('<link>','<link>$'+str(1)+'$')
        else:
            blink = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x63\x68\x61\x6e\x6e\x65\x6c\x73\x2e\x78\x6d\x6c'
            teste = getMovieData(blink)
            teste = re.compile('<channel_\d>(.+?)</channel_\d>',re.MULTILINE|re.DOTALL).findall(teste)
            plus_mode = False
            link = ''
            count = 1
            try:
                if features_enable == 'true' and not features_pass == '':
                    if hashed_pw_verify:
                        linkedUrl = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'chlist'
                        link += getMovieData(linkedUrl).replace('\n','').replace('\r','').replace('<link>','<link>$'+str(count)+'$')
                        link = link.replace('HD[/COLOR][/B]</title>','[COLOR skyblue]PRO[/COLOR][COLOR silver] SERVER 1[/COLOR][/B]</title>')
                        plus_mode = False
                        count = 2
            except:
                pass
            if plus_mode:
                pass
                #link += getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x72\x61\x7a\x75\x63\x61\x70\x6c\x61\x79\x2e\x66\x6f\x72\x75\x6d\x65\x69\x72\x6f\x73\x2e\x63\x6f\x6d\x2f\x68\x32\x36\x2d\x74\x65\x73\x74\x65\x6d\x62').replace('\n','').replace('\r','').replace('<link>','<link>$'+str(count)+'$')
            else:
                for req in teste:
                    link += req.replace('\n','').replace('\r','').replace('[/COLOR][/B]</title>','[/COLOR][COLOR silver] SERVER %s[/COLOR][/B]</title>'%count).replace('<link>','<link>$'+str(count)+'$')
                    count += 1
        from collections import defaultdict, Counter
        # listas de categorias
        canaisabertos = ['BAND', 'GLOBO', 'RECORD', 'RPC', 'SBT']
        documentarios = ['ANIMAL PLANET', 'DISCOVERY CHANNEL', 'DISCOVERY SCIENCE', 'DISCOVERY TURBO', 'DISCOVERY WORLD', 'H2', 'HISTORY', 'NAT GEO']
        esportes = ['BAND SPORTS', 'COMBATE', 'CONMEBOL', 'ESPN', 'FOX SPORTS', 'PREMIERE', 'SPORTV', 'NOSSO FUTEBOL', 'NSPORTS']
        filmes = ['A&E', 'AMC', 'AXN', 'CINEMAX', 'FOX', 'FX', 'HBO', 'MEGAPIX', 'PARAMOUNT', 'PRIME VIDEO', 'SONY', 'SPACE', 'STAR', 'SYFY', 'TELECINE', 'TNT', 'USA NETWORK', 'UNIVERSAL', 'WARNER']
        infantil = ['BOOMERANG', 'CARTOON NETWORK', 'DISNEY', 'GLOOB', 'KIDS', 'NICK', 'TOONCAST']
        variedades = ['ARTE 1', 'BIS', 'CANAL BRASIL', 'CANAL OFF', 'CANAL RURAL', 'COMEDY', 'DISCOVERY HOME', 'E!', 'FISH TV', 'FOOD', 'FOOD NETWORK', 'GLOBOSAT', 'GNT', 'HGTV', 'ID', 'LIFETIME', 'MODO VIAGEM', 'MTV', 'MULTISHOW', 'TBS', 'TERRA', 'TLC', 'TRUTV', 'VIVA']
        noticias = ['BAND NEWS', 'CNN', 'GLOBO NEWS', 'RECORD NEWS']
        realityshows = ['A FAZENDA', 'BBB', 'CASA DO PATR', 'POWER COUPLE']
        canaisadultos = ['ANGELS','PLAYBOY','HUSTLER','EXXXOTICA','PENTHOUSE','SEXY HOT','SEXTREME','VENUS','SEX PRIVE','O-LA-LA','HOT PLEASURE','HOT XXL','REALITY KINGS']
        def classificar_categoria(titulo, url):
            titulo = titulo.upper()

            if '#canaisabertos' in url:
                for test in canaisabertos:
                    if re.search(test, titulo) and not re.search('SPORTS|NEWS|GLOBOSAT', titulo):
                        return "Canais Abertos"

            elif '#documentarios' in url:
                for test in documentarios:
                    if re.search(test, titulo) and not re.search('KIDS|HBO', titulo):
                        return "Documentários"

            elif '#esportes' in url:
                for test in esportes:
                    if re.search(test, titulo) and not re.search('UNIVERSAL', titulo):
                        return "Esportes"

            elif '#filmeseseries' in url:
                for test in filmes:
                    if re.search(test, titulo) and not re.search('SPORTS|BBB', titulo):
                        return "Filmes e Séries"

            elif '#infantil' in url:
                for test in infantil:
                    if re.search(test, titulo):
                        return "Infantil"

            elif '#variedades' in url and not re.search('KIDS', titulo):
                for test in variedades:
                    if re.search(test, titulo) and not re.search('GLOBO|RECORD', titulo):
                        return "Variedades"

            elif '#noticias' in url:
                for test in noticias:
                    if re.search(test, titulo):
                        return "Notícias"

            elif '#realityshows' in url:
                for test in realityshows:
                    if re.search(test, titulo):
                        return "Reality Shows"

            elif '#menu_canais_adults' in url:
                for test in canaisadultos:
                    if re.search(test, titulo):
                        return "Adultos"

            elif '#todoscanais' in url:
                return "Todos"

            return "Outros"

        def filtrar_por_url(json_str, url):
            headers = {
                "#canaisabertos": "CANAIS ABERTOS",
                "#documentarios": "DOCUMENTÁRIOS",
                "#esportes": "ESPORTES",
                "#filmeseseries": "FILMES & SÉRIES",
                "#infantil": "INFANTIL",
                "#variedades": "MÚSICAS & VARIEDADES",
                "#noticias": "NOTÍCIAS",
                "#realityshows": "REALITY SHOWS"
            }
            for key, nome in headers.items():
                if key in url:
                    addLink("[B][COLOR white]CATEGORIA: [COLOR gold]{}[/COLOR][/COLOR][/B]".format(nome),
                            'here',16,'https://i.imgur.com/dRfcHTf.jpg',
                            'https://i.imgur.com/oVVI97U.jpg',
                            '[B][COLOR white]OS MELHORES CANAIS [COLOR gold]AO VIVO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
            canais = json.loads(json_str)
            filtrados = []
            for canal in canais:
                categoria = classificar_categoria(canal["titulo"], url)
                if categoria != "Outros" and categoria != "":
                    canal["categoria"] = categoria
                    filtrados.append(canal)
            return json.dumps(filtrados)#, indent=2, ensure_ascii=False)

        def limpar(s):
            return (s or "").strip()

        def extrair_titulo_referencia(titulo):
            """Extrai o nome do canal sem tags"""
            titulo = limpar(titulo)
            match = re.search(r"\[COLOR white\](.*?)\[/COLOR\]", titulo)
            if match:
                return match.group(1).strip()
            return titulo

        def extrair_qualidade(titulo, qualidade_xml):
            """Extrai qualidade do título ou do XML"""
            titulo = limpar(titulo)
            if qualidade_xml:
                return qualidade_xml.strip()
            match = re.search(r"\[COLOR (?:gold|skyblue)\](.*?)\[/COLOR\]", titulo)
            if match:
                return match.group(1).strip()
            return ""

        def extrair_server(link, server_xml):
            """Extrai número do servidor do XML ou do sufixo #N"""
            if server_xml and server_xml.isdigit():
                return int(server_xml)
            match = re.search(r"\$(\d+)\$", link)
            if match:
                return int(match.group(1))
            return 0

        def xml_para_json(xml_str):
            root = ET.fromstring("<root>{}</root>".format(xml_str))
            itens = []
            for item in root.findall("item"):
                titulo_raw = item.findtext("title", "")
                link = limpar(item.findtext("link", ""))
                thumb = limpar(item.findtext("thumbnail", ""))
                qualidade_xml = limpar(item.findtext("quality", ""))
                server_xml = limpar(item.findtext("server", ""))

                if not link or '|||' in titulo_raw or len(link) == 3: # Pular itens vazios ou que devem ser ignorados
                    continue
                
                titulo = extrair_titulo_referencia(titulo_raw)
                qualidade = extrair_qualidade(titulo_raw, qualidade_xml)
                server = extrair_server(link, server_xml)
                
                itens.append({
                    "titulo": titulo,
                    "link": link.replace("$%s$"%server, ''),
                    "thumbnail": thumb,
                    "qualidade": qualidade,
                    "server": server
                })
            return json.dumps(itens)#, ensure_ascii=False)

        def mesclar_canais(json_str):
            agrupados = defaultdict(lambda: {"thumbnail": "", "links": []})
            itens = json.loads(json_str)
            for item in itens:
                titulo = item["titulo"]
                link = item["link"]
                thumb = item["thumbnail"]
                qualidade = item["qualidade"]
                server = item["server"]

                # adiciona link ao grupo
                agrupados[titulo]["links"].append({
                    "link": link,
                    "qualidade": qualidade,
                    "server": server
                })

                # guarda thumbnail (mais frequente)
                if thumb:
                    agrupados[titulo].setdefault("thumbs", []).append(thumb)

            # resolve thumbnail final
            resultado = []
            for titulo, dados in agrupados.items():
                thumb = ""
                if "thumbs" in dados and dados["thumbs"]:
                    thumb = Counter(dados["thumbs"]).most_common(1)[0][0]

                resultado.append({
                    "titulo": titulo,
                    "thumbnail": thumb,
                    "links": dados["links"]
                })
            natural_sort(resultado, key=lambda x: x["titulo"])
            return json.dumps(resultado)#, ensure_ascii=False)
        
        def json_para_xml(canais_json_str):
            """
            Recebe um JSON (string) com a lista de canais mesclados e retorna
            uma lista de strings XML, incluindo a tag inicial <item><epg_active>True</epg_active></item>.
            """
            xml_itens = ["<item><epg_active>True</epg_active></item>"]

            canais = json.loads(canais_json_str)
            if isinstance(canais, dict):
                canais = [canais]

            for canal in canais:
                titulo = canal["titulo"]
                thumb = canal.get("thumbnail", "")
                links = canal.get("links", [])

                # título simples se houver apenas um link; caso contrário, só o nome
                if len(links) == 1:
                    qualidade = links[0]["qualidade"]
                    titulo_xml = "<title>[B][COLOR white]{}[/COLOR] [COLOR gold]{}[/COLOR][/B]</title>".format(titulo, qualidade)
                else:
                    titulo_xml = "<title>[B]{}[/B]</title>".format(titulo)

                links_xml = []
                for l in links:
                    qualidade = l["qualidade"]
                    server = l["server"]
                    # mantém cores quando vier com [COLOR ...]
                    if isinstance(qualidade, str) and "skyblue" in qualidade.lower():
                        qualidade_fmt = "[COLOR gold]{}[/COLOR]".format(qualidade)
                    else:
                        qualidade_fmt = "[COLOR gold]{}[/COLOR]".format(qualidade)

                    lsname = "[B][COLOR white]{}[/COLOR] {}[COLOR silver] SERVER {}[/COLOR][/B]".format(titulo, qualidade_fmt, server)
                    links_xml.append("<link>{}$$lsname={}</link>".format(l['link'], lsname))

                xml_item = "<item>{}{}<epgid></epgid><thumbnail>{}</thumbnail></item>".format(titulo_xml, ''.join(links_xml), thumb)
                xml_itens.append(xml_item)

            return xml_itens
        
        canais_json = xml_para_json(link.replace('&amp;','&').replace('&','&amp;'))
        canais_mesclados = mesclar_canais(canais_json)
        canais_filtrados = filtrar_por_url(canais_mesclados, url)
        canais_xml = json_para_xml(canais_filtrados)
        getItems(canais_xml,fanart)
        xbmcplugin.endOfDirectory(addon_handle)
elif mode==22:
    if url.startswith('animes3='):
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x6e\x69\x6d\x65\x73\x6f\x6e\x6c\x69\x6e\x65\x63\x63\x2e\x74\x6f\x2f\x61\x6e\x69\x6d\x65\x2f' + url.split('animes3=')[1]
        url = getMovieData(link,'')
        dados = re.compile('\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x63\x22\x3e\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x71\x22\x3e\x2e\x2b\x3f\x3c\x73\x70\x61\x6e\x20\x63\x6c\x61\x73\x73\x3d\x22\x74\x69\x74\x6c\x65\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x73\x70\x61\x6e\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(url)
        if len(dados) > 1:
            for data in dados:
                temp = data.upper()
                temp = temp.replace('TEMPORADA ','').replace(' ','')
                temp = temp + 'ª TEMPORADA'
                listar = re.compile('\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x63\x22\x3e\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x71\x22\x3e\x2e\x2b\x3f\x3c\x73\x70\x61\x6e\x20\x63\x6c\x61\x73\x73\x3d\x22\x74\x69\x74\x6c\x65\x22\x3e'+data+'\x3c\x2f\x73\x70\x61\x6e\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x64\x69\x76\x3e\x3c\x2f\x64\x69\x76\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(url)[0]
                episodios = re.compile('\x3c\x69\x6d\x67\x20\x73\x72\x63\x3d\x22\x2e\x2b\x3f\x22\x3e\x2e\x2b\x3f\x3c\x61\x20\x68\x72\x65\x66\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x61\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(listar)
                addDir('[B][COLOR white]%s[/COLOR][/B]'%temp,[(temp,episodios,'#animes3_temp=')],22,iconimage,fanart,description,'','')
            xbmcplugin.endOfDirectory(addon_handle)
        else:
            listar = re.compile('\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x63\x22\x3e\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x71\x22\x3e\x2e\x2b\x3f\x3c\x73\x70\x61\x6e\x20\x63\x6c\x61\x73\x73\x3d\x22\x74\x69\x74\x6c\x65\x22\x3e'+dados[0]+'\x3c\x2f\x73\x70\x61\x6e\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x64\x69\x76\x3e\x3c\x2f\x64\x69\x76\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(url)[0]
            episodios = re.compile('\x3c\x69\x6d\x67\x20\x73\x72\x63\x3d\x22\x2e\x2b\x3f\x22\x3e\x2e\x2b\x3f\x3c\x61\x20\x68\x72\x65\x66\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x61\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(listar)
            temp = dados[0].upper()
            temp = temp.replace('TEMPORADA ','').replace(' ','')
            temp = temp + 'ª TEMPORADA'
            addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',22,iconimage,fanart,description,'','')
            for link,title in episodios:
                addLink('[B]%s[/B]'%title.upper(),link,16,iconimage,fanart,description,'','')
            xbmcplugin.endOfDirectory(addon_handle)
    elif '#animes3_temp=' in url:
        import ast
        url = ast.literal_eval(url)
        temp = url[0][0]
        episodes = url[0][1]
        addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',22,iconimage,fanart,description,'','')
        for link,title in episodes:
            addLink('[B]%s[/B]'%title.upper(),link,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)

    elif url == '#animes_menu':
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x41\x6e\x69\x6d\x65\x73\x42\x61\x73\x65'
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]PESQUISAR ANIMES[/COLOR][/B]','#pesquisar_animes',20,iconimage,fanart,'[B][COLOR white]PESQUISE SEU ANIME FAVORITO[/COLOR][/B]','','')
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]TODOS ANIMES[/COLOR][/B]',link,1,iconimage,fanart,'[B][COLOR white]OS MELHORES ANIMES DO [COLOR gold]MUNDO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        xbmcplugin.endOfDirectory(addon_handle)
elif mode==25:
    if url.startswith('novelas='):
        def novelas_get(host_base):
            url = getMovieData(host_base,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x73\x61\x75\x64\x65\x65\x66\x69\x74\x6e\x65\x73\x73\x2e\x74\x6f\x70\x2f').replace('${chapterStr}','')
            success = ['\x63\x6f\x6e\x73\x74\x20\x74\x65\x6d\x70\x6f\x72\x61\x64\x61\x73','\x6c\x65\x74\x20\x74\x6f\x74\x61\x6c\x43\x68\x61\x70\x74\x65\x72\x73','\x6c\x65\x74\x20\x6f\x72\x69\x67\x69\x6e\x61\x6c\x55\x72\x6c','\x3c\x6f\x70\x74\x69\x6f\x6e\x20\x76\x61\x6c\x75\x65\x3d\x22']
            if not any(x in url for x in success):
                url = custom_proxy(host_base,'\x68\x74\x74\x70\x73\x3a\x2f\x2f\x73\x61\x75\x64\x65\x65\x66\x69\x74\x6e\x65\x73\x73\x2e\x74\x6f\x70\x2f').replace('${chapterStr}','')
            if any(x in url for x in success):
                return url
            return ''
        url_404 = url.split('novelas=')[1].replace('-', '')
        server = url.split('novelas=')[1].replace('-', '')
        url = ''
        host_base = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x6e\x6f\x76\x65\x66\x78\x2e\x62\x69\x7a\x2f\x6e\x6f\x76\x2f\x25\x73\x2e\x70\x68\x70'%(url_404)
        if not url:
            url = novelas_get(host_base)
        succeeded = False
        if '\x63\x6f\x6e\x73\x74\x20\x74\x65\x6d\x70\x6f\x72\x61\x64\x61\x73' in url and '\x6c\x65\x74\x20\x6f\x72\x69\x67\x69\x6e\x61\x6c\x55\x72\x6c' in url:
            succeeded = True
            pattern = "\x63\x6f\x6e\x73\x74\x20\x74\x65\x6d\x70\x6f\x72\x61\x64\x61\x73\x20\x3d\x20\x28\x5c\x5b\x2e\x2a\x3f\x5c\x5d\x29\x3b"
            match = re.search(pattern, url, re.S)
            original_url_pattern = "\x6c\x65\x74\x20\x6f\x72\x69\x67\x69\x6e\x61\x6c\x55\x72\x6c\x5c\x73\x2a\x3d\x5c\x73\x2a\x60\x28\x5b\x5e\x60\x5d\x2b\x29\x60\x3b"
            original_url = re.search(original_url_pattern, url)
            original_url = original_url.group(1) if original_url else None
            if match:
                json_data = match.group(1)
                json_data = re.sub(r',\s*\]', ']', json_data)
                json_data = re.sub(r'([{,]\s*)(\w+)\s*:', r'\1"\2":', json_data)
                temporadas = json.loads(json_data)
                for season in temporadas:
                    title = '%sª TEMPORADA'%season.get('nome').replace('TEMPORADA','').strip()
                    link = 'url=%s&episodes=%s|%s'%(original_url,season.get('inicio'),season.get('fim'))
                    addDir('[B][COLOR white]%s[/COLOR][/B]'%title,'novelas_temp='+link,25,iconimage,fanart,description,'','')
        elif '\x6c\x65\x74\x20\x74\x6f\x74\x61\x6c\x43\x68\x61\x70\x74\x65\x72\x73' in url and '\x6c\x65\x74\x20\x6f\x72\x69\x67\x69\x6e\x61\x6c\x55\x72\x6c' in url or '\x6c\x65\x74\x20\x6f\x72\x69\x67\x69\x6e\x61\x6c\x55\x72\x6c' in url and '\x77\x68\x69\x6c\x65\x20\x28\x63\x68\x61\x70\x74\x65\x72\x73\x41\x64\x64\x65\x64' in url:
            succeeded = True
            total_chapters_pattern = "\x6c\x65\x74\x20\x74\x6f\x74\x61\x6c\x43\x68\x61\x70\x74\x65\x72\x73\x5c\x73\x2a\x3d\x5c\x73\x2a\x28\x5c\x64\x2b\x29\x3b"
            original_url_pattern = "\x6c\x65\x74\x20\x6f\x72\x69\x67\x69\x6e\x61\x6c\x55\x72\x6c\x5c\x73\x2a\x3d\x5c\x73\x2a\x60\x28\x5b\x5e\x60\x5d\x2b\x29\x60\x3b"
            if not '\x6c\x65\x74\x20\x74\x6f\x74\x61\x6c\x43\x68\x61\x70\x74\x65\x72\x73' in url and '\x77\x68\x69\x6c\x65\x20\x28\x63\x68\x61\x70\x74\x65\x72\x73\x41\x64\x64\x65\x64' in url:
                total_chapters_pattern = "\x63\x68\x61\x70\x74\x65\x72\x73\x41\x64\x64\x65\x64\x5c\x73\x2a\x3c\x5c\x73\x2a\x28\x5c\x64\x2b\x29"
            total_chapters = re.search(total_chapters_pattern, url)
            original_url = re.search(original_url_pattern, url)
            total_chapters = int(total_chapters.group(1)) if total_chapters else None
            original_url = original_url.group(1) if original_url else None
            chapter_numbers = [i for i in range(1, total_chapters + 1)]
            chapter_urls = [("{}{:03}".format(original_url,num),'CAPÍTULO %s'%num) for num in chapter_numbers]
            for episode,title in chapter_urls:
                addLink('[B]%s[/B]'%title,'novelas_play='+episode,16,iconimage,fanart,description,'','')
            if '\x3c\x62\x3e\x46\x49\x4e\x41\x4c\x49\x5a\x41\x44\x41\x3c\x2f\x62\x3e' in url:
                addLink('[B][COLOR gold]FINALIZADA![/COLOR][/B]','here',16,iconimage,fanart,description,'','')
        elif '\x3c\x6f\x70\x74\x69\x6f\x6e\x20\x76\x61\x6c\x75\x65\x3d\x22' in url:
            succeeded = True
            pattern = '\x3c\x6f\x70\x74\x69\x6f\x6e\x20\x76\x61\x6c\x75\x65\x3d\x22\x28\x2e\x2a\x3f\x29\x22\x3e\x2e\x5c\x73\x28\x2e\x2a\x3f\x29\x3c\x5c\x2f\x6f\x70\x74\x69\x6f\x6e\x3e'
            episodes = re.findall(pattern, url)
            for link,title in episodes:
                title = title.replace('Episódio 0','CAPÍTULO ').replace('Episódio','CAPÍTULO')
                if 'CAPÍTULO' in title:
                    addLink('[B]%s[/B]'%title,'novelas_play='+link,16,iconimage,fanart,description,'','')
            if '\x4e\x4f\x56\x45\x4c\x41\x20\x43\x4f\x4d\x50\x4c\x45\x54\x41\x21' in url:
                addLink('[B][COLOR gold]FINALIZADA![/COLOR][/B]','here',16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle, succeeded=succeeded)
    elif url.startswith('novelas_temp='):
        url = url.split('novelas_temp=')[1]
        episodes = [int(num) for num in url.split('episodes=')[1].split('&')[0].split('|')]
        url = url.split('url=')[1].split('&')[0]
        addLink(name.replace('[COLOR white]','[COLOR gold]'),'here',16,iconimage,fanart,description,'','')
        for episode in range(episodes[0],episodes[1]+1):
            title = 'CAPÍTULO %s'%episode
            link = '{}{:03}'.format(url,episode)
            addLink('[B]%s[/B]'%title,'novelas_play='+link,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('novelas2='):
        link = url.split('novelas2=')[1]
        url = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x77\x77\x77\x2e\x61\x73\x6b\x66\x6c\x69\x78\x2e\x63\x6c\x75\x62\x2f\x73\x65\x72\x69\x65\x73\x2f\x25\x73\x2f'%link).replace("'",'"')
        if not '\x3c\x64\x69\x76\x20\x69\x64\x3d\x22\x73\x65\x61\x73\x6f\x6e\x73\x22\x3e' in url:
            url = custom_proxy('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x77\x77\x77\x2e\x61\x73\x6b\x66\x6c\x69\x78\x2e\x63\x6c\x75\x62\x2f\x73\x65\x72\x69\x65\x73\x2f\x25\x73\x2f'%link)
        status = '\x3c\x64\x69\x76\x20\x69\x64\x3d\x22\x73\x65\x61\x73\x6f\x6e\x73\x22\x3e' in url
        if status:
            res_results = re.compile('\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x63\x22\x3e\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x71\x22\x3e\x2e\x2b\x3f\x3c\x73\x70\x61\x6e\x20\x63\x6c\x61\x73\x73\x3d\x22\x74\x69\x74\x6c\x65\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x73\x70\x61\x6e\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(url)
            res_dict = {}
            for result in res_results:
                listar = re.compile(str(result)+'\x3c\x2f\x73\x70\x61\x6e\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x64\x69\x76\x3e\x3c\x2f\x64\x69\x76\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(url)[0]
                list_result = re.compile('\x3c\x61\x20\x68\x72\x65\x66\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x61\x3e', re.MULTILINE|re.DOTALL|re.IGNORECASE).findall(listar)
                res_dict.update({result: list_result})
            if len(res_dict) > 1:
                temp = 1
                for key, items in res_dict.items():
                    addDir('[B][COLOR white]%sª TEMPORADA[/COLOR][/B]'%temp,'#novelas2_temp=%s'%items,25,iconimage,fanart,description,'','')
                    temp += 1
            else:
                res_dict = list(res_dict.items())[0][1]
                for episode, title in res_dict:
                    addLink('[B]%s[/B]'%title.upper(),episode,16,iconimage,fanart,description,'','')
        else:
            xbmcgui.Dialog().ok('Aviso:', '[B]Acesso bloqueado pela sua internet.[CR][COLOR gold]Use DNS ou o APP 1.1.1.1 + WARP da Playstore[/COLOR][/B]')
        xbmcplugin.endOfDirectory(addon_handle, succeeded=status)
    elif url.startswith('#novelas2_temp='):
        import ast
        addLink(name.replace('[COLOR white]','[COLOR gold]'),'here',16,iconimage,fanart,description,'','')
        res_dict = ast.literal_eval(url.split('#novelas2_temp=')[1])
        for episode, title in res_dict:
            addLink('[B]%s[/B]'%title.upper(),episode,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('#novelas_menu'):
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x30\x37\x66\x31\x66\x34\x63\x64\x31\x62\x32\x30\x33\x63\x62\x66\x32\x65\x66\x65\x63\x39\x35\x39\x63\x34\x65\x38\x36\x34\x35\x61\x2f\x72\x61\x77\x2f\x6e\x6f\x76\x65\x6c\x61\x73\x2e\x78\x6d\x6c'
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]PESQUISAR NOVELAS[/COLOR][/B]','#pesquisar_novelas',20,iconimage,fanart,'[B][COLOR white]PESQUISE SUA NOVELA FAVORITA[/COLOR][/B]','','')
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]TODAS NOVELAS[/COLOR][/B]',link,1,iconimage,fanart,'[B][COLOR white]AS MELHORES NOVELAS DO [COLOR gold]MUNDO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        xbmcplugin.endOfDirectory(addon_handle)
elif mode==26:
    def parse_episodes(referer, video_id, season, audio):
        referer = "https://{hostname}/series/online/{serie_id}/".format(
            hostname=OVERFLIXTV_HOST,
            serie_id=referer,
        )
        base_api = "https://{hostname}/index.php?app=videobox&module=video&controller=view&do=episodesList&id={video_id}&season={season}&audio={audio}".format(
            hostname=OVERFLIXTV_HOST,
            video_id=video_id,
            season=season,
            audio=audio,
        )
        json_str = getMovieData(base_api, referer, append_headers={"X-Requested-With": "XMLHttpRequest"})
        json_data = json.loads(json_str)
        
        if json_data.get("redirect"):
            json_str = getMovieData(json_data["redirect"], referer, append_headers={"X-Requested-With": "XMLHttpRequest"})
            json_data = json.loads(json_str)
        
        #natural_sort(episodes, key=lambda s: s[1])
        addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]'%season,'here',16,iconimage,fanart,description,'','')
        match_template = "EPISÓDIO %s"
        for ep in json_data["episodes"]:
            number = ep["number"]
            title = ep["title"].upper()
            url = ep["url"]
            
            if not match_template%number == title:
                title = "EPISÓDIO {episode} - {title}".format(
                    episode=number,
                    title=title,
                )
            
            addLink('[B]%s[/B]'%title,'serie3=%s'%url,16,iconimage,fanart,description,'','')
    if url.startswith('serie3='):
        OVERFLIXTV_HOST = overflix_domain()
        link = 'https://%s/series/online/%s/'%(OVERFLIXTV_HOST,url.split('serie3=')[1])
        referer = url.split('serie3=')[1]
        base = getMovieData(link).replace("'",'"')
        def parse_vb_content(html):
            # --- Parte 1: Procurar a seção vbEpisodes ---
            episodes_block = re.search(r'<section class="vbEpisodes".*?</section>', html, re.DOTALL)
            if not episodes_block:
                return None  # não existe seção vbEpisodes
            
            bloco = episodes_block.group(0)
            
            # --- Parte 2: Extrair atributos dentro da seção ---
            audio = re.findall(r'data-current-audio="([^"]+)"', bloco)
            video_id = re.search(r'data-video-id="(\d+)"', bloco)
            seasons = re.findall(r'data-season="(\d+)"', bloco)
            
            # Converter para tipos adequados
            audio = audio[0] if audio else None
            video_id = int(video_id.group(1)) if video_id else None
            seasons = list(map(int, seasons)) if seasons else []
            
            # --- Parte 3: Verificar se existe vbAudioSelect ---
            audio_block = re.search(r'<div class="vbAudioSelect".*?</div>', html, re.DOTALL)
            if audio_block:
                audio_options = re.findall(r'data-audio="([^"]+)"', audio_block.group(0))
                if "Dublado" in audio_options:
                    audio = "Dublado"
            
            return {
                "audio": audio,
                "video_id": video_id,
                "seasons": seasons
            }
        
        resultado = parse_vb_content(base)
        
        if resultado:
            seasons = resultado["seasons"]
            audio = resultado["audio"]
            video_id = resultado["video_id"]
            
            if len(seasons) > 1:
                for season in seasons:
                    temp = '%sª TEMPORADA'%season
                    serie_url = 'serie3_temp=%s&video_id=%s&audio=%s&referer=%s'%(season, video_id, audio, referer)
                    addDir('[B][COLOR white]%s[/COLOR][/B]'%temp,serie_url,26,iconimage,fanart,description,'','')
            else:
                seasons = resultado["seasons"]
                if seasons:
                    season = seasons[0]
                    audio = resultado["audio"]
                    video_id = resultado["video_id"]
                    parse_episodes(referer, video_id, season, audio)
        else:
            pass
            #xbmcgui.Dialog().ok("Aviso:", "[B]Conteúdo não encontrado![CR][COLOR gold]Pode ter sido removido por direitos autorais.[/COLOR][/B]")
        
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('serie3_temp='):
        parsed = parse_qs(url)
        season = parsed.get("serie3_temp", [None])[0]
        video_id = parsed.get("video_id", [None])[0]
        audio = parsed.get("audio", [None])[0]
        referer = parsed.get("referer", [None])[0]
        parse_episodes(referer, video_id, season, audio)
        xbmcplugin.endOfDirectory(addon_handle)
elif mode==27:
    if url.startswith('#filmes_menu'):
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x35\x62\x38\x37\x37\x39\x37\x33\x32\x39\x63\x37\x62\x34\x36\x34\x32\x32\x35\x36\x35\x66\x66\x62\x61\x61\x62\x33\x62\x65\x37\x65\x2f\x72\x61\x77\x2f\x25\x73'
        menu_list = [
            ('GÊNEROS','#filmes_por_generos_menu',27,'https://i.imgur.com/xV7RPua.jpg','https://i.imgur.com/eWpI9V3.jpg','[B][COLOR white]FILMES ORGANIZADOS POR [COLOR gold]GÊNERO[/COLOR][/COLOR][/B]'),
            ('LANÇAMENTOS',link%'lancamentos.xml',1,'https://i.imgur.com/WETopHh.jpg','https://image.tmdb.org/t/p/original/orjiB3oUIsyz60hoEqkiGpy5CeO.jpg','[B][COLOR white]OS MELHORES [COLOR gold]LANÇAMENTOS[/COLOR][/COLOR][/B]'),
            ('ORDEM ALFABÉTICA','#movies_pages=%s'%(link%'page.xml#1'),27,'https://i.imgur.com/osBDac3.jpg','https://i.imgur.com/225XKdt.jpg','[B][COLOR white]OS MELHORES FILMES EM [COLOR gold]ORDEM ALFABÉTICA[/COLOR][/COLOR][/B]'),
            ('TRILOGIA','#trilogias_list',3,'https://i.imgur.com/CVxxV3r.jpg','https://image.tmdb.org/t/p/original/hziiv14OpD73u9gAak4XDDfBKa2.jpg','[B][COLOR white]OS MELHORES FILMES [COLOR gold]TRILOGIA[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]')
        ]
        addDir('[B][COLOR blue]●[/COLOR] [COLOR white]PESQUISE POR FILMES[/COLOR][/B]','#pesquisar_filmes',20,iconimage,fanart,'[B][COLOR white]PESQUISE O SEU FILME FAVORITO[/COLOR][/B]','','')
        for title,url,mode,thumb,fanArt,info in menu_list:
            title = '[B][COLOR white]CATEGORIA: [COLOR gold]%s[/COLOR][/COLOR][/B]'%title
            addDir(title,url,mode,thumb,fanArt,info,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('#filmes_por_generos_menu'):
        link = '\x23\x6d\x6f\x76\x69\x65\x73\x5f\x70\x61\x67\x65\x73\x3d\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x35\x62\x38\x37\x37\x39\x37\x33\x32\x39\x63\x37\x62\x34\x36\x34\x32\x32\x35\x36\x35\x66\x66\x62\x61\x61\x62\x33\x62\x65\x37\x65\x2f\x72\x61\x77\x2f\x25\x73'
        menu_list = [
            ('ANIMAÇÃO', 'animacao.xml#1', 27, 'https://i.imgur.com/kR943xO.jpg', 'https://pt.best-wallpaper.net/wallpaper/3840x2160/1607/Cartoon-movie-Hotel-Transylvania-2_3840x2160.jpg'),
            ('AVENTURA', 'aventura.xml#1', 27, iconimage, fanart),
            ('AÇÃO', 'acao.xml#1', 27, iconimage, fanart),
            ('CINEMA TV', 'cinematv.xml#1', 27, iconimage, fanart),
            ('COMÉDIA', 'comedia.xml#1', 27, iconimage, fanart),
            ('CRIME', 'crime.xml#1', 27, iconimage, fanart),
            ('DOCUMENTÁRIO', 'documentario.xml#1', 27, 'https://i.imgur.com/sy3hO5d.jpg', fanart),
            ('DRAMA', 'drama.xml#1', 27, iconimage, fanart),
            ('FAMÍLIA', 'familia.xml#1', 27, iconimage, fanart),
            ('FANTASIA', 'fantasia.xml#1', 27, iconimage, fanart),
            ('FAROESTE', 'faroeste.xml#1', 27, iconimage, fanart),
            ('FICÇÃO CIENTÍFICA', 'ficcaocientifica.xml#1', 27, iconimage, 'https://www.wallpaperup.com/uploads/wallpapers/2013/09/09/145600/e5f68c072dea5a38da9c9db848abf166-700.jpg'),
            ('GUERRA', 'guerra.xml#1', 27, 'https://i.imgur.com/dFl8K9y.jpg', 'https://images8.alphacoders.com/724/724296.png'),
            ('HISTÓRIA', 'historia.xml#1', 27, iconimage, fanart),
            ('MISTÉRIO', 'misterio.xml#1', 27, iconimage, fanart),
            ('MÚSICA', 'musica.xml#1', 27, iconimage, fanart),
            ('ROMANCE', 'romance.xml#1', 27, iconimage, fanart),
            ('SUSPENSE', 'suspense.xml#1', 27, iconimage, fanart),
            ('TERROR', 'terror.xml#1', 27, 'https://i.imgur.com/YRuqdGo.jpg', 'https://natysign.files.wordpress.com/2011/08/silent-hill-wallpaper-9.jpg'),
            ('THRILLER', 'thriller.xml#1', 27, iconimage, fanart),
        ]
        for title,url,mode,thumb,fanArt in menu_list:
            url = link%url
            title = '[B][COLOR white]CATEGORIA: [COLOR gold]%s[/COLOR][/COLOR][/B]'%title
            addDir(title,url,mode,thumb,fanArt,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('#series_menu'):
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x53\x65\x72\x69\x65\x73\x42\x61\x73\x65'
        try:
            if features_enable == 'true' and not features_pass == '':
                hashed_pw_verify = features_checker()
                if hashed_pw_verify:
                    link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'srs'
        except:
            pass
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]PESQUISAR SÉRIES[/COLOR][/B]','#pesquisar_series',20,iconimage,fanart,'[B][COLOR white]PESQUISE SUA SÉRIE FAVORITA[/COLOR][/B]','','')
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]TODAS SÉRIES[/COLOR][/B]',link,1,iconimage,fanart,'[B][COLOR white]AS MELHORES SÉRIES DO [COLOR gold]MUNDO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('#movies_pages='):
        url,page = url.split('#movies_pages=')[1].split('#')
        html = getMovieData(url)
        total = re.findall('<page_\d.*?>',html)
        nextpage = False
        if total and not page == '1':
            total = int(total[-1].replace('<page_','').replace('>',''))
            dialog = xbmcgui.Dialog()
            atual = int(int(page) - 1)
            idm = ['[B][COLOR gold]PÁGINA %s[/COLOR][/B]'%number if number == atual else '[B]PÁGINA %s[/B]'%number for number in range(1,total + 1)]
            index = dialog.select('ESCOLHA UMA PÁGINA: [B][COLOR gold]ATUAL %s[/COLOR][/B]'%atual, idm)
            if index >= 0:
                nextpage = True
                page = index + 1
            else:
                html = ''
        listar = re.compile('\x3c\x70\x61\x67\x65\x5f\x7b\x30\x7d\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x70\x61\x67\x65\x5f\x7b\x30\x7d\x3e'.format(page),re.MULTILINE|re.DOTALL).findall(html)
        if listar:
            item = re.compile('\x3c\x69\x74\x65\x6d\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x69\x74\x65\x6d\x3e',re.MULTILINE|re.DOTALL).findall(listar[0])
            getItems(item,fanart)
        xbmcplugin.endOfDirectory(addon_handle, succeeded=True if listar else False, updateListing=nextpage)
    elif url.startswith('#series_pages='):
        url,page = url.split('#series_pages=')[1].split('#')
        html = getMovieData(url)
        total = re.findall('<page_\d.*?>',html)
        nextpage = False
        if total and not page == '1':
            total = int(total[-1].replace('<page_','').replace('>',''))
            dialog = xbmcgui.Dialog()
            atual = int(int(page) - 1)
            idm = ['[B][COLOR gold]PÁGINA %s[/COLOR][/B]'%number if number == atual else '[B]PÁGINA %s[/B]'%number for number in range(1,total + 1)]
            index = dialog.select('ESCOLHA UMA PÁGINA: [B][COLOR gold]ATUAL %s[/COLOR][/B]'%atual, idm)
            if index >= 0:
                nextpage = True
                page = index + 1
            else:
                html = ''
        listar = re.compile('\x3c\x70\x61\x67\x65\x5f\x7b\x30\x7d\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x70\x61\x67\x65\x5f\x7b\x30\x7d\x3e'.format(page),re.MULTILINE|re.DOTALL).findall(html)
        if listar:
            item = re.compile('\x3c\x63\x68\x61\x6e\x6e\x65\x6c\x3e\x28\x2e\x2a\x3f\x29\x3c\x2f\x63\x68\x61\x6e\x6e\x65\x6c\x3e',re.MULTILINE|re.DOTALL).findall(listar[0])
            getData(item,fanart,chlist=True)
        xbmcplugin.endOfDirectory(addon_handle, succeeded=True if listar else False, updateListing=nextpage)
elif mode==28:
    if url.startswith('#desenhos_menu'):
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x44\x65\x73\x65\x6e\x68\x6f\x73\x42\x61\x73\x65'
        try:
            if features_enable == 'true' and not features_pass == '':
                hashed_pw_verify = features_checker()
                if hashed_pw_verify:
                    link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x62\x69\x74\x2e\x6c\x79\x2f' + hashed_pw_verify + features_pass + 'des'
        except:
            pass
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]PESQUISAR DESENHOS[/COLOR][/B]','#pesquisar_desenhos',20,iconimage,fanart,'[B][COLOR white]PESQUISE SEU DESENHO FAVORITO[/COLOR][/B]','','')
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]TODOS DESENHOS[/COLOR][/B]',link,1,iconimage,fanart,'[B][COLOR white]OS MELHORES DESENHOS DO [COLOR gold]MUNDO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        xbmcplugin.endOfDirectory(addon_handle)
elif mode==30:
    if 'wvmob=' in url:
        if features_enable == 'true' and not features_pass == '':
            if not features_checker():
                xbmcgui.Dialog().ok('Aviso:', '[B]Opção indisponível - Reinicie seu Kodi.[/B]')
                exit()
        else:
            xbmcgui.Dialog().ok('Aviso:', '[B]Opção indisponível - Reinicie seu Kodi.[/B]')
            exit()
        if six.PY2:
            notify("[B]Essa opção só funciona no [COLOR gold]Kodi 20.4[/COLOR] ou superior.[/B]")
            exit()
        WOVY_URI = decode(features_pass, WOVY_URL)
        serie_id = '\x25\x73\x2f\x74\x76\x2f\x25\x73'%(WOVY_URI,url.split('wvmob=')[1])
        serie_refer = '\x25\x73\x2f\x74\x76\x2d\x73\x68\x6f\x77\x73'%WOVY_URI
        wvmob_user = ''
        if not xbmcaddon.Addon().getSetting("wvmob_user"):
            wvmob_time = str(time.time()).split('.')[0]
            wvmob_time = datetime.fromtimestamp(int(wvmob_time)) + timedelta(hours=5)
            params = '\x7b\x27\x77\x76\x6d\x6f\x62\x27\x3a\x20\x31\x7d'
            wvmob_user = resolver_api(params).get('result')
            addon.setSetting("wvmob_user",str(wvmob_user))
            addon.setSetting("wvmob_time",str(wvmob_time.timestamp()).split('.')[0])
        elif xbmcaddon.Addon().getSetting("wvmob_time") and int(xbmcaddon.Addon().getSetting("wvmob_time")) <= int(str(time.time()).split('.')[0]):
            wvmob_time = str(time.time()).split('.')[0]
            wvmob_time = datetime.fromtimestamp(int(wvmob_time)) + timedelta(hours=5)
            params = '\x7b\x27\x77\x76\x6d\x6f\x62\x27\x3a\x20\x31\x7d'
            wvmob_user = resolver_api(params).get('result')
            addon.setSetting("wvmob_user",str(wvmob_user))
            addon.setSetting("wvmob_time",str(wvmob_time.timestamp()).split('.')[0])
        else:
            wvmob_user = xbmcaddon.Addon().getSetting("wvmob_user")
        html = getWVMData(serie_id,serie_refer,wvmob_user).replace("'",'"').replace('    ','')
        try:
            listar = re.findall('\x3c\x64\x69\x76\x20\x78\x2d\x73\x68\x6f\x77\x3d\x22\x73\x65\x61\x73\x6f\x6e\x4d\x6f\x64\x61\x6c\x4f\x70\x65\x6e\x22\x2e\x2a\x3f\x3c\x64\x69\x76\x20\x78\x2d\x73\x68\x6f\x77\x3d\x22\x74\x72\x61\x69\x6c\x65\x72\x4f\x70\x65\x6e\x22', html, re.DOTALL)[0].replace('\n','').replace('\r','')
        except:
            wvmob_time = str(time.time()).split('.')[0]
            wvmob_time = datetime.fromtimestamp(int(wvmob_time)) + timedelta(hours=5)
            params = '\x7b\x27\x77\x76\x6d\x6f\x62\x27\x3a\x20\x31\x7d'
            wvmob_user = resolver_api(params).get('result')
            addon.setSetting("wvmob_user",str(wvmob_user))
            addon.setSetting("wvmob_time",str(wvmob_time.timestamp()).split('.')[0])
            serie = getWVMData(serie_id,serie_refer,wvmob_user).replace('    ','')
        try:
            listar = re.findall('\x3c\x64\x69\x76\x20\x78\x2d\x73\x68\x6f\x77\x3d\x22\x73\x65\x61\x73\x6f\x6e\x4d\x6f\x64\x61\x6c\x4f\x70\x65\x6e\x22\x2e\x2a\x3f\x3c\x64\x69\x76\x20\x78\x2d\x73\x68\x6f\x77\x3d\x22\x74\x72\x61\x69\x6c\x65\x72\x4f\x70\x65\x6e\x22', html, re.DOTALL)[0].replace('\n','').replace('\r','')
        except:
            notify('[B]Houve um problema na conexão - Tente novamente mais tarde.[/B]')
            exit()
        seasons = re.findall('\x3c\x62\x75\x74\x74\x6f\x6e\x5b\x5e\x3e\x5d\x2a\x3f\x77\x69\x72\x65\x3a\x63\x6c\x69\x63\x6b\x3d\x22\x5c\x24\x73\x65\x74\x5c\x28\x22\x73\x65\x6c\x65\x63\x74\x65\x64\x22\x2c\x5c\x73\x2a\x28\x5c\x64\x2b\x29\x5c\x29\x22', listar)
        if len(seasons) > 1:
            for season in seasons:
                addDir('[B][COLOR white]%sª TEMPORADA[/COLOR][/B]'%season,[(season,serie_id,wvmob_user)],30,iconimage,fanart,description,'','')
            xbmcplugin.endOfDirectory(addon_handle)
        else:
            addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]'%seasons[0],'here',16,iconimage,fanart,description,'','')
            # Regex para capturar todos os episódios
            pattern = re.compile(
                '\x3c\x61\x5c\x73\x2b\x68\x72\x65\x66\x3d\x22\x28\x3f\x50\x3c\x6c\x69\x6e\x6b\x3e\x5b\x5e\x22\x5d\x2b\x29\x22\x5b\x5e\x3e\x5d\x2a\x3f\x3e\x5c\x73\x2a'
                '\x3c\x64\x69\x76\x5b\x5e\x3e\x5d\x2a\x3f\x3e\x5c\x73\x2a\x28\x3f\x50\x3c\x6e\x75\x6d\x3e\x5c\x64\x2b\x29\x5c\x73\x2a\x3c\x2f\x64\x69\x76\x3e\x5c\x73\x2a'
                '\x3c\x64\x69\x76\x5b\x5e\x3e\x5d\x2a\x3f\x63\x6c\x61\x73\x73\x3d\x22\x6c\x69\x6e\x65\x2d\x63\x6c\x61\x6d\x70\x2d\x31\x22\x3e\x5c\x73\x2a\x28\x3f\x50\x3c\x74\x69\x74\x75\x6c\x6f\x3e\x5b\x5e\x3c\x5d\x2b\x29\x5c\x73\x2a\x3c\x2f\x64\x69\x76\x3e',
                re.DOTALL
            )
            # Encontrar todos os episódios
            episodios = pattern.findall(html)
            # Exibir todos os episódios
            for link, num, titulo in episodios:
                if not 'EPISÓDIO %s'%num in titulo.upper():
                    addLink('[B]EPISÓDIO %s - %s[/B]'%(num,titulo.upper()),[link,serie_id,wvmob_user],16,iconimage,fanart,description,'','')
                else:
                    addLink('[B]EPISÓDIO %s[/B]'%num,[link,serie_id,wvmob_user],16,iconimage,fanart,description,'','')
            xbmcplugin.endOfDirectory(addon_handle)
    elif '/tv/' in url:
        import ast
        url = ast.literal_eval(url)
        season = url[0][0]
        page_url = url[0][1]
        agent = url[0][2]
        addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]'%season,'here',16,iconimage,fanart,description,'','')
        html = wovy_seasonslinks(page_url,season,agent)
        # Regex para capturar todos os episódios
        pattern = re.compile(
            '\x3c\x61\x5c\x73\x2b\x68\x72\x65\x66\x3d\x22\x28\x3f\x50\x3c\x6c\x69\x6e\x6b\x3e\x5b\x5e\x22\x5d\x2b\x29\x22\x5b\x5e\x3e\x5d\x2a\x3f\x3e\x5c\x73\x2a'
            '\x3c\x64\x69\x76\x5b\x5e\x3e\x5d\x2a\x3f\x3e\x5c\x73\x2a\x28\x3f\x50\x3c\x6e\x75\x6d\x3e\x5c\x64\x2b\x29\x5c\x73\x2a\x3c\x2f\x64\x69\x76\x3e\x5c\x73\x2a'
            '\x3c\x64\x69\x76\x5b\x5e\x3e\x5d\x2a\x3f\x63\x6c\x61\x73\x73\x3d\x22\x6c\x69\x6e\x65\x2d\x63\x6c\x61\x6d\x70\x2d\x31\x22\x3e\x5c\x73\x2a\x28\x3f\x50\x3c\x74\x69\x74\x75\x6c\x6f\x3e\x5b\x5e\x3c\x5d\x2b\x29\x5c\x73\x2a\x3c\x2f\x64\x69\x76\x3e',
            re.DOTALL
        )
        # Encontrar todos os episódios
        episodios = pattern.findall(html)
        # Exibir todos os episódios
        for link, num, titulo in episodios:
            if not 'EPISÓDIO %s'%num in titulo.upper():
                addLink('[B]EPISÓDIO %s - %s[/B]'%(num,titulo.upper()),[link,page_url,wvmob_user],16,iconimage,fanart,description,'','')
            else:
                addLink('[B]EPISÓDIO %s[/B]'%num,[link,page_url,wvmob_user],16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
elif mode==31:
    if url.startswith('resolver1_tvshows='):
        content_status['watch_later_url'] = url
        content_status['watch_later_name'] = name
        link = url.split('resolver1_tvshows=')[1]
        params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x31\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x74\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Séries Resolver 1 - Código: 404[/COLOR][/B]')
        html = html.get('result')
        if html == 'API Under Maintenance':
            html = 'eydzdGF0dXMnOiAnQVBJIFVuZGVyIE1haW50ZW5hbmNlJ30='
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 1: [COLOR gold]API em manutenção[/COLOR][/B]')
        html = base64.b64decode(html.encode('utf-8')).decode('utf-8') if html else ''
        import ast
        params = ast.literal_eval(html) if html else {}
        if six.PY2:
            from collections import OrderedDict
            def extract_season_number(key):
                match = re.search(r'(\d+)', key)
                return int(match.group(1)) if match else 0
            params = dict(params)
            params = OrderedDict(sorted(params.items(), key=lambda x: extract_season_number(x[0])))
        if 'API Under Maintenance' in html:
            html = ''
        elif not params:
            xbmcgui.Dialog().ok('Aviso:', '[B]Erro 404: [COLOR gold]Série indisponível no momento![/COLOR][/B]')
        elif len(params) > 1:
            for temp, value in params.items():
                if not str(value) == '[]':
                    temp = temp.replace('° Temporada','').replace(' ','').replace('Season','') + 'ª TEMPORADA'
                    temp = re.sub('<.+>', '', temp)
                    addDir('[B][COLOR white]%s[/COLOR][/B]'%temp,[(temp,value,'#resolver1_temp=')],31,iconimage,fanart,description,'','')
        else:
            for temp, value in params.items():
                temp = temp.replace('° Temporada','').replace(' ','').replace('Season','') + 'ª TEMPORADA'
                temp = re.sub('<.+>', '', temp)
                episodes = ast.literal_eval(value)
                addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
                for episode in episodes:
                    subtitle = corrigir_texto(episode[2], 'upper')
                    title = 'EPISÓDIO ' + re.sub('(.*) - ', '', episode[0])
                    title += ' - %s'%subtitle if not title in subtitle else ''
                    info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]'%corrigir_texto(episode[2]) + description
                    addLink('[B]%s[/B]'%title,episode[1],16,iconimage,fanart,info,'','')
        xbmcplugin.endOfDirectory(addon_handle, succeeded=bool(html))
    elif '#resolver1_temp=' in url:
        content_status['watch_later_season'] = name
        import ast
        url = ast.literal_eval(url)
        temp = url[0][0]
        episodes = url[0][1]
        episodes = ast.literal_eval(episodes)
        addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
        for episode in episodes:
            subtitle = corrigir_texto(episode[2], 'upper')
            title = 'EPISÓDIO ' + re.sub('(.*) - ', '', episode[0])
            title += ' - %s'%subtitle if not title in subtitle else ''
            info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]'%corrigir_texto(episode[2]) + description
            addLink('[B]%s[/B]'%title,episode[1],16,iconimage,fanart,info,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('resolver2_tvshows='):
        content_status['watch_later_url'] = url
        content_status['watch_later_name'] = name
        link = url.split('resolver2_tvshows=')[1]
        link = 'series#%s' % link if not '#' in link else link
        params = json.dumps({'resolver': 2, 'request': 'tvshows=%s' % link})
        html = resolver_api(params)
        
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Séries Resolver 2 - Código: 404[/COLOR][/B]')
        
        result = html.get('result')
        if result == 'API Under Maintenance':
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 2: [COLOR gold]API em manutenção[/COLOR][/B]')
            result = ''
        
        html = base64.b64decode(result.encode('utf-8')).decode('utf-8') if result else ''
        seasons = json.loads(html) if html else []
        
        if not seasons:
            xbmcgui.Dialog().ok('Aviso:', '[B]Erro 404: [COLOR gold]Série indisponível no momento![/COLOR][/B]')
        elif len(seasons) > 1:
            for season in seasons:
                season_number = season['season_number']
                season_episodes = season['episodes']
                temp = '%sª TEMPORADA' % season_number
                addDir('[B][COLOR white]%s[/COLOR][/B]' % temp, [(temp, link, season_number, str(season_episodes), '#resolver2_temp=')], 31, iconimage, fanart, description, '', '')
        else:
            season = seasons[0]
            season_number = season['season_number']
            season_episodes = season['episodes']
            temp = '%sª TEMPORADA' % season_number
            addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]' % season_number, 'here', 31, iconimage, fanart, description, '', '')
            for episode in season_episodes:
                episode_name = corrigir_texto(episode['episode_name'], modo='upper')
                episode_number = episode['episode_number']
                
                # Monta o identificador do episódio: series#showId#temporada#episodio
                episode_link = episode.get('link', '')
                if not episode_link.startswith('http'):
                    episode_link = '%s#%s#%s' % (link, season_number, episode_number)

                title = 'EPISÓDIO %s' % episode_number
                if not episode_name == title:
                    title += ' - %s' % episode_name
                info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]' % episode['episode_name'] + description
                addLink('[B]%s[/B]' % title, 'resolver2_episodes=%s' % episode_link, 16, iconimage, fanart, info, '', '')
        
        xbmcplugin.endOfDirectory(addon_handle, succeeded=bool(html))

    elif '#resolver2_temp=' in url:
        content_status['watch_later_season'] = name
        url = ast.literal_eval(url)
        temp = url[0][0]
        series_tag = url[0][1]      # link base da série (ex: 'series#100')
        season_number = url[0][2]   # número da temporada
        episodes = ast.literal_eval(url[0][3])
        
        addLink('[B][COLOR gold]%s[/COLOR][/B]' % temp, 'here', 31, iconimage, fanart, description, '', '')
        for episode in episodes:
            episode_name = episode['episode_name'].upper()
            episode_number = episode['episode_number']
            
            # Monta o identificador do episódio para busca dinâmica
            episode_link = episode.get('link', '')
            if not episode_link.startswith('http'):
                episode_link = '%s#%s#%s' % (series_tag, season_number, episode_number)

            title = 'EPISÓDIO %s' % episode_number
            if not episode_name == title:
                title += ' - %s' % episode_name
            info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]' % episode['episode_name'] + description
            addLink('[B]%s[/B]' % title, 'resolver2_episodes=%s' % episode_link, 16, iconimage, fanart, info, '', '')
        
        xbmcplugin.endOfDirectory(addon_handle)
    elif any(url.startswith(x) for x in ['resolver3_tvshows=', 'animes2=']):
        if 'resolver3_tvshows=' in url:
            link = url.split('resolver3_tvshows=')[1]
        elif 'animes2=' in url:
            link = url.split('animes2=')[1]
        params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x33\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x74\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Séries Resolver 3 - Código: 404[/COLOR][/B]')
        html = html.get('result')
        if html == 'API Under Maintenance':
            html = 'eydzdGF0dXMnOiAnQVBJIFVuZGVyIE1haW50ZW5hbmNlJ30='
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 3: [COLOR gold]API em manutenção[/COLOR][/B]')
        html = base64.b64decode(html.encode('utf-8')).decode('utf-8') if html else ''
        params = json.loads(html) if html else {}
        if 'API Under Maintenance' in html:
            html = ''
        elif not params:
            xbmcgui.Dialog().ok('Aviso:', '[B]Erro 404: [COLOR gold]Série indisponível no momento![/COLOR][/B]')
        elif len(params) > 1:
            for temp, value in params.items():
                temp_name = temp + 'ª TEMPORADA'
                if value.get('has_dual_audio', None):
                    addDir('[B][COLOR white]%s[/COLOR][/B]'%temp_name,[(link,temp,value,'#resolver3_temp_language=')],31,iconimage,fanart,description,'','')
                else:
                    addDir('[B][COLOR white]%s[/COLOR][/B]'%temp_name,[(link,temp,value,'Dublado','#resolver3_temp=')],31,iconimage,fanart,description,'','')
        else:
            for temp, value in params.items():
                if value.get('has_dual_audio', None):
                    addDir('[B][COLOR white]ASSISTIR DUBLADO[/COLOR][/B]',[(link,temp,value,'Dublado','#resolver3_temp=')],31,iconimage,fanart,description,'','')
                    addDir('[B][COLOR white]ASSISTIR LEGENDADO[/COLOR][/B]',[(link,temp,value,'Legendado','#resolver3_temp=')],31,iconimage,fanart,description,'','')
                else:
                    episodes = value.get('episodes', {})
                    addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
                    for episode_number, episode in episodes.items():
                        title = 'EPISÓDIO {}'.format(episode_number)
                        episode_url = 'resolver3_episodes=%s#%s#%s#%s'%(link, temp, episode_number, 'Dublado')
                        addLink('[B]%s[/B]'%title,episode_url,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle, succeeded=bool(html))
    elif '#resolver3_temp_language=' in url:
        import ast
        url = ast.literal_eval(url)
        link,temp,value,resolver = url[0]
        addDir('[B][COLOR white]ASSISTIR DUBLADO[/COLOR][/B]',[(link,temp,value,'Dublado','#resolver3_temp=')],31,iconimage,fanart,description,'','')
        addDir('[B][COLOR white]ASSISTIR LEGENDADO[/COLOR][/B]',[(link,temp,value,'Legendado','#resolver3_temp=')],31,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif '#resolver3_temp=' in url:
        import ast
        url = ast.literal_eval(url)
        link = url[0][0]
        temp = url[0][1]
        episodes = url[0][2]
        lang = url[0][3]
        serie_name = url[0][0]
        episodes = episodes.get('episodes', {})
        addLink('[B][COLOR gold]%sª TEMPORADA[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
        for episode_number, episode in episodes.items():
            title = 'EPISÓDIO {}'.format(episode_number)
            episode_url = 'resolver3_episodes=%s#%s#%s#%s'%(link, temp, episode_number, lang)
            addLink('[B]%s[/B]'%title,episode_url,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('resolver4_tvshows='):
        link = url.split('resolver4_tvshows=')[1]
        params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x34\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x74\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Séries Resolver 4 - Código: 404[/COLOR][/B]')
        html = html.get('result')
        if html == 'API Under Maintenance':
            html = 'eydzdGF0dXMnOiAnQVBJIFVuZGVyIE1haW50ZW5hbmNlJ30='
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 4: [COLOR gold]API em manutenção[/COLOR][/B]')
        html = base64.b64decode(html.encode('utf-8')).decode('utf-8') if html else ''
        import ast
        params = ast.literal_eval(html) if html else {}
        if six.PY2:
            from collections import OrderedDict
            def extract_season(key):
                match = re.search(r'Season (\d+)', key)
                return int(match.group(1)) if match else 0
            params = OrderedDict(sorted(params.items(), key=lambda x: extract_season(x[0])))
        if 'API Under Maintenance' in html:
            html = ''
        elif not params:
            xbmcgui.Dialog().ok('Aviso:', '[B]Erro 404: [COLOR gold]Série indisponível no momento![/COLOR][/B]')
        elif len(params) > 1:
            for temp, value in params.items():
                if not str(value) == '[]':
                    temp = temp.replace('° Temporada','').replace(' ','').replace('Season','') + 'ª TEMPORADA'
                    temp = re.sub('<.+>', '', temp)
                    addDir('[B][COLOR white]%s[/COLOR][/B]'%temp,[(temp,value,'#resolver4_temp=')],31,iconimage,fanart,description,'','')
        else:
            for temp, value in params.items():
                temp = temp.replace('° Temporada','').replace(' ','').replace('Season','') + 'ª TEMPORADA'
                temp = re.sub('<.+>', '', temp)
                episodes = ast.literal_eval(value)
                addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
                for episode in episodes:
                    subtitle = corrigir_texto(episode[2], 'upper')
                    title = 'EPISÓDIO ' + re.sub('(.*) - ', '', episode[0])
                    title += ' - %s'%subtitle if not title in subtitle else ''
                    info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]'%corrigir_texto(episode[2]) + description
                    addLink('[B]%s[/B]'%title,episode[1],16,iconimage,fanart,info,'','')
        xbmcplugin.endOfDirectory(addon_handle, succeeded=bool(html))
    elif '#resolver4_temp=' in url:
        import ast
        url = ast.literal_eval(url)
        temp = url[0][0]
        episodes = url[0][1]
        episodes = ast.literal_eval(episodes)
        addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
        for episode in episodes:
            subtitle = corrigir_texto(episode[2], 'upper')
            title = 'EPISÓDIO ' + re.sub('(.*) - ', '', episode[0])
            title += ' - %s'%subtitle if not title in subtitle else ''
            info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]'%corrigir_texto(episode[2]) + description
            addLink('[B]%s[/B]'%title,episode[1],16,iconimage,fanart,info,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('resolver5_tvshows='):
        link = url.split('resolver5_tvshows=')[1]
        params = '\x7b\x27\x72\x65\x73\x6f\x6c\x76\x65\x72\x27\x3a\x20\x35\x2c\x20\x27\x72\x65\x71\x75\x65\x73\x74\x27\x3a\x20\x27\x74\x76\x73\x68\x6f\x77\x73\x3d\x25\x73\x27\x7d'%link
        html = resolver_api(params)
        if not html.get("success") or not html.get("result"):
            xbmcgui.Dialog().ok('Aviso:', '[B]Tente novamente - caso continue avise um moderador sobre esse problema.[CR][COLOR gold]Séries Resolver 5 - Código: 404[/COLOR][/B]')
        html = html.get('result')
        if html == 'API Under Maintenance':
            html = 'eydzdGF0dXMnOiAnQVBJIFVuZGVyIE1haW50ZW5hbmNlJ30='
            xbmcgui.Dialog().ok('Aviso:', '[B]Resolver 5: [COLOR gold]API em manutenção[/COLOR][/B]')
        html = base64.b64decode(html.encode('utf-8')).decode('utf-8') if html else ''
        params = {}
        try:
            params = json.loads(html)
        except:
            pass
        if 'API Under Maintenance' in html:
            html = ''
        elif not params:
            xbmcgui.Dialog().ok('Aviso:', '[B]Erro 404: [COLOR gold]Série indisponível no momento![/COLOR][/B]')
        elif len(params) > 1:
            for season, episodios in params.items():
                temp = '%sª TEMPORADA'%season
                addDir('[B][COLOR white]%s[/COLOR][/B]'%temp,[(temp,episodios,link,'#resolver5_temp=')],31,iconimage,fanart,description,'','')
        else:
            for season, episodios in params.items():
                temp = '%sª TEMPORADA'%season
                addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
                for episode in episodios:
                    episode_title = episode.get('title', '')
                    episode_num = 'EPISÓDIO {}'.format(episode.get('epi_num', 0))
                    episode_title = corrigir_texto(episode_title, 'upper')
                    if episode_num == episode_title:
                        episode_title = ''
                    episode_name = '{}{}'.format(episode_num, ' - %s'%episode_title if episode_title else '')
                    episode_id = episode.get('ID', 0)
                    air_date = converter_data(episode.get('air_date', ''))
                    is_released = status_episodio(air_date)
                    if is_released:
                        episode_name = "%s [COLOR gold](%s)[/COLOR]"%(episode_num, air_date)
                    description = substituir_data_lancamento(description, air_date)
                    info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]'%corrigir_texto(episode_title if episode_title else episode_num, 'title') + description
                    addLink('[B]%s[/B]'%episode_name,'resolver5_episodes=%s/%s'%(link,episode_id),16,iconimage,fanart,info,'','')
        xbmcplugin.endOfDirectory(addon_handle, succeeded=bool(html))
    elif '#resolver5_temp=' in url:
        import ast
        url = ast.literal_eval(url)
        temp = url[0][0]
        episodes = url[0][1]
        link = url[0][2]
        addLink('[B][COLOR gold]%s[/COLOR][/B]'%temp,'here',31,iconimage,fanart,description,'','')
        for episode in episodes:
            episode_title = episode.get('title', '')
            episode_num = 'EPISÓDIO {}'.format(episode.get('epi_num', 0))
            episode_title = corrigir_texto(episode_title, 'upper')
            if episode_num == episode_title:
                episode_title = ''
            episode_name = '{}{}'.format(episode_num, ' - %s'%episode_title if episode_title else '')
            episode_id = episode.get('ID', 0)
            air_date = converter_data(episode.get('air_date', ''))
            is_released = status_episodio(air_date)
            if is_released:
                episode_name = "%s [COLOR gold](%s)[/COLOR]"%(episode_num, air_date)
            description = substituir_data_lancamento(description, air_date)
            info = '[B][COLOR gold]Título: [/COLOR]%s[/B][CR]'%corrigir_texto(episode_title if episode_title else episode_num, 'title') + description
            addLink('[B]%s[/B]'%episode_name,'resolver5_episodes=%s/%s'%(link,episode_id),16,iconimage,fanart,info,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('onedrive='):
        try:
            import ast
            url = ast.literal_eval(url.split('onedrive=')[1])
            count = 1
            if len(url) > 1:
                for temp in url:
                    addDir('[B][COLOR white]%sª TEMPORADA[/COLOR][/B]'%count,[(temp,'#onedrive_temp=')],31,iconimage,fanart,description,'','')
                    count += 1
            else:
                token,auth = url[0]
                html = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x70\x69\x2e\x6f\x6e\x65\x64\x72\x69\x76\x65\x2e\x63\x6f\x6d\x2f\x76\x31\x2e\x30\x2f\x64\x72\x69\x76\x65\x73\x2f\x7b\x30\x7d\x2f\x69\x74\x65\x6d\x73\x2f\x7b\x31\x7d\x2f\x63\x68\x69\x6c\x64\x72\x65\x6e\x3f\x25\x32\x34\x74\x6f\x70\x3d\x31\x30\x30\x26\x25\x32\x34\x65\x78\x70\x61\x6e\x64\x3d\x74\x68\x75\x6d\x62\x6e\x61\x69\x6c\x73\x25\x32\x43\x6c\x65\x6e\x73\x65\x73\x25\x32\x43\x74\x61\x67\x73\x26\x73\x65\x6c\x65\x63\x74\x3d\x2a\x25\x32\x43\x6f\x63\x72\x25\x32\x43\x77\x65\x62\x44\x61\x76\x55\x72\x6c\x25\x32\x43\x73\x68\x61\x72\x65\x70\x6f\x69\x6e\x74\x49\x64\x73\x25\x32\x43\x69\x73\x52\x65\x73\x74\x72\x69\x63\x74\x65\x64\x25\x32\x43\x63\x6f\x6d\x6d\x65\x6e\x74\x53\x65\x74\x74\x69\x6e\x67\x73\x25\x32\x43\x73\x70\x65\x63\x69\x61\x6c\x46\x6f\x6c\x64\x65\x72\x25\x32\x43\x63\x6f\x6e\x74\x61\x69\x6e\x69\x6e\x67\x44\x72\x69\x76\x65\x50\x6f\x6c\x69\x63\x79\x53\x63\x65\x6e\x61\x72\x69\x6f\x56\x69\x65\x77\x70\x6f\x69\x6e\x74\x26\x75\x6d\x70\x3d\x31\x26\x61\x75\x74\x68\x4b\x65\x79\x3d\x7b\x32\x7d'.format(token.split('!')[0].lower(),token,auth))
                listar = json.loads(html).get('value')
                count = 1
                for values in listar:
                    addLink('[B]EPISÓDIO %s[/B]'%count,'onedrive=%s'%values.get('@content.downloadUrl'),16,iconimage,fanart,description,'','')
                    count += 1
        except:
            xbmcgui.Dialog().ok('Aviso:', '[B]Avise um moderador sobre esse problema.[CR][COLOR gold]OneDrive - Código: 404[/COLOR][/B]')
        xbmcplugin.endOfDirectory(addon_handle)
    elif '#onedrive_temp=' in url:
        try:
            import ast
            url = ast.literal_eval(url)
            token,auth = url[0][0]
            html = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x61\x70\x69\x2e\x6f\x6e\x65\x64\x72\x69\x76\x65\x2e\x63\x6f\x6d\x2f\x76\x31\x2e\x30\x2f\x64\x72\x69\x76\x65\x73\x2f\x7b\x30\x7d\x2f\x69\x74\x65\x6d\x73\x2f\x7b\x31\x7d\x2f\x63\x68\x69\x6c\x64\x72\x65\x6e\x3f\x25\x32\x34\x74\x6f\x70\x3d\x31\x30\x30\x26\x25\x32\x34\x65\x78\x70\x61\x6e\x64\x3d\x74\x68\x75\x6d\x62\x6e\x61\x69\x6c\x73\x25\x32\x43\x6c\x65\x6e\x73\x65\x73\x25\x32\x43\x74\x61\x67\x73\x26\x73\x65\x6c\x65\x63\x74\x3d\x2a\x25\x32\x43\x6f\x63\x72\x25\x32\x43\x77\x65\x62\x44\x61\x76\x55\x72\x6c\x25\x32\x43\x73\x68\x61\x72\x65\x70\x6f\x69\x6e\x74\x49\x64\x73\x25\x32\x43\x69\x73\x52\x65\x73\x74\x72\x69\x63\x74\x65\x64\x25\x32\x43\x63\x6f\x6d\x6d\x65\x6e\x74\x53\x65\x74\x74\x69\x6e\x67\x73\x25\x32\x43\x73\x70\x65\x63\x69\x61\x6c\x46\x6f\x6c\x64\x65\x72\x25\x32\x43\x63\x6f\x6e\x74\x61\x69\x6e\x69\x6e\x67\x44\x72\x69\x76\x65\x50\x6f\x6c\x69\x63\x79\x53\x63\x65\x6e\x61\x72\x69\x6f\x56\x69\x65\x77\x70\x6f\x69\x6e\x74\x26\x75\x6d\x70\x3d\x31\x26\x61\x75\x74\x68\x4b\x65\x79\x3d\x7b\x32\x7d'.format(token.split('!')[0].lower(),token,auth))
            listar = json.loads(html).get('value')
            count = 1
            for values in listar:
                addLink('[B]EPISÓDIO %s[/B]'%count,'onedrive=%s'%values.get('@content.downloadUrl'),16,iconimage,fanart,description,'','')
                count += 1
        except:
            xbmcgui.Dialog().ok('Aviso:', '[B]Avise um moderador sobre esse problema.[CR][COLOR gold]OneDrive - Código: 404[/COLOR][/B]')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('doramas_resolver1='):
        html = getMovieData('\x68\x74\x74\x70\x73\x3a\x2f\x2f\x64\x6f\x72\x61\x6d\x61\x73\x6f\x6e\x6c\x69\x6e\x65\x2e\x6e\x65\x74\x2f\x62\x72\x2f\x73\x65\x72\x69\x65\x73\x2f\x25\x73\x2f'%url.split('doramas_resolver1=')[1]).replace("'",'"').replace(' </div>','</div>')
        if '\x3c\x62\x6f\x64\x79\x20\x69\x64\x3d\x22\x65\x72\x72\x6f\x72\x2d\x70\x61\x67\x65\x22\x3e' in html:
            xbmcgui.Dialog().ok('Aviso:', '[B]Em manutenção - Aguarde...[/B]')
            exit()
        if not re.findall('\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x63\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x75\x6c\x3e',html):
            xbmcgui.Dialog().ok('Aviso:', '[B]Erro ao carregar o Dorama - Avise um moderador ou aguarde a atualização.[/B]')
            exit()
        seasons = re.compile('\x3c\x64\x69\x76\x20\x63\x6c\x61\x73\x73\x3d\x22\x73\x65\x2d\x63\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x75\x6c\x3e',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)
        for ignore in seasons:
            if '\x3c\x6c\x69\x20\x63\x6c\x61\x73\x73\x3d\x22\x6e\x6f\x6e\x65\x22\x3e' in ignore:
                seasons.pop()
        if len(seasons) > 1:
            count_temp = 1
            for season in seasons:
                addDir('[B][COLOR white]%sª TEMPORADA[/COLOR][/B]'%count_temp,'doramas_resolver1_temp=%s'%season,31,iconimage,fanart,description,'','')
                count_temp += 1
        else:
            addLink('[B][COLOR gold]1ª TEMPORADA[/COLOR][/B]','here',16,iconimage,fanart,description,'','')
            seasons = re.compile('\x3c\x61\x20\x68\x72\x65\x66\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x61\x3e',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(seasons[0])
            for season,title in seasons:
                addLink('[B]%s[/B]'%title.upper(),'doramas_resolver1='+season,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('doramas_resolver1_temp='):
        html = url.split('doramas_resolver1_temp=')[1]
        addLink(name.replace('[COLOR white]','[COLOR gold]'),'here',16,iconimage,fanart,description,'','')
        seasons = re.compile('\x3c\x61\x20\x68\x72\x65\x66\x3d\x22\x28\x2e\x2b\x3f\x29\x22\x3e\x28\x2e\x2b\x3f\x29\x3c\x2f\x61\x3e',re.IGNORECASE|re.DOTALL|re.MULTILINE).findall(html)
        for season,title in seasons:
            addLink('[B]%s[/B]'%title.upper(),'doramas_resolver1='+season,16,iconimage,fanart,description,'','')
        xbmcplugin.endOfDirectory(addon_handle)
    elif url.startswith('#doramas_menu'):
        link = '\x68\x74\x74\x70\x73\x3a\x2f\x2f\x67\x69\x73\x74\x2e\x67\x69\x74\x68\x75\x62\x75\x73\x65\x72\x63\x6f\x6e\x74\x65\x6e\x74\x2e\x63\x6f\x6d\x2f\x73\x6b\x79\x72\x69\x73\x6b\x2f\x31\x36\x30\x37\x30\x33\x34\x37\x66\x32\x30\x63\x38\x37\x63\x37\x32\x35\x34\x30\x66\x39\x66\x38\x30\x35\x62\x35\x37\x61\x36\x36\x2f\x72\x61\x77\x2f\x44\x6f\x72\x61\x6d\x61\x73\x42\x61\x73\x65'
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]PESQUISAR DORAMAS[/COLOR][/B]','#pesquisar_doramas',20,iconimage,fanart,'[B][COLOR white]PESQUISE SEU DORAMA FAVORITO[/COLOR][/B]','','')
        addDir('[B][COLOR blue]●[/COLOR][COLOR firebrick]●[/COLOR] [COLOR white]TODOS DORAMAS[/COLOR][/B]',link,1,iconimage,fanart,'[B][COLOR white]OS MELHORES DORAMAS DO [COLOR gold]MUNDO[/COLOR] EM UM SÓ LUGAR[/COLOR][/B]','','')
        xbmcplugin.endOfDirectory(addon_handle)