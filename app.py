import os
from PIL import Image

def listar_formatos_soportados():
    """Muestra los formatos de imagen soportados por PIL."""
    formatos = ["JPG", "JPEG", "PNG", "GIF", "BMP", "TIFF", "WEBP"]
    print("Formatos de imagen soportados por PIL:")
    
    for formato in formatos:
        print(f"- {formato}")
    return formatos

def convertir_imagen(ruta_origen, formato_salida, carpeta_destino=None):
    """
    Convierte una imagen al formato especificado
    
    Args:
        ruta_origen: Ruta de la imagen a convertir.
        formato_salida: Formato al que se convertirá
        carpeta_destino: Carpeta donde se guardará la imagen convertida.
     
    Returns:
        str: Ruta de la imagen convertida o None si hubo error.
    """    
    
    try:
        # Verificar que la imagen exista
        if not os.path.exists(ruta_origen):
            raise FileNotFoundError(f"La imagen {ruta_origen} no existe.")

        # Abrir la imagen
        imagen = Image.open(ruta_origen)
        
        # Obtener información de la imagen 
        nombre_archivo = os.path.basename(ruta_origen)
        nombre_base = os.path.splitext(nombre_archivo)[0]
        
        # Determinar carpeta de destino 
        if carpeta_destino is None:
            carpeta_destino = os.path.dirname(ruta_origen)
            
        # Crear carpeta de destino si no existe 
        if not os.path.exists(carpeta_destino):
            os.makedirs(carpeta_destino)
            
        # Crear formato de salida
        formato_salida = formato_salida.lower().strip('.')
        ruta_salida = os.path.join(carpeta_destino, f"{nombre_base}.{formato_salida}")
        
        # Guardar imagen con el nuevo formato
        imagen.save(ruta_salida, formato=formato_salida.upper())
        print(f"Imagen convertida guardada en: {ruta_salida}")
        return ruta_salida
    
    except Exception as e:
        print(f"Error al convertir la imagen: {e}")
        return None
    
def convertir_multiples_imagenes(carpeta_origen, formato_salida, carpeta_destino=None):
    """
    Convierte múltiples imágenes al formato especificado.
    
    Args:
        carpeta_origen: Carpeta con las imágenes a convertir.
        formato_salida: Formato al que se convertirán las imágenes.
        carpeta_destino: Carpeta donde se guardarán las imágenes convertidas.
        
    Returns:
        int: Número de imágenes convertidas.
    """
    # Verificar que la carpeta exista
    if not os.path.exists(carpeta_origen):
        print(f"La carpeta {carpeta_origen} no existe.")
        return 0

    # Extensiones de imagen soportadas
    extensiones_soportadas = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.webp']
    
    # Contador de imágenes convertidas
    contador_convertidas = 0
    
    # Recorrer archivos en la carpeta de origen
    for archivo in os.listdir(carpeta_origen):
        ruta_archivo = os.path.join(carpeta_origen, archivo)
        
        # Verificar si es un archivo y si tiene una extensión soportada
        if os.path.isfile(ruta_archivo) and any(archivo.lower().endswith(ext) for ext in extensiones_soportadas):
            # Convertir la imagen
            if convertir_imagen(ruta_archivo, formato_salida, carpeta_destino):
                contador_convertidas += 1
    
    print(f"Total de imágenes convertidas: {contador_convertidas}")
    return contador_convertidas

def main():
    """Función principal del programa."""
    print("Iniciando el convertidor de imágenes...")
    listar_formatos_soportados()
    print("\nOpciones:")
    print("1. Convertir una imagen")
    print("2. Convertir todas las imágenes en una carpeta")
    
    opcion = input("Seleccione una opción (1/2): ")
    
    if opcion == '1':
        # Convertir Imagen
        ruta_imagen = input("Ingrese la ruta de la imagen a convertir: ")
        formato_salida = input("Ingrese el formato de salida (JPG, PNG, GIF, BMP, TIFF, WEBP): ")
        carpeta_destino = input("Ingrese la carpeta de destino (deje en blanco para usar la misma carpeta): ")
        
        if not carpeta_destino.strip():
            carpeta_destino = None
            
        convertir_imagen(ruta_imagen, formato_salida, carpeta_destino)
        
    elif opcion == '2':
        # Convertir múltiples imágenes
        carpeta_origen = input("Ingrese la carpeta de origen: ")
        formato_salida = input("Ingrese el formato de salida (JPG, PNG, GIF, BMP, TIFF, WEBP): ")
        carpeta_destino = input("Ingrese la carpeta de destino (deje en blanco para usar la misma carpeta): ")
        
        if not carpeta_destino.strip():
            carpeta_destino = None
            
        num_convertidas = convertir_multiples_imagenes(carpeta_origen, formato_salida, carpeta_destino)
        print(f"Total de imágenes convertidas: {num_convertidas}")
        
    else:
        print("Opción no válida. Saliendo del programa.")

if __name__ == "__main__":
    main()