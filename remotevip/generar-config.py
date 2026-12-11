# Genera clientes.json y tecnicos.json (config de compilacion RemoteVIP).
# Nada aqui es secreto: servidor e IP son publicos, la key es la clave PUBLICA de hbbs.
import json, base64, os
D = os.path.dirname(os.path.abspath(__file__))
RAW = "https://raw.githubusercontent.com/gabantos/rdgen/master/remotevip"
SERVER, KEY, API = "24.144.85.37", "4mBdEtcFmUj5xjsXVPhQ9KgwnM15DhHlFWxz8ZOhyds=", "https://remoto.sistemasvip.com"

PERMISOS = {k: "Y" for k in ["enable-keyboard","enable-clipboard","enable-file-transfer","enable-audio",
    "enable-tunnel","enable-remote-restart","enable-block-input","enable-remote-printer","enable-terminal"]}
PERMISOS.update({"access-mode":"full","enable-record-session":"N","enable-camera":"N",
    "allow-remote-config-modification":"N","direct-server":"N","enable-lan-discovery":"N",
    "allow-auto-disconnect":"N","allow-remove-wallpaper":"Y","hide-powered-by-me":"Y",
    "custom-rendezvous-server":SERVER,"relay-server":SERVER,"api-server":API,"key":KEY})

def custom(variante):
    app = "SoporteRemoto" if variante == "neutro" else "RemoteVIP"
    c = {"app-name":app,"override-settings":dict(PERMISOS),"default-settings":{}}
    o, d = c["override-settings"], c["default-settings"]
    if variante in ("cliente", "neutro"):
        c["conn-type"] = "incoming"            # solo recibe conexiones
        c["disable-settings"] = "Y"            # sin configuracion
        c["disable-ab"] = "Y"; c["disable-account"] = "Y"; c["disable-installation"] = "N"
        o["hide-tray"] = "Y"                   # sin icono en el reloj
        o["hide-stop-service"] = "Y"
        o["allow-command-line-settings-when-settings-disabled"] = "Y"  # el instalador pone la clave permanente
        o["disable-change-id"] = "Y"
        # invisible de fabrica (el panel lo puede apagar por equipo)
        d["approve-mode"] = "password"; d["verification-method"] = "use-permanent-password"; d["allow-hide-cm"] = "Y"
    elif variante == "android":
        # Android no puede ocultarse ni tiene donde poner clave permanente: acepta con clic o clave temporal
        c["conn-type"] = "incoming"; c["disable-ab"] = "Y"; c["disable-account"] = "Y"
        d["approve-mode"] = "both"; d["verification-method"] = "use-both-passwords"
    else:
        d["verification-method"] = "use-both-passwords"
    return base64.b64encode(json.dumps(c).encode()).decode()

for variante, archivo in [("cliente","clientes"),("tecnico","tecnicos"),("android","android"),("neutro","neutro")]:
    neutro = variante == "neutro"
    env = {"server":SERVER,"serverPort":"21116","key":KEY,"apiServer":API,"custom":custom(variante),
        "uuid":"remotevip-"+variante,
        "iconlink_url":RAW+("/icon-neutro.png#" if neutro else "/icon.png#"),"iconlink_uuid":"x","iconlink_file":"x",
        "logolink_url":"false" if neutro else RAW+"/logo.png#","logolink_uuid":"x","logolink_file":"x",
        "privacylink_url":"false","privacylink_uuid":"false","privacylink_file":"false",
        "appname":"SoporteRemoto" if neutro else "RemoteVIP","genurl":"","themeColor":"#26a69a" if neutro else "#1e5bd8","themeSurfaceLight":"","themeSurfaceDark":"",
        "themeMeColor":"","urlLink":"https://rustdesk.com" if neutro else "https://sistemasvip.com","downloadLink":"https://rustdesk.com/download" if neutro else "https://remoto.sistemasvip.com/manual",
        "delayFix":"false","rdgen":"true","xOffline":"false","removeNewVersionNotif":"true",
        "update_public_key":"","compname":"Soporte Remoto" if neutro else "SistemasVIP","androidappid":"com.sistemasvip.remotevip",
        "filename":("SoporteRemoto" if neutro else "RemoteVIP-"+{"cliente":"Cliente","tecnico":"Tecnico","android":"Android","neutro":"Neutro"}[variante])}
    json.dump(env, open(os.path.join(D,archivo+".json"),"w"), indent=1)
    print(archivo, "ok")
