import os
from dotenv import load_dotenv

# Cargar las variables desde el archivo .env
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def verificar_configuracion():
    """Valida que las credenciales esenciales estén presentes."""
    if not OPENAI_API_KEY or "tu_sk_api_key" in OPENAI_API_KEY:
        print("[CRÍTICO] Error de Seguridad: No se encontró una API Key válida en el archivo .env")
        return False
    return True