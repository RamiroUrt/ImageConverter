

# 🖼️ Image Converter - Python

![Banner del proyecto](banner.png)


Un convertidor de imágenes desarrollado en **Python** utilizando la librería **Pillow (PIL)**.  
Permite convertir una imagen individual o múltiples imágenes dentro de una carpeta a distintos formatos populares.

Este proyecto fue creado con fines educativos para consolidar conceptos básicos e intermedios de Python como:
- Manejo de archivos y carpetas
- Funciones
- Manejo de errores
- Uso de librerías externas
- Interacción por consola (CLI)

---

## 🚀 Funcionalidades

- ✅ Convertir **una imagen** a otro formato
- ✅ Convertir **todas las imágenes de una carpeta**
- ✅ Soporta múltiples formatos de imagen
- ✅ Crea automáticamente la carpeta de destino si no existe
- ✅ Manejo básico de errores

---

## 🧩 Formatos soportados

- JPG / JPEG  
- PNG  
- GIF  
- BMP  
- TIFF  
- WEBP  

---

## 🛠️ Requisitos

- Python **3.8 o superior**
- Pillow

Instalación de dependencias:

```bash
pip install pillow
```

## ▶️ Uso
Ejecutar el programa desde la terminal:
```bash
python main.py
```

Al iniciar, el programa mostrará un menú:

```bash
Opciones:
1. Convertir una imagen
2. Convertir todas las imágenes en una carpeta
```

🔹 Convertir una imagen
---
El programa solicitará:

- Ruta de la imagen

- Formato de salida

- Carpeta de destino (opcional)

Ejemplo:
---
Ingrese la ruta de la imagen a convertir: ./imagenes/foto.png
Ingrese el formato de salida: jpg

## 🔹 Convertir múltiples imágenes

El programa convertirá todas las imágenes compatibles dentro de una carpeta.

Ejemplo:
---
Ingrese la carpeta de origen: ./imagenes
Ingrese el formato de salida: webp

⚠️ Notas importantes
---
Si no se especifica carpeta de destino, la imagen convertida se guardará en la misma carpeta de origen.

Solo se procesan archivos con extensiones soportadas.

El nombre original del archivo se mantiene.
