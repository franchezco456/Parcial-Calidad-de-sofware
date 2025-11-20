from calculator.calculator import Calculator


class TestCalculator:

    def test_suma(self):
        assert Calculator().suma(2, 3) == 5

    def test_resta(self):
        assert Calculator().resta(9, 1) == 8

    def test_multiplicacion(self):
        assert Calculator().multiplicacion(4, 2) == 8

    def test_division(self):
        assert Calculator().division(10, 5) == 2
        assert Calculator().division(10, 0) == 'Error: No se puede dividir por 0'
