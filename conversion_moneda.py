# Programa de conversión de moneda
# Super Tech - Conversión EUR y USD a MXN

# 1. Definir el valor actual del Dolar y Euro con respecto a Peso Mexicano
tipo_cambio_eur_a_mxn = 23.70
tipo_cambio_usd_a_mxn = 20.10

# 2. Solicitar tipo de conversión
tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR o USD): ").upper()

# 3. Solicitar al usuario monto a convertir
try:
    monto_a_convertir = float(input("Ingrese el monto a convertir: "))
    
    # 4. Realizar conversión según tipo seleccionado
    if tipo_conversion == "EUR":
        resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
        print("El monto convertido de EUR a MXN es:",resultado)
    
    elif tipo_conversion == "USD":
        resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
        print("El monto convertido de USD a MXN es:",resultado)
    
    else:
        print("Error: No está disponible este tipo de conversión actualmente.")

except ValueError:
    print("Error: Debe ingresar un número válido para el monto.")