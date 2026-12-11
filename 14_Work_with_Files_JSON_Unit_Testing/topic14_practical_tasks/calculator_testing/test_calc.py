import unittest

if __package__:
    from . import calc
else:
    import calc

 
class CalcTest(unittest.TestCase):
    
    def test_add(self):
        self.assertEqual(calc.add(1, 2), 3, "Test add(a, b) is Failed")
        
    def test_sub(self):
        self.assertEqual(calc.sub(4, 2), 2, "Test sub(a, b) is Failed")
        
    def test_mul(self):
        self.assertEqual(calc.mul(2, 5), 10, "Test mul(a, b) is Failed")
        
    def test_div(self):
        self.assertEqual(calc.div(8, 4), 2)
        
if __name__ == '__main__':
    unittest.main()

    
