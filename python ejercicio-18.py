
def capturar_datos():
    lado=float(input("digite el lado"))
    return lado

def analizar_datos(lado):
    raiz3=1.732 
    area=(3*raiz3/2)*(lado**2)
    return area

def mostrar_resultados(area):
    print("resultados:")
    print("el area del hexagono es:",area)
    
lado=capturar_datos()
area=analizar_datos(lado)
mostrar_resultados(area)