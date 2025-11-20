    #Calcula el número de formas distintas de subir una escalera de N escalones
def contar_formas_escalera(N):
    if N < 0:
        return 0
    
    # Casos base
    if N == 0:
        return 1
    if N == 1:
        return 1
    if N == 2:
        return 2
    
    # Inicialización del array de PD
    dp = [0] * (N + 1)
    
    # Establecemos los casos base
    dp[0] = 1
    dp[1] = 1
    dp[2] = 2
    
    # Lógica de Recorrido (bottom-up)
    for i in range(3, N + 1):
        dp[i] = dp[i-1] + dp[i-2] + dp[i-3]
    return dp[N]

    #Función auxiliar que muestra la tabla de PD paso a paso
def mostrar_tabla_dp(N):
    if N < 0:
        print("El número de escalones debe ser >= 0")
        return
    
    dp = [0] * (N + 1)
    dp[0] = 1
    if N >= 1:
        dp[1] = 1
    if N >= 2:
        dp[2] = 2
    
    print("\n--- Tabla de Programación Dinámica ---")
    print(f"Escalón | Formas")
    print("-" * 20)
    print(f"   0    |   {dp[0]}")
    if N >= 1:
        print(f"   1    |   {dp[1]}")
    if N >= 2:
        print(f"   2    |   {dp[2]}")
    
    for i in range(3, N + 1):
        dp[i] = dp[i-1] + dp[i-2] + dp[i-3]
        print(f"   {i}    |   {dp[i]}   (= {dp[i-1]} + {dp[i-2]} + {dp[i-3]})")
    print("-" * 20)

# Programa principal
if __name__ == "__main__":
    print("=" * 50)
    print("PROBLEMA DE LA ESCALERA - PROGRAMACIÓN DINÁMICA")
    print("=" * 50)
    print("\nPasos permitidos: 1, 2 o 3 escalones a la vez.")
    try:
        # Solicitar entrada al usuario
        N = int(input("\nIngresa el número de escalones (N): "))
        
        if N < 0:
            print("\nError: El número de escalones debe ser >= 0")
        else:
            # Calcular el resultado
            resultado = contar_formas_escalera(N)
            
            # Mostrar resultado
            print(f"\nPara una escalera de {N} escalones:")
            print(f"Número de formas distintas: {resultado}")
            
            # Mostrar tabla de PD si N no es muy grande
            if N <= 15:
                mostrar_tabla_dp(N)
            
            # Verificar con datos de ejemplo
            print("\n--- Verificación con datos de ejemplo ---")
            ejemplos = {
                1: 1,
                3: 4,
                4: 7
            }
            for escalones, esperado in ejemplos.items():
                calculado = contar_formas_escalera(escalones)
                estado = "CORRECTO" if calculado == esperado else "INCORRECTO"
                print(f"N={escalones}: Esperado={esperado}, Calculado={calculado} ({estado})")
    except ValueError:
        print("\nError: Por favor ingresa un número entero válido")
    print("\n" + "=" * 50)