import os
import pandas as pd
from config.settings import verificar_configuracion
from security.validator import sanitizar_texto
from utils.ai_handler import analizar_sentimiento_resena

def main():
    print("--- Iniciando Analizador de Reseñas Inteligente y Seguro ---")
    
    # 1. Control de Seguridad Inicial
    if not verificar_configuracion():
        return

    # 2. Datos de simulación (Imagina que estos datos vinieron de tu Scraper del Proyecto 1)
    resenas_crudas = [
        "El servicio fue excelente y la comida llegó calientita, me encantó.",
        "Normal, nada del otro mundo, tardaron un poco en atender.",
        "Pésimo servicio! Encontré un cabello en mi plato y el mesero fue grosero. <script>alert('hack')</script>", # Intento de inyección/XSS simulado
    ]

    resultados = []

    # 3. Procesamiento seguro y modular
    for i, resena in enumerate(resenas_crudas, 1):
        print(f"Procesando comentario {i}...")
        
        # Sanitizar entrada por seguridad
        comentario_seguro = sanitizar_texto(resena)
        
        # Analizar con IA
        clasificacion = analizar_sentimiento_resena(comentario_seguro)
        
        resultados.append({
            "ID": i,
            "Reseña Original": comentario_seguro,
            "Análisis IA": clasificacion
        })

    # 4. Generación estructurada del Reporte
    os.makedirs("output", exist_ok=True)
    df = pd.DataFrame(resultados)
    ruta_salida = os.path.join("output", "reporte_analisis_ia.xlsx")
    df.to_excel(ruta_salida, index=False)
    
    print(f"\n✅ Proceso terminado con éxito.")
    print(f"📊 Reporte de inteligencia de negocio guardado en: '{ruta_salida}'")

if __name__ == "__main__":
    main()