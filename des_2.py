
T = int(input())


for _ in range(T):

    n = int(input())
    
   
    vermelhos = input()
    azuis = input()
    
    contadorVermelho = 0
    contadorAzul = 0
    
   
    for i in range(n):
        
        v = int(vermelhos[i])
        b = int(azuis[i])
        
        if v > b:
            contadorVermelho += 1
        elif b > v:
            contadorAzul += 1
            
   
    if contadorVermelho > contadorAzul:
        print("RED")
    elif contadorAzul > contadorVermelho:
        print("BLUE")
    else:
        print("EQUAL")