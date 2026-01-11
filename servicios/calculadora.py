from modelos.unidad import Medida

class ServicioConversor:
    # Conversiones de longitud
    def convertir_longitud(self, m: Medida):
        v = m.valor_inicial
        return {
            "Kilómetros": v / 1000,
            "Centímetros": v * 100,
            "Milímetros": v * 1000,
            "Pulgadas": v * 39.37,
            "Pies": v * 3.28
        }
    # Conversiones de masa 
    def convertir_masa(self, m: Medida):
        v = m.valor_inicial
        return {
            "Gramos": v * 1000,
            "Libras": v * 2.204,
            "Onzas": v * 35.27,
            "Toneladas": v / 1000,
            "Miligramos": v * 1000000
        }
    #  Conversiones de Volumen (Metros Cúbicos)
    def convertir_volumen(self, m: Medida):
        v = m.valor_inicial
        return {
            "Litros": v * 1000,
            "Mililitros": v * 1000000,
            "Galones": v * 264.172,
            "Pintas": v * 2113.38,
            "Centímetros Cúbicos": v * 1000000
        }
    