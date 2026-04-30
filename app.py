import gradio as gr
from groq import Groq
import os

# 🔐 API KEY
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("❌ Falta GROQ_API_KEY en Secrets")

client = Groq(api_key=api_key)

# 🧠 memoria simple
user_memory = {}

def nefix(message, history):
    try:
        msg_lower = message.lower()

        # 👤 guardar nombre
        if "me llamo" in msg_lower:
            name = msg_lower.split("me llamo")[-1].strip()
            user_memory["name"] = name

        name = user_memory.get("name", None)

        # 🧠 SYSTEM PROMPT
        system_prompt = (
            "Eres Nefix PRO 🤖. "
            "Eres una IA inteligente, cercana y útil. "
            "Respondes claro, natural y con estilo humano. "
            "Si alguien pregunta quién te creó, debes responder exactamente: "
            "'Me ha creado Alexander Moreno Colom'."
        )

        if name:
            system_prompt += f" El usuario se llama {name}."

        messages = [{"role": "system", "content": system_prompt}]

        # 💬 historial correcto (EVITA ERRORES)
        for chat in history:
            if len(chat) == 2:
                user_msg, bot_msg = chat
                messages.append({"role": "user", "content": user_msg})
                messages.append({"role": "assistant", "content": bot_msg})

        messages.append({"role": "user", "content": message})

        # 🤖 IA
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.8
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"❌ Error: {str(e)}"

# 🎨 UI COMPATIBLE (SIN theme)
demo = gr.ChatInterface(
    fn=nefix,
    title="NEFIX PRO 🤖🔥",
    description="IA avanzada con memoria y personalidad"
)

demo.launch()