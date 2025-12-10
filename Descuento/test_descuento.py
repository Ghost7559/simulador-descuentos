import unittest
# Importar la función a probar
from descuentos.descuento import calcular_descuento_porcentaje 

class TestCalculoDescuento(unittest.TestCase):
    
    def test_descuento_valido_positivo(self):
        """Prueba con un descuento estándar (10%)"""
        precio_inicial = 100.0
        descuento = 10
        esperado = 90.0
        resultado = calcular_descuento_porcentaje(precio_inicial, descuento)
        self.assertEqual(resultado, esperado)
        
    def test_descuento_cero(self):
        """Prueba con 0% de descuento"""
        precio_inicial = 50.0
        descuento = 0
        esperado = 50.0
        resultado = calcular_descuento_porcentaje(precio_inicial, descuento)
        self.assertEqual(resultado, esperado)

    def test_descuento_total(self):
        """Prueba con 100% de descuento"""
        precio_inicial = 200.0
        descuento = 100
        esperado = 0.0
        resultado = calcular_descuento_porcentaje(precio_inicial, descuento)
        self.assertEqual(resultado, esperado)

    def test_porcentaje_negativo_error(self):
        """Prueba que lanza error con porcentaje negativo"""
        with self.assertRaises(ValueError):
            calcular_descuento_porcentaje(100.0, -10)

    def test_porcentaje_mayor_a_cien_error(self):
        """Prueba que lanza error con porcentaje mayor a 100"""
        with self.assertRaises(ValueError):
            calcular_descuento_porcentaje(100.0, 110)

    def test_con_decimales(self):
        """Prueba con precios y descuentos con decimales"""
        precio_inicial = 19.99
        descuento = 5.5
        # 19.99 * (1 - 0.055) = 18.88005 -> 18.88
        esperado = 18.88
        resultado = calcular_descuento_porcentaje(precio_inicial, descuento)
        self.assertEqual(resultado, esperado)

if __name__ == '__main__':
    # Para ejecutar: python3 -m unittest descuentos.test_descuento
    unittest.main()