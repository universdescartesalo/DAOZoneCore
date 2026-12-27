# test_daozonecore.py
"""
Tests for DAOZoneCore module.
"""

import unittest
from daozonecore import DAOZoneCore

class TestDAOZoneCore(unittest.TestCase):
    """Test cases for DAOZoneCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DAOZoneCore()
        self.assertIsInstance(instance, DAOZoneCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DAOZoneCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
