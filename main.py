from modelos.unidad import Medida
from servicios.calculadora import ServicioConversor

def main():
    servicio = ServicioConversor()
    print("=== SISTEMA DE CONVERSIÓN MULTIFUNCIONAL ===")
    
    print("\n¿Qué desea convertir?")
    print("1. Longitud (Metros)")
    print("2. Masa (Kilogramos)")
    print("3. Volumen (Metros Cúbicos)")
    
    opcion = input("\nSeleccione una opción (1-3): ")
    valor = float(input("Ingrese la cantidad a convertir: "))
    
    # Creamos el objeto del modelo
    mi_medida = Medida(valor)
    
    if opcion == "1":
        resultados = servicio.convertir_longitud(mi_medida)
        print(f"\nConversiones de Longitud para {valor}m:")
    elif opcion == "2":
        resultados = servicio.convertir_masa(mi_medida)
        print(f"\nConversiones de Masa para {valor}kg:")
    elif opcion == "3":
        resultados = servicio.convertir_volumen(mi_medida)
        print(f"\nConversiones de Volumen para {valor}m³:")
    else:
        print("Opción no válida.")
        return

    # Mostramos los 5 resultados usando un bucle
    for nombre, resultado in resultados.items():
        print(f"-> {nombre}: {resultado}")

if __name__ == "__main__":
    main()