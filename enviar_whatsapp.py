import json, datetime, webbrowser, urllib.parse

URL_WEB = "https://devocional-telegram-eight.vercel.app/"

datos = json.load(open("devocionales.json", encoding="utf-8"))
dia = min(365, datetime.date.today().timetuple().tm_yday)
x = datos[dia - 1]

texto = (
    f"*UN MINUTO CON DIOS \u2022 D\u00cdA {x['Dia_Correlativo']}*\n"
    f"*{x['Titulo']}*\n\n"
    f"\U0001F4D6 _{x['Texto_Biblico']}_\n\n"
    f"\U0001F4A1 *Reflexi\u00f3n:* {x['Reflexion_Teologica']}\n\n"
    f"\U0001F6E0 *Aplicaci\u00f3n:* {x['Aplicacion_Practica']}\n\n"
    f"\U0001F64F *Oraci\u00f3n:* _{x['Oracion']}_\n\n"
    f"\U0001F4F2 *Lee y guarda tus notas aqu\u00ed:* {URL_WEB}"
)

dominio = "web." + "whatsapp.com"
webbrowser.open("https://" + dominio + "/send?text=" + urllib.parse.quote(texto))



