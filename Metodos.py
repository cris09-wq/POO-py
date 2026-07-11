
# EJERCICIO 1
# class Estudienate:
#     def __init__(self, nombre, nota1, nota2):
#         self.nombre = nombre
#         self.nota1 = nota1
#         self.nota2 = nota2

#     def obtener_nota_promedio(self):
#         promedio = (self.nota1 + self.nota2) /2
#         return promedio
    
#     def mostrar_infromacion(self):
#         promedio = self.obtener_nota_promedio()
#         print(f" Informaciòn del Estudiante ")
#         print(f"Nombre: {self.nombre}")
#         print(f"Nota 1: {self.nota1}")
#         print(f"Promedio: {promedio:2f}")

# Estudienate1 = Estudienate("juan Perez", 4.5, 3.8)
# Estudienate1.mostrar_infromacion()



# EJERCICIO 2
# class Estudiante:
#     def __init__(self, nombre, nota1, nota2):
#         self.__nombre = nombre
#         self.set_nota1(nota1)
#         self.set_nota2(nota2)

#     def set_nota1(self, nota1):
#         if 0 <= nota1 <= 5:
#             self.__nota1 = nota1
#         else:
#             print(f"Error: La nota {nota1} no es válida. Debe estar entre 0 y 5.")
#             self.__nota1 = 0

#     def set_nota2(self, nota2):
#         if 0 <= nota2 <= 5:
#             self.__nota2 = nota2
#         else:
#             print(f"Error: La nota {nota2} no es válida. Debe estar entre 0 y 5.")
#             self.__nota2 = 0

#     def get_nombre(self):
#         return self.__nombre

#     def obtener_nota_promedio(self):
#         return (self.__nota1 + self.__nota2) / 2

#     def mostrar_informacion(self):
#         print(f"--- Información del Estudiante ---")
#         print(f"Nombre: {self.__nombre}")
#         print(f"Nota 1: {self.__nota1}")
#         print(f"Nota 2: {self.__nota2}")
#         print(f"Promedio: {self.obtener_nota_promedio():.2f}")

# estudiante = Estudiante("Ana García", 4.5, 6.0) # La nota 6.0 será rechazada
# estudiante.mostrar_informacion()



# EJERCICIO 3

# class Estudiante:
#     def __init__(self, nombre, nota1, nota2):
#         self.__nombre = nombre
#         self.set_nota1(nota1)
#         self.set_nota2(nota2)

#     def set_nota1(self, nota1):
#         self.__nota1 = nota1 if 0 <= nota1 <= 5 else 0

#     def set_nota2(self, nota2):
#         self.__nota2 = nota2 if 0 <= nota2 <= 5 else 0

#     def obtener_nota_promedio(self):
#         return (self.__nota1 + self.__nota2) / 2

#     def __str__(self):
#         return f"Estudiante: {self.__nombre} | Promedio: {self.obtener_nota_promedio():.2f}"

# estudiante1 = Estudiante("Carlos Ruiz", 4.0, 5.0)
# print(estudiante1)




# EJERCICIO 4

# class Estudiante:
#     __institucion = "Universidad Nacional"
#     __contador_estudiantes = 0

#     def __init__(self, nombre, nota1, nota2):
#         self.__nombre = nombre
#         self.set_nota1(nota1)
#         self.set_nota2(nota2)
#         Estudiante.__contador_estudiantes += 1

#     @classmethod
#     def cambiar_institucion(cls, nueva_institucion):
#         cls.__institucion = nueva_institucion

#     @classmethod
#     def obtener_total_estudiantes(cls):
#         return cls.__contador_estudiantes

#     def set_nota1(self, nota1):
#         self.__nota1 = nota1 if 0 <= nota1 <= 5 else 0

#     def set_nota2(self, nota2):
#         self.__nota2 = nota2 if 0 <= nota2 <= 5 else 0

#     def obtener_nota_promedio(self):
#         return (self.__nota1 + self.__nota2) / 2

#     def __str__(self):
#         return (f"Estudiante: {self.__nombre} | "
#                 f"Institución: {Estudiante.__institucion} | "
#                 f"Promedio: {self.obtener_nota_promedio():.2f}")

# estudiante1 = Estudiante("Juan", 4.0, 5.0)
# estudiante2 = Estudiante("Maria", 3.5, 4.0)

# print(estudiante1)
# print(f"Total estudiantes: {Estudiante.obtener_total_estudiantes()}")

# Estudiante.cambiar_institucion("Universidad Tecnológica")

# print("\n--- Después de cambiar la institución ---")
# print(estudiante1)
# print(estudiante2)




# EJERCICIO 5

# from tabulate import tabulate

# class Estudiante:
    
#     @classmethod
#     def ver_escala(cls):
#         datos = [
#             ["0 a 2.9", "BAJA"],
#             ["3 a 3.9", "MEDIA"],
#             ["4 a 4.5", "ALTA"],
#             ["4.6 a 5", "SOBRESALIENTE"]
#         ]
        
#         encabezados = ["Nota", "Escala"]
        
#         print("\n--- Escala de Calificaciones ---")
#         print(tabulate(datos, headers=encabezados, tablefmt="grid"))

# Estudiante.ver_escala()





# EJERCICIO 6

# class Videojuego:
#     __total_videojuegos = 0

#     def __init__(self, nombre, categoria, precio, plataforma):
#         self.nombre = nombre
#         self.categoria = categoria
#         self.__plataforma = plataforma
#         self.set_precio(precio)
#         Videojuego.__total_videojuegos += 1

#     def set_precio(self, precio):
#         if precio >= 0:
#             self.__precio = precio
#         else:
#             print(f"Error: El precio de {self.nombre} no puede ser negativo. Se asignó 0.")
#             self.__precio = 0

#     def aplicar_descuento(self, porcentaje):
#         if 0 < porcentaje <= 100:
#             descuento = self.__precio * (porcentaje / 100)
#             self.__precio -= descuento
#         else:
#             print("Error: Porcentaje de descuento no válido.")

#     @classmethod
#     def obtener_total_registrados(cls):
#         return cls.__total_videojuegos

#     def __str__(self):
#         return (f"--- Videojuego: {self.nombre} ---\n"
#                 f"Categoría: {self.categoria} | Plataforma: {self.__plataforma}\n"
#                 f"Precio actual: ${self.__precio:,.2f}\n")

# juego1 = Videojuego("The Legend of Zelda", "Aventura", 60, "Switch")
# juego2 = Videojuego("Cyberpunk 2077", "RPG", 50, "PC")

# juego1.aplicar_descuento(20)

# print(juego1)
# print(juego2)
# print(f"Total de videojuegos en catálogo: {Videojuego.obtener_total_registrados()}")





# EJERCICIO 7

# class Pelicula:
#     # Atributo de clase para el conteo total
#     __total_peliculas = 0

#     def __init__(self, titulo, genero, duracion, clasificacion, calificacion):
#         self.titulo = titulo
#         self.genero = genero
#         self.duracion = duracion
#         self.clasificacion = clasificacion
#         self.set_calificacion(calificacion)
#         Pelicula.__total_peliculas += 1

#     def set_calificacion(self, calificacion):
#         # Validación: debe estar entre 1 y 5
#         if 1 <= calificacion <= 5:
#             self.__calificacion = calificacion
#         else:
#             print(f"Error: La calificación para '{self.titulo}' debe estar entre 1 y 5. Se asignó 1.")
#             self.__calificacion = 1

#     def get_calificacion(self):
#         return self.__calificacion

#     @classmethod
#     def get_total_peliculas(cls):
#         return cls.__total_peliculas

#     def __str__(self):
#         return (f"Película: {self.titulo} | Género: {self.genero} | "
#                 f"Duración: {self.duracion} min | Clasificación: {self.clasificacion} | "
#                 f"Calificación: {self.__calificacion}/5")

# catalogo = []
# continuar = "s"

# print("--- Registro de Películas CinePlus ---")
# while continuar.lower() == "s":
#     titulo = input("Título: ")
#     genero = input("Género: ")
#     duracion = int(input("Duración (minutos): "))
#     clasificacion = input("Clasificación (ej: PG, R, G): ")
#     calificacion = float(input("Calificación del usuario (1-5): "))
#     nueva_pelicula = Pelicula(titulo, genero, duracion, clasificacion, calificacion)
#     catalogo.append(nueva_pelicula)
    
#     continuar = input("¿Deseas agregar otra película? (s/n): ")

# print("\n--- Catálogo de CinePlus ---")
# suma_calificaciones = 0
# for p in catalogo:
#     print(p)
#     suma_calificaciones += p.get_calificacion()

# if len(catalogo) > 0:
#     promedio = suma_calificaciones / len(catalogo)
#     print(f"\nTotal de películas registradas: {Pelicula.get_total_peliculas()}")
#     print(f"Promedio de calificaciones del catálogo: {promedio:.2f}")





# POO
# class Persona: 
#     def __init__(self, nombre, edad):
#         self.__nombre = nombre
#         self.__edad = edad

#     def complir_años(self):
#         self.__edad += 1

#     def devolver_nombre(self):
#         return self.__nombre
    
#     def devolver_edad(self):
#         return self.__edad
    

# class Empleado(Persona):
#     pass

# emp = Empleado ("Juan", 30)
# emp.complir_años()
# emp.salario = 1_500_000
# print (f"nombre del empleado: {emp.devolver_nombre()}")
# print (f"edad del empleado {emp.devolver_edad()}")
# print (f"salario del empleado {emp.salario}")





# SUPER()

# class Persona: 
#       def __init__(self, nombre, edad):
#           self.__nombre = nombre
#           self.__edad = edad

#       def complir_años(self):
#           self.__edad += 1

#       def devolver_nombre(self):
#           return self.__nombre
    
#       def devolver_edad(self):
#           return self.__edad
    

#  class Empleado(Persona):
#      def __init__(self, nombre, edad, salario):
#          super().__init__(nombre, edad)
#          self.__salario = salario

#      def devolver_salario(self):
#          return self.__salario
    
#  emp = Empleado ("Juan", 30, 1_500_000)
#  emp.complir_años()
#  print (f"nombre del empleado: {emp.devolver_nombre()}")
#  print (f"edad del empleado: {emp.devolver_edad()}")
#  print (f"salario del empleado: {emp.devolver_salario()}")






#  issubclass()
#  print (issubclass(Empleado, Persona))
#  print (issubclass(Persona, Empleado)) 





# class Persona:
#     def __init__(self, nombre,edad):
#         self.nombre = nombre
#         self.edad =  edad

# class Musico:
#     def __init__(self, instrumento, genero):
#         self.intrumento = instrumento
#         self.genero = genero

# class Estudiante:
#     def __init__(self, escuela, promedio):
#         self.escuela = escuela
#         self.promedio = promedio

# class EstudianteMusico(Estudiante, Persona, Musico):
#     def __init__(self, nombre, edad, instrumento, genero, escuela, promedio):
#         Persona.__init__(self, nombre, edad)
#         Musico.__init__(self, instrumento, genero)
#         Estudiante.__init__(self, escuela, promedio)

#     def tocar_instrumento(self):
#         print (f"{self.nombre} esta tocando el {self.intrumento}.")

#     def estudiar(self):
#         print (f"{self.nombre} esta estudiando en {self.escuela}")

#     def mostrar_promedio(self):
#         print (f"{self.nombre} tiene un promedio de {self.promedio}")

# est_musico = EstudianteMusico("Juan", 28, "guitarra", "balada", "bellas artes", 4.5)
# est_musico.tocar_instrumento()
# est_musico.estudiar()
# est_musico.mostrar_promedio()



# class Vehiculo:
#     def __init__(self,modelo):
#         self.modelo = modelo

# class Persona:
#     def __init__(self, nombre):
#         self.nombre = nombre
#         self.vehiculo = None

#     def comprar_vehiculo(self, vehiculo:Vehiculo):
#         self.vehiculo = vehiculo

#     def conducir_vehiculo(self):
#         if self.vehiculo is not None:
#             print(f"{self.nombre} esta conduciendo un vehiculo {self.vehiculo.modelo}")
#         else:
#             print(f"{self.nombre} no esta conduciendo ningun vehiculo")
    
# Persona1= Persona("juan")
# Vehiculo1 = Vehiculo("Toyota")
# Persona1.comprar_vehiculo(Vehiculo)
# Persona1.conducir_vehiculo()

# Persona2 = Persona("Pedro")
# Persona2.conducir_vehiculo()




# class Persona: 
#     def __init__(self, nombre, celular=None):
#         self.nombre = nombre
#         if celular is not None:
#             self.set_celular(celular)
    
#     def set_celular(self, celular):
#         self.celular = celular

#     def ver_info(self):
#         if self.celular is not None:
#             return f"{self.nombre} tiene el celular {self.celular.numero}"
#         else:
#             return f"{self.nombre} no tiene celular"
    
# class Celular:
#     def __init__(self, numero):
#         self.numero = numero
#         self.propietario = None

#     def set_propietario(self, propietario:Persona):
#         self.propietario = propietario
#         self.propietario.set_celular(self)
    
    
#     def ver_info(self):
#         if self.propietario is not None:
#             return f"El celular {self.numero} pertenece a: {self.propietario.nombre}"
#         else:
#             return f"El celular {self.numero} no tiene propietario"
        
# p = Persona("Juan")
# c = Celular (3107864034)

# c.set_propietario(p)
# p.set_celular(c)

# print("informacion de la persona", p.ver_info())
# print("informacion del celular", c.ver_info())







# class Celular:
#     def __init__(self, numero):
#         self.numero = numero
    
# class Persona:
#     def __init__(self, nombre):
#         self.nombre = nombre
#         self.celulares = []

#     def agregar_celualr(self, celular:Celular):
#         self.celulares.append(celular)
    
#     def mostrar_celular(self):
#         print ("Celulares de ", self)
#         for cel in self.celulares:
#             print (cel.numero)

#     def quitar_celular(self, num):
#         for c in self.celulares:
#             if c.numero == num:
#                 self.celulares.remove(c)

#     def __str__(self):
#         return self.nombre
    
# p = Persona ("Juan")
# c1 = Celular (324638)
# c2 = Celular (358799)
# c3 = Celular (5868233)

# p.agregar_celualr(c1)
# p.agregar_celualr(c2)
# p.agregar_celualr(c3)

# p.mostrar_celular()
# p.quitar_celular(324638)
# p.mostrar_celular()

# print("numero del cel 3: ", c3.numero)



class Celular:
    def __init__(self, numero):
        self.numero = numero

class Persona:
    def __init__(self,nombre, numero_cel):
        self.nombre = nombre
        self.celular = Celular(numero_cel)

    def ver_info(self):
        print (f"soy {self.nombre} y tengo un celular numero {self.celular.numero}")

p = Persona("Juan", 300245)
p.ver_info()
print(p.celular.numero)