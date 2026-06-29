from openai import OpenAI
from config.settings import OPENAI_API_KEY

def analizar_sentimiento_resena(texto_resena: str) -> str:
    """Conecta con la IA para clasificar la reseña del cliente."""
    try:
        # Inicialización segura usando la variable importada de config
        client = OpenAI(api_key=OPENAI_API_KEY)
        
        prompt = (
            f"Analiza la siguiente reseña de un cliente y clasifícala "
            f"ESTRICTAMENTE en una sola palabra: 'POSITIVA', 'NEUTRAL' o 'CRÍTICA'.\n\n"
            f"Reseña: \"{texto_resena}\""
        )
        
        respuesta = client.chat.completions.create(
            model="gpt-4o-mini", # Modelo rápido y económico ideal para microservicios en 2026
            messages=[{"role": "user", "content": prompt}],
            temperature=0, # Temperatura 0 para respuestas ultra precisas y predecibles
            max_tokens=10
        )
        return respuesta.choices[0].message.content.strip()
    except Exception as e:
        print(f"[ERROR] Fallo al conectar con el servicio de IA: {e}")
        return "ERROR_ANALISIS"