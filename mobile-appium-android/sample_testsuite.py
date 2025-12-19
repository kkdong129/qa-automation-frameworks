import unittest

def suite():
    suite = unittest.TestSuite()
    suite.addTest(A('test_aa'))
    suite.addTest(B('test_bb'))
    suite.addTest(D('test_d'))
    return suite

class A(unittest.TestCase):
    def setUp(self):
        print('setUp')

    def tearDown(self):
        print('tearDown')

    def test_a(self):
        print('test1')

    def test_aa(self):
        print('test2')

class B(unittest.TestCase):
    def setUp(self):
        print('setUp')

    def tearDown(self):
        print('tearDown')

    def test_b(self):
        print('test3')

    def test_bb(self):
        print('test4')

class C(unittest.TestCase):
    def setUp(self):
        print('setUp')

    def tearDown(self):
        print('tearDown')

    def test_c(self):
        print('test5')

class D(unittest.TestCase):
    def setUp(self):
        print('setUp')

    def tearDown(self):
        print('tearDown')

    def test_d(self):
        print('test6')

if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(suite())
