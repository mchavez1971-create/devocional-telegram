# 📖 Sistema Automatizado de Devocional 365 Días (Gratis)

Sistema completo y gratuito para distribuir un devocional diario durante los 365 días del año a través de **Aplicación Web móvil**, **Canal de Telegram automático** y **WhatsApp**, sin pagar servidores ni bases de datos.

## ✨ ¿Qué incluye este repositorio?
* **`index.html`**: Aplicación web ligera (HTML/CSS/JS) que detecta automáticamente el día del año (1 al 365), permite navegar entre días, guardar notas personales en el navegador del usuario (`localStorage`) y compartir por WhatsApp con un toque.
* **`devocionales.json`**: Base de datos estructurada con las 365 entradas (título, pasaje bíblico, reflexión, aplicación práctica y oración).
* **`enviar_telegram.py` + `.github/workflows/main.yml`**: Bot en Python ejecutado automáticamente todos los días mediante **GitHub Actions** para publicar el devocional en un canal de Telegram sin depender de una PC encendida.

## 🚀 Cómo usarlo o adaptarlo para tu comunidad
1. Haz clic en **Fork** (arriba a la derecha) o en **Code → Download ZIP** para obtener una copia.
2. **Para la Web / App móvil:** Sube `index.html` a **Vercel**, **Netlify** o **GitHub Pages** de forma gratuita.
3. **Para el Bot de Telegram diario:**
   * Crea un bot en `@BotFather` y agrégalo como administrador de tu canal.
   * En tu repositorio de GitHub ve a **Settings → Secrets and variables → Actions** y crea dos secretos: `TG_TOKEN` (tu token) y `TG_CHAT_ID` (`@usuario_de_tu_canal`).
   * Ajusta la hora en `.github/workflows/main.yml` (formato UTC) y actívalo en la pestaña **Actions**.
