import unittest

class TestSum(unittest.TestCase):

    def test_sum(self):
        self.assertEqual(sum([1, 2, 3]), 6, "Should be 6")

    def test_sum_tuple(self):      #Error
        self.assertEqual(sum((1, 2, 2)), 6, "Should be 6")   

if __name__ == "__main_":
    unittest.main()

    #Test results in AssertionError: 5 != 6
    #because sum((1, 2, 2)) returns 5, not 6