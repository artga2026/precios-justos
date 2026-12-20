import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from preciosjustos.core import compare, render_markdown

ANTES = "sku,nombre,precio,stock\nA1,Pan,1.00,10\nA2,Leche,2.00,5\nA3,Queso,9.99,3\n"
DESPUES = 'sku,nombre,precio,stock\nA1,Pan,1.00,10\nA2,Leche,"2,50",0\nA4,Yogur,0.80,20\n'

class TestPreciosJustos(unittest.TestCase):
    def setUp(self): self.r = compare(ANTES, DESPUES)
    def test_cambio_precio(self):
        c = self.r["cambios"][0]
        self.assertEqual(c["sku"], "A2"); self.assertEqual(c["variacion_pct"], 25.0)
    def test_stock(self): self.assertEqual(self.r["cambios"][0]["stock_despues"], 0.0)
    def test_nuevos(self): self.assertEqual(self.r["nuevos"], ["A4"])
    def test_faltantes(self): self.assertEqual(self.r["faltantes"], ["A3"])
    def test_sin_cambio(self): self.assertEqual(self.r["sin_cambio"], 1)
    def test_iguales(self):
        r = compare(ANTES, ANTES)
        self.assertEqual(r["cambios"], []); self.assertEqual(r["sin_cambio"], 3)
    def test_render(self): self.assertIn("A2", render_markdown(self.r))
    def test_precio_europeo(self):
        r = compare("sku,precio,stock\nX,\"1.234,56\",1\n", "sku,precio,stock\nX,\"1.234,56\",1\n")
        self.assertEqual(r["cambios"], [])

if __name__ == "__main__": unittest.main()
