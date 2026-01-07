import qrcode

mitexto = input("Ingresa la URL: ")
img = qrcode.make(mitexto)

miimagen = input ("Ingrese el nombre del archivo para guardar el codigo qr: ")
img.save(f"{miimagen}.png")
print("Código QR generado y guardado exitosamente.")

# Código para generar un código QR a partir de una URL ingresada por el usuario.