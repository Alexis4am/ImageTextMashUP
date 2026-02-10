from PIL import Image
import math

def texto_a_imagen(texto, nombre_archivo):
    # 1. Convertir texto a bytes (ASCII)
    data = [ord(c) for c in texto]
    
    # 2. Calcular tamaño de la imagen
    # Necesitamos 1 pixel para cada 3 caracteres (R, G, B)
    num_pixels = math.ceil(len(data) / 3)
    lado = math.ceil(math.sqrt(num_pixels))
    
    # Crear imagen negra
    img = Image.new('RGB', (lado, lado), color='black')
    pixels = img.load()
    
    # 3. Rellenar píxeles
    idx = 0
    for y in range(lado):
        for x in range(lado):
            if idx < len(data):
                r = data[idx]
                g = data[idx+1] if idx+1 < len(data) else 0
                b = data[idx+2] if idx+2 < len(data) else 0
                pixels[x, y] = (r, g, b)
                idx += 3
            else:
                break
                
    img.save(nombre_archivo)
    print(f"Imagen guardada en {nombre_archivo}")

def imagen_a_texto(nombre_archivo):
    img = Image.open(nombre_archivo)
    pixels = img.load()
    width, height = img.size
    
    texto_recuperado = ""
    
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            # Convertir solo si no es el relleno final (0)
            if r != 0: texto_recuperado += chr(r)
            if g != 0: texto_recuperado += chr(g)
            if b != 0: texto_recuperado += chr(b)
            
    return texto_recuperado

# --- USO ---
mi_texto = "La chica que me gusta se llama Soledad. Es muy bonita, la verdad opino que Todos deberiamos de blablablablabla"
texto_a_imagen(mi_texto, "secreto.png")

# Recuperar
texto = imagen_a_texto("secreto.png")
print("Texto recuperado:", texto)