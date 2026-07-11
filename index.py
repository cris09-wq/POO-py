class Persona:
    def __init__(self, nombre, edad):
        self.set_nombre(nombre)
        self.set_edad(edad)

    def get_nombre(self):
        return self.__nombre
    
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_edad(self):
        return self.__edad
    
    def set_edad(self, edad):
        try:
            if edad >= 0:
                self.__edad = edad
            else:
                raise ValueError("La edad no puede ser negativa")
        except Exception as e:
            self.__edad = None
            print(e)

    