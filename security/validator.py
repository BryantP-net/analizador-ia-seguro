import re

def sanitizar_texto(texto: str) -> str:
    """
    Limpia el texto entrante para prevenir comportamientos inesperados 
    o caracteres de control maliciosos.
    """
    if not texto:
        return ""
    # Eliminamos caracteres extraños o scripts sospechosos, permitiendo texto limpio
    texto_limpio = re.sub(r'[<>/{}\[\]\\^`~]', '', texto)
    return texto_limpio.strip()