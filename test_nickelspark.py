# test_nickelspark.py
"""
Tests for NickelSpark module.
"""

import unittest
from nickelspark import NickelSpark

class TestNickelSpark(unittest.TestCase):
    """Test cases for NickelSpark class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NickelSpark()
        self.assertIsInstance(instance, NickelSpark)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NickelSpark()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
