import os
carpeta= os.path.join("catlogo","reportes")
os.makedirs(carpeta, exist_ok=True)
ruta= os.path.join(carpeta,"mayo.csv")
with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write("productos, total\n")

nombre= os.path.basename(ruta)
base,extension =os.path.splitext(nombre)
print("ruta abosoluta", os.path.abspath(ruta))
print("nombre base",base,"|Extension",extension)
print("archivo", os.path.isfile(ruta))
print("carpeta", os .path.isdir(ruta))
print("carpeta padre", os.path.isdir(os.path.dirname(ruta)))