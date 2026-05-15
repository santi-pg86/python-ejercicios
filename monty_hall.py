# AUTOR: Santiago Pérez García
# Fecha: 10/05/2026

import random

intentos = int(input('Indica el número de juegos: '))
gana_primera_eleccion = 0 # Juegos ganados manteniendo la primera puerta abierta como opción final.
gana_cambiando_eleccion = 0 # Juegos ganados cambiando a una puerta diferente de la primera opción

for i in range(intentos):
    coche = random.randint(0, 2) # Asignamos el coche aleatoriamente a una de las puertas
    eleccion = random.randint(0, 2) # El concursante elige una puerta aleatoria

    puerta_abierta = random.randint(0, 2) # presentador abre una puerta

    while puerta_abierta == coche or puerta_abierta == eleccion: # Si la puerta abierta es la del coche o la elegida por el 
                                                                 # jugador seguimos buscando puerta para abrir
        puerta_abierta = random.randint(0, 2)       
            
# Ahora quedan dos puertas cerradas.

    if i < (intentos / 2): #En la primera mitad de intentos, el jugador no cambiará su opción inicial.
        if eleccion == coche:
                gana_primera_eleccion = gana_primera_eleccion + 1

    else: #En la segunda mitad de intentos, el jugador cambiará su opción inicial

        eleccion_cambio = random.randint(0, 2)

        while eleccion_cambio == eleccion or eleccion_cambio == puerta_abierta: # Hasta que elija una puerta que no sea la inicial ni la abierta

            eleccion_cambio = random.randint(0, 2)
        
        # El jugador ha realizado su cambio de puerta, comprobamos si ha acertado o no.

        if coche == eleccion_cambio:
                
                gana_cambiando_eleccion = gana_cambiando_eleccion + 1

print(f'\nSe han jugado {i + 1} partidas')
print('------------------------------------------')
print(f'Cuando el jugador ha mantenido su opción, ha acertado {gana_primera_eleccion} veces de {int((i + 1) / 2)} juegos')
print(f'Cuando el jugador ha cambiado su opción, ha acertado {gana_cambiando_eleccion} veces de {int((i + 1) / 2)} juegos\n')
print('Porcentajes')
print('---------------')
print(f'Porcentaje de aciertos manteniendo la primera opción: {(gana_primera_eleccion / ((i + 1) / 2)) * 100:.2f}%')
print(f'Porcentaje de aciertos cambiando la primera opción: {(gana_cambiando_eleccion / ((i + 1) / 2)) * 100:.2f}%')



