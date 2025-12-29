from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# --- CONFIGURACIÓN ---
TOKEN = "7180086367:AAGK7tNAz5ZMFnS3URb1YXQpGs4f_4ZLTLw"
ID_GRUPO_ADMINS = -1002428631548 # Recuerda poner aquí el ID que obtuviste antes (ej: -100123456)

# [NUEVO] Pon aquí el usuario de tu bot TAL CUAL aparece en Telegram
USUARIO_BOT = "@Secre_swailowtail_bot"  

# --- FUNCIONES ---

async def manejar_mensajes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Verificamos que el mensaje sea texto (para evitar errores con stickers o fotos)
    if not update.message or not update.message.text:
        return

    mensaje = update.message.text
    chat_id = update.effective_chat.id
    usuario = update.message.from_user.username

    print(f"Chat ID: {chat_id} | Usuario: {usuario} | Dijo: {mensaje}")

    # Lógica 1: Peticiones
    if "#peticion" in mensaje.lower():
        if ID_GRUPO_ADMINS != 0:
            texto_para_admins = f"🚨 **NUEVA PETICIÓN** 🚨\n\n👤 De: @{usuario}\n📄 Mensaje: {mensaje}"
            await context.bot.send_message(chat_id=ID_GRUPO_ADMINS, text=texto_para_admins)
            await update.message.reply_text("✅ Petición enviada a los admins.")
        else:
            await update.message.reply_text("⚠️ Configura el ID_GRUPO_ADMINS en el código.")

    # [NUEVO] Lógica 2: Menciones
    elif USUARIO_BOT in mensaje:
        # Aquí defines qué responde el bot
        await update.message.reply_text(f"¡Hola @{usuario}! 👋 Estoy aquí y operativo. Escribe #peticion si necesitas ayuda de los admins.")

# --- EJECUCIÓN ---
if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    
    # Filtramos mensajes de texto que NO sean comandos
    handler_mensajes = MessageHandler(filters.TEXT & (~filters.COMMAND), manejar_mensajes)
    application.add_handler(handler_mensajes)
    
    print("🤖 El bot se ha iniciado. ¡Pruébalo mencionándolo!")
    application.run_polling()