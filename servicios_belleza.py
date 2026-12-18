# Taller práctico - Semana 2
# Programación Orientada a Objetos

class ServicioBelleza:

    def __init__(self, nombre, precio, duracion):
        self.nombre = nombre
        self.precio = precio
        self.duracion = duracion

    def mostrar_informacion(self):
        print("Servicio:", self.nombre)
        print(f"Precio: ${self.precio:.2f}")
        print("Duración:", self.duracion, "minutos")

    def calcular_descuento(self, porcentaje):
        precio_final = self.precio * (1 - porcentaje / 100)
        print(f"Precio con descuento: ${precio_final:.2f}")


# Creación de dos objetos
servicio1 = ServicioBelleza("Manicure semipermanente", 15, 60)
servicio2 = ServicioBelleza("Extensiones de pestañas", 25, 90)

# Primer servicio
print("SERVICIO 1")
servicio1.mostrar_informacion()
servicio1.calcular_descuento(10)

print("---------------------------")

# Segundo servicio
print("SERVICIO 2")
servicio2.mostrar_informacion()
servicio2.calcular_descuento(10)