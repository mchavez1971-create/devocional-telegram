import json, datetime, urllib.request, urllib.parse, os

TOKEN = os.environ["TG_TOKEN"]
CHAT_ID = os.environ["TG_CHAT_ID"]

datos = json.load(open("devocionales.json", encoding="utf-8"))
dia = min(365, datetime.date.today().timetuple().tm_yday)
x = datos[dia - 1]

texto = (
    f"\U0001F305 <b>UN MINUTO CON DIOS \u2022 D\u00cdA {x['Dia_Correlativo']}</b>\n"
    f"<b>{x['Titulo']}</b>\n\n"
    f"\U0001F4D6 <i>{x['Texto_Biblico']}</i>\n\n"
    f"\U0001F4A1 <b>Reflexi\u00f3n:</b> {x['Reflexion_Teologica']}\n\n"
    f"\U0001F6E0 <b>Aplicaci\u00f3n:</b> {x['Aplicacion_Practica']}\n\n"
    f"\U0001F64F <b>Oraci\u00f3n:</b> <i>{x['Oracion']}</i>\n\n"
    f"\U0001F64F <b>Oraci\u00f3n:</b> <i>{x['Oracion']}</i>\n\n"
    f"\U0001F4F2 <b>Lee y guarda tus notas aqu\u00ed:</b> https://vercel.app"
)


url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
data = urllib.parse.urlencode({"chat_id": CHAT_ID, "text": texto, "parse_mode": "HTML"}).encode()
urllib.request.urlopen(url, data=data)
print(f"Dia {dia} enviado correctamente a Telegram.")

