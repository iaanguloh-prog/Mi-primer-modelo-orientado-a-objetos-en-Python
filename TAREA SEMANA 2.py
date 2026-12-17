# Desarrolle un programa básico en Python que represente un objeto del mundo real mediante 
# el uso de una clase. Puede seleccionar ejemplos como automóvil, libro, estudiante,
#  mascota, cuenta bancaria, producto u otro similar.

class Libro:
    """Clase que representa un libro en el mundo real."""

    def __init__(self, titulo, autor, paginas):
        # Atributos de la clase
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.leido = False  # Por defecto, un libro nuevo no se ha leído

    # Método 1: Muestra los datos del libro
    def mostrar_informacion(self):
        estado = "Leído" if self.leido else "Pendiente de lectura"
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")
        print(f"Estado: {estado}")
        print("*" * 60)

    # Método 2: Cambia el estado del libro a leído
    def marcar_como_leido(self):
        self.leido = True
        print(f"¡Has terminado de leer '{self.titulo}'!\n")

    # Método 3: Estima el tiempo de lectura (asumiendo 2 minutos por página)
    def calcular_tiempo_lectura(self):
        minutos = self.paginas * 2
        horas = minutos / 60
        print(f"Tiempo estimado para leer '{self.titulo}': {horas:.1f} horas.")


# --- Creación de objetos (instancias de la clase Libro) ---
libro1 = Libro("PROGRAMACIÓN ORIENTADA A OBJETOS", "ISAAC ANGULO HOLGUIN", 417)
libro2 = Libro("PYTHON Y LA POO", "JULIO CÉSAR HURTADO JERVES", 96)

# --- Uso de los métodos con los objetos ---
print(" ********** BIBLIOTECA VIRTUAL DE LA UEA ********** \n")

# Probamos el objeto 1
libro1.mostrar_informacion()
libro1.calcular_tiempo_lectura()
libro1.marcar_como_leido()
libro1.mostrar_informacion()

# Probamos el objeto 2
libro2.mostrar_informacion()
libro2.calcular_tiempo_lectura()