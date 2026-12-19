lista_notas = [7.5, 4.2, 9.0, 5.5, 8.3, 3.8, 6.7, 9.5, 7.0, 5.0]
lista_aprobados = []
lista_suspensos = []

nota_maxima = max(lista_notas)
nota_minima = min(lista_notas)
nota_media = sum(lista_notas)/len(lista_notas)
cant_aprobados = 0
cant_suspensos = 0
porc_aprobados = (cant_aprobados/len(lista_notas)) * 100  # Esta mal

for nota in lista_notas:
    if nota >= 5:
        cant_aprobados += 1
        lista_aprobados.append(nota)
    else:
        cant_suspensos += 1
        lista_suspensos.append(nota)


print("=== ESTADISTICAS DE EXAMENES ====")
print(f"Nota mas alta: {nota_maxima}")
print(f"Nota mas baja: {nota_minima}")
print(f"Nota media: {nota_media}")
print(f"Aprobados: {cant_aprobados}")
print(f"Suspensos: {cant_suspensos}")
print(f"Porcentaje de aprobados: {porc_aprobados}")
print(f"Notas aprobadas: {lista_aprobados}")
print(f"Notas suspensas: {lista_suspensos}")
