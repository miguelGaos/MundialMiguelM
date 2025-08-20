import pandas as pd

def menu():
    print("1.Introduce el resultado de un partido")
    print("2.Muestra la tabla del Grupo")
    print("3.Primero del grupo")
    print("4.Estadisticas")
    print("5.Salir")
    entrada=input("Introduce la opcion a escoger:") 
    return entrada


print("==========================================================")
datos = pd.DataFrame({
    'Pais': ['España', 'Japon', 'Alemania', 'CostaRica'],
    'P': [0, 0, 0, 0],
    'PJ': [0, 0, 0, 0],
    'PG': [0, 0, 0, 0],
    'PP': [0, 0, 0, 0],
    'PE': [0, 0, 0, 0],
    'GF': [0, 0, 0, 0],
    'GC': [0, 0, 0, 0],
    'GD': [0, 0, 0, 0]
})
print("\n", datos)
entrada=0
total_partidos = 0
total_goles = 0

print("=========================================================")
while(entrada!=5):
    entrada=menu()
    if(entrada=="5"):
        print("Saliendo Del Programa...")
        break
    
    if(entrada=="1"):
        equipo1=input("Ingresa el equipo 1 del partido: ")  
        equipo2=input("Ingresa el equipo 2 del partido: ")
        resultado1=int(input("Ingresa el marcador de goles del equipo 1: "))
        resultado2=int(input("Ingresa el marcador de goles del equipo 2: "))

        total_partidos += 1
        total_goles += (resultado1 + resultado2)

        #========== EQUIPO 1 ==========
        if(equipo1=="España"):
            datos.loc[0, "PJ"]+=1  
            datos.loc[0,"GF"]+=resultado1
            datos.loc[0,"GC"]+=resultado2
            datos.loc[0,"GD"]=datos.loc[0,"GF"]-datos.loc[0,"GC"]
            if(resultado1>resultado2):
                print("========================================================")
                print("GANADOR ESPAÑA")
                print("========================================================")
                datos.loc[0,"P"]+=3
                datos.loc[0,"PG"]+=1
            if(resultado1<resultado2):
                print("========================================================")
                print("PERDEDOR ESPAÑA")
                print("========================================================")
                datos.loc[0,"PP"]+=1
            if(resultado1==resultado2):
                print("========================================================")
                print("ESPAÑA EMPATO")
                print("========================================================")
                datos.loc[0,"P"]+=1
                datos.loc[0,"PE"]+=1    

        if(equipo1=="Japon"):
            datos.loc[1, "PJ"]+=1  
            datos.loc[1,"GF"]+=resultado1
            datos.loc[1,"GC"]+=resultado2
            datos.loc[1,"GD"]=datos.loc[1,"GF"]-datos.loc[1,"GC"]
            if(resultado1>resultado2):
                print("========================================================")
                print("GANADOR JAPON")
                print("========================================================")
                datos.loc[1,"P"]+=3
                datos.loc[1,"PG"]+=1
            if(resultado1<resultado2):
                print("========================================================")
                print("PERDEDOR JAPON")
                print("========================================================")
                datos.loc[1,"PP"]+=1
            if(resultado1==resultado2):
                print("========================================================")
                print("JAPON EMPATO")
                print("========================================================")
                datos.loc[1,"P"]+=1
                datos.loc[1,"PE"]+=1

        if(equipo1=="Alemania"):
            datos.loc[2, "PJ"]+=1  
            datos.loc[2,"GF"]+=resultado1
            datos.loc[2,"GC"]+=resultado2
            datos.loc[2,"GD"]=datos.loc[2,"GF"]-datos.loc[2,"GC"]
            if(resultado1>resultado2):
                print("========================================================")
                print("GANADOR ALEMANIA")
                print("========================================================")
                datos.loc[2,"P"]+=3
                datos.loc[2,"PG"]+=1
            if(resultado1<resultado2):
                print("========================================================")
                print("PERDEDOR ALEMANIA")
                print("========================================================")
                datos.loc[2,"PP"]+=1
            if(resultado1==resultado2):
                print("========================================================")
                print("ALEMANIA EMPATO")
                print("========================================================")
                datos.loc[2,"P"]+=1
                datos.loc[2,"PE"]+=1

        if(equipo1=="CostaRica"):
            datos.loc[3, "PJ"]+=1  
            datos.loc[3,"GF"]+=resultado1
            datos.loc[3,"GC"]+=resultado2
            datos.loc[3,"GD"]=datos.loc[3,"GF"]-datos.loc[3,"GC"]
            if(resultado1>resultado2):
                print("========================================================")
                print("GANADOR COSTARICA")
                print("========================================================")
                datos.loc[3,"P"]+=3
                datos.loc[3,"PG"]+=1
            if(resultado1<resultado2):
                print("========================================================")
                print("PERDEDOR COSTARICA")
                print("========================================================")
                datos.loc[3,"PP"]+=1
            if(resultado1==resultado2):
                print("========================================================")
                print("COSTARICA EMPATO")
                print("========================================================")
                datos.loc[3,"P"]+=1
                datos.loc[3,"PE"]+=1

        # =========== EQUIPO 2 ============
        if(equipo2=="España"):
            datos.loc[0, "PJ"]+=1  
            datos.loc[0,"GF"]+=resultado2
            datos.loc[0,"GC"]+=resultado1
            datos.loc[0,"GD"]=datos.loc[0,"GF"]-datos.loc[0,"GC"]
            if(resultado2>resultado1):
                print("========================================================")
                print("GANADOR ESPAÑA")
                print("========================================================")
                datos.loc[0,"P"]+=3
                datos.loc[0,"PG"]+=1
            if(resultado2<resultado1):
                print("========================================================")
                print("PERDEDOR ESPAÑA")
                print("========================================================")
                datos.loc[0,"PP"]+=1
            if(resultado2==resultado1):
                print("========================================================")
                print("ESPAÑA EMPATO")
                print("========================================================")
                datos.loc[0,"P"]+=1
                datos.loc[0,"PE"]+=1    

        if(equipo2=="Japon"):
            datos.loc[1, "PJ"]+=1  
            datos.loc[1,"GF"]+=resultado2
            datos.loc[1,"GC"]+=resultado1
            datos.loc[1,"GD"]=datos.loc[1,"GF"]-datos.loc[1,"GC"]
            if(resultado2>resultado1):
                print("========================================================")
                print("GANADOR JAPON")
                print("========================================================")
                datos.loc[1,"P"]+=3
                datos.loc[1,"PG"]+=1
            if(resultado2<resultado1):
                print("========================================================")
                print("PERDEDOR JAPON")
                print("========================================================")
                datos.loc[1,"PP"]+=1
            if(resultado2==resultado1):
                print("========================================================")
                print("JAPON EMPATO")
                print("========================================================")
                datos.loc[1,"P"]+=1
                datos.loc[1,"PE"]+=1

        if(equipo2=="Alemania"):
            datos.loc[2, "PJ"]+=1  
            datos.loc[2,"GF"]+=resultado2
            datos.loc[2,"GC"]+=resultado1
            datos.loc[2,"GD"]=datos.loc[2,"GF"]-datos.loc[2,"GC"]
            if(resultado2>resultado1):
                print("========================================================")
                print("GANADOR ALEMANIA")
                print("========================================================")
                datos.loc[2,"P"]+=3
                datos.loc[2,"PG"]+=1
            if(resultado2<resultado1):
                print("========================================================")
                print("PERDEDOR ALEMANIA")
                print("========================================================")
                datos.loc[2,"PP"]+=1
            if(resultado2==resultado1):
                print("========================================================")
                print("ALEMANIA EMPATO")
                print("========================================================")
                datos.loc[2,"P"]+=1
                datos.loc[2,"PE"]+=1

        if(equipo2=="CostaRica"):
            datos.loc[3, "PJ"]+=1  
            datos.loc[3,"GF"]+=resultado2
            datos.loc[3,"GC"]+=resultado1
            datos.loc[3,"GD"]=datos.loc[3,"GF"]-datos.loc[3,"GC"]
            if(resultado2>resultado1):
                print("========================================================")
                print("GANADOR COSTARICA")
                print("========================================================")
                datos.loc[3,"P"]+=3
                datos.loc[3,"PG"]+=1
            if(resultado2<resultado1):
                print("========================================================")
                print("PERDEDOR COSTARICA")
                print("========================================================")
                datos.loc[3,"PP"]+=1
            if(resultado2==resultado1):
                print("========================================================")
                print("COSTARICA EMPATO")
                print("========================================================")
                datos.loc[3,"P"]+=1
                datos.loc[3,"PE"]+=1

        print("\nTabla Actualizada:\n", datos)

    if(entrada=="2"):
        print("========================================================")
        print("\n=== TABLA DEL GRUPO ===\n", datos)
        print("========================================================")

    if(entrada=="3"):
        primero = datos.sort_values(by=["P","GD","GF"], ascending=False).iloc[0]
        print("========================================================")
        print("\nEl Primero Del Grupo Es:", primero["Pais"])
        print("========================================================")

    if(entrada=="4"):
        if total_partidos > 0:
            media = total_goles / total_partidos
            print("========================================================")
            print(f"\nLa Media De Goles Por Partido Es: {media:.2f}")
            print("========================================================")
        else:
            print("========================================================")
            print("\nNo Hay Partidos Registrados Todavia.")
            print("========================================================")