#Nombre del estudiante: Juan José Solarte Timaná
#Grupo: 487
#Programa: Ingeniería de Sistemas
#Código Fuente: autoría propia

#Paso 1: Definir la matriz con los datos de los títulos que seleccione [Título, Año, Calificación, Género]
#Añado las 7 películas seleccionadas
videoteca = [
    ["Dune: Part 2", 2024, 8.8, "Sci-Fi"],
    ["The Matrix", 1999, 8.7, "Sci-Fi"],
    ["Blade Runner", 1982, 8.1, "Sci-Fi"],
    ["Millennium Actress", 2001, 7.9, "Animación"],
    ["Parasites", 2019, 8.5, "Thriller"],
    ["Alien", 1979, 8.5, "Terror"],
    ["El show de Truman", 1998, 8.2, "Drama"]
]

#Paso 2: Función para contar los títulos que cumplen los criterios (módulo)
def contar_titulos_populares(matriz, umbral_calificacion, anio_limite):
    conteo = 0
    
    #Recorrer fila por fila la matriz de películas
    for pelicula in matriz:
        nombre_pelicula = pelicula[0]
        anio_pelicula = pelicula[1]
        calificacion_pelicula = pelicula[2]
        
        #aplicar la lógica de negocio: Calificación mayor o igual Y Año posterior o igual
        if calificacion_pelicula >= umbral_calificacion and anio_pelicula >= anio_limite:
            conteo = conteo + 1
            # Imprimimos en consola el nombre de la película que va clasificando
            print(f" - {nombre_pelicula}")
            
    return conteo

#programa principal consola

print("BIENVENIDO A LA VIDEOTECA DIGITAL")
print(f"Actualmente contamos con {len(videoteca)} títulos registrados.\n")

#pedimos los datos de los criterios de búsqueda al usuario

umbral = float(input("Ingrese la calificación mínima (Umbral de 1.0 a 10.0): "))
anio_limite = int(input("Ingrese el año límite (Posterior o igual a): "))

#mostrar resultados finales en pantalla
print("\nRESULTADOS\n")
print(f"Criterio 1: Calificación mayor o igual a {umbral}")
print(f"Criterio 2: Año de lanzamiento posterior o igual a {anio_limite}\n")
print("Películas encontradas:")

#llamamos a la función enviando la matriz y los datos capturados
resultado_final = contar_titulos_populares(videoteca, umbral, anio_limite)

print(f"\nTotal de títulos encontrados: {resultado_final}")