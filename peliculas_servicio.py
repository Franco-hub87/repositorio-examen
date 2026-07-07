import operaciones

def guardar_pelicula(peliculas):
    nombre = operaciones.validar_no_vacio("Nombre de la pelicula: ", "nombre")
    if buscar_pelicula_por_nombre(peliculas, nombre, mostrar=False):
        print(f"Ya existe una pelicula llamada '{nombre}'. No se guardo.")
        return
    anio = operaciones.validar_no_vacio("Año de la pelicula: ", "año")
    categoria = operaciones.validar_no_vacio("Categoria de la pelicula: ", "categoria")
    reparto = []
    print("Ingrese el reparto (deje vacio y presione Enter para terminar):")
    while True:
        actor = input("Actor/actriz: ").strip().lower()
        if actor == "":
            break
        reparto.append(actor)
    pelicula = {
        "nombre": nombre,
        "año": anio,
        "categoria": categoria,
        "reparto": reparto
    }
    peliculas.append(pelicula)
    print(f"Pelicula '{nombre}' guardada con exito.")


def mostrar_peliculas(peliculas):
    if not peliculas:
        print("No hay peliculas registradas.")
        return
    for i, peli in enumerate(peliculas, start=1):
        print(f"\n{i}. {peli['nombre'].title()} ({peli['año']}) - {peli['categoria'].title()}")
        print(f"   Reparto: {', '.join(peli['reparto']) if peli['reparto'] else 'sin reparto'}")


def buscar_pelicula_por_nombre(peliculas, nombre=None, mostrar=True):
    if nombre is None:
        nombre = operaciones.validar_no_vacio("Nombre de la pelicula a buscar: ", "nombre")
    for peli in peliculas:
        if peli["nombre"] == nombre:
            if mostrar:
                print(f"\nEncontrada: {peli['nombre'].title()} ({peli['año']}) - {peli['categoria'].title()}")
                print(f"Reparto: {', '.join(peli['reparto'])}")
            return peli
    if mostrar:
        print(f"No se encontro ninguna pelicula llamada '{nombre}'.")
    return None


def editar_pelicula(peliculas):
    nombre = operaciones.validar_no_vacio("Nombre de la pelicula a editar: ", "nombre")
    peli = buscar_pelicula_por_nombre(peliculas, nombre, mostrar=False)
    if peli is None:
        print(f"No se encontro ninguna pelicula llamada '{nombre}'.")
        return
    print(f"Editando '{peli['nombre'].title()}'. Deje vacio para no modificar un campo.")
    nueva_categoria = input(f"Nueva categoria (actual: {peli['categoria']}): ").strip().lower()
    if nueva_categoria != "":
        peli["categoria"] = nueva_categoria

    nuevo_anio = input(f"Nuevo año (actual: {peli['año']}): ").strip()
    if nuevo_anio != "":
        peli["año"] = nuevo_anio
    print("Pelicula actualizada con exito.")


def contar_peliculas_por_categoria(peliculas):
    conteo = {}
    for peli in peliculas:
        categoria = peli["categoria"]
        conteo[categoria] = conteo.get(categoria, 0) + 1
    return conteo


def pelicula_con_mas_actores(peliculas):
    if not peliculas:
        return None
    return max(peliculas, key=lambda peli: len(peli["reparto"]))


def ordenar_peliculas_alfabeticamente(peliculas):
    return sorted(peliculas, key=lambda peli: peli["nombre"])