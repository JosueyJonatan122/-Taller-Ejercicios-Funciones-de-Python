
def capturar_datos():
    n1=float(input("digite el primer numero:"))
    n2=float(input("digite el segundo numero:"))
    return n1,n2

def analizar_datos(n1,n2):
    suma=n1+n2
    return suma

def mostrar_resultados(suma):
    print("resultados:")
    print("la suma es:",suma)
    
n1,n2=capturar_datos()
suma=analizar_datos(n1,n2)
mostrar_resultados(suma)