import pymupdf4llm
import pathlib

def convertir_pdf_a_markdown(ruta_pdf, ruta_salida):
    # Transforma el contenido del documento PDF a una cadena de texto en formato Markdown.
    texto_markdown = pymupdf4llm.to_markdown(ruta_pdf)

    # Crea y abre el archivo de salida para escribir el texto extraído en codificación UTF-8.
    pathlib.Path(ruta_salida).write_bytes(texto_markdown.encode("utf-8"))

def procesar_directorio_actual():
    # Define el directorio actual donde se encuentra ejecutando el script.
    directorio_actual = pathlib.Path(".")
    
    # Busca todos los archivos con extensión .pdf en el directorio actual.
    archivos_pdf = directorio_actual.glob("*.pdf")
    
    # Itera sobre cada archivo PDF encontrado en el directorio.
    for ruta_pdf in archivos_pdf:
        # Extrae el nombre del archivo sin la extensión original.
        nombre_base = ruta_pdf.stem
        
        # Construye el nuevo nombre de archivo agregando el sufijo indicado.
        nombre_salida = f"markdown/{nombre_base}_markdown.md"
        
        try:
            # Ejecuta la conversión para el archivo actual.
            convertir_pdf_a_markdown(ruta_pdf, nombre_salida)
            print(f"Archivo procesado exitosamente: {ruta_pdf.name} -> {nombre_salida}")
        except Exception as e:
            # Captura errores individuales para no interrumpir el procesamiento de los demás archivos.
            print(f"Error al procesar {ruta_pdf.name}: {e}")

if __name__ == "__main__":
    procesar_directorio_actual()