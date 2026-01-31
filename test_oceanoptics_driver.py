"""
Basic tests for the QCoDeS Ocean Optics driver package.

These tests verify the package structure and basic functionality
without requiring an actual spectrometer to be connected.
"""

import unittest
from unittest.mock import Mock, MagicMock, patch
import numpy as np


class TestOceanOpticsDriverImport(unittest.TestCase):
    """Test that the driver can be imported correctly."""
    
    def test_import_package(self):
        """Test that the package can be imported."""
        try:
            import qcodes_oceanoptics
            self.assertTrue(hasattr(qcodes_oceanoptics, '__version__'))
        except ImportError as e:
            self.fail(f"Failed to import qcodes_oceanoptics: {e}")
    
    def test_import_driver_class(self):
        """Test that the driver class can be imported."""
        try:
            from qcodes_oceanoptics import OceanOpticsSpectrometer
            self.assertIsNotNone(OceanOpticsSpectrometer)
        except ImportError as e:
            self.fail(f"Failed to import OceanOpticsSpectrometer: {e}")


class TestOceanOpticsDriverStructure(unittest.TestCase):
    """Test the driver structure and parameters."""
    
    @patch('qcodes_oceanoptics.oceanoptics_spectrometer.VisaInstrument.__init__')
    def test_driver_initialization(self, mock_visa_init):
        """Test that the driver initializes with correct parameters."""
        mock_visa_init.return_value = None
        
        from qcodes_oceanoptics import OceanOpticsSpectrometer
        
        # Mock the necessary methods
        with patch.object(OceanOpticsSpectrometer, 'add_parameter'):
            with patch.object(OceanOpticsSpectrometer, 'connect_message'):
                driver = OceanOpticsSpectrometer('test', 'MOCK::ADDRESS')
                self.assertEqual(driver.name, 'test')
    
    def test_parse_spectrum_data_comma_separated(self):
        """Test parsing comma-separated spectrum data."""
        from qcodes_oceanoptics import OceanOpticsSpectrometer
        
        # Create a mock instance
        with patch('qcodes_oceanoptics.oceanoptics_spectrometer.VisaInstrument.__init__'):
            with patch.object(OceanOpticsSpectrometer, 'add_parameter'):
                with patch.object(OceanOpticsSpectrometer, 'connect_message'):
                    driver = OceanOpticsSpectrometer('test', 'MOCK::ADDRESS')
                    
                    # Test comma-separated data
                    test_data = "100.5, 200.3, 300.7, 400.2"
                    result = driver._parse_spectrum_data(test_data)
                    
                    expected = np.array([100.5, 200.3, 300.7, 400.2])
                    np.testing.assert_array_almost_equal(result, expected)
    
    def test_parse_spectrum_data_space_separated(self):
        """Test parsing space-separated spectrum data."""
        from qcodes_oceanoptics import OceanOpticsSpectrometer
        
        # Create a mock instance
        with patch('qcodes_oceanoptics.oceanoptics_spectrometer.VisaInstrument.__init__'):
            with patch.object(OceanOpticsSpectrometer, 'add_parameter'):
                with patch.object(OceanOpticsSpectrometer, 'connect_message'):
                    driver = OceanOpticsSpectrometer('test', 'MOCK::ADDRESS')
                    
                    # Test space-separated data
                    test_data = "100.5 200.3 300.7 400.2"
                    result = driver._parse_spectrum_data(test_data)
                    
                    expected = np.array([100.5, 200.3, 300.7, 400.2])
                    np.testing.assert_array_almost_equal(result, expected)


class TestPackageMetadata(unittest.TestCase):
    """Test package metadata and structure."""
    
    def test_package_version(self):
        """Test that package has version information."""
        import qcodes_oceanoptics
        self.assertTrue(hasattr(qcodes_oceanoptics, '__version__'))
        self.assertIsInstance(qcodes_oceanoptics.__version__, str)
    
    def test_package_exports(self):
        """Test that package exports expected classes."""
        import qcodes_oceanoptics
        self.assertTrue(hasattr(qcodes_oceanoptics, 'OceanOpticsSpectrometer'))
        self.assertTrue(hasattr(qcodes_oceanoptics, '__all__'))
        self.assertIn('OceanOpticsSpectrometer', qcodes_oceanoptics.__all__)


class TestDriverDocumentation(unittest.TestCase):
    """Test that driver has proper documentation."""
    
    def test_driver_has_docstring(self):
        """Test that the driver class has a docstring."""
        from qcodes_oceanoptics import OceanOpticsSpectrometer
        self.assertIsNotNone(OceanOpticsSpectrometer.__doc__)
        self.assertTrue(len(OceanOpticsSpectrometer.__doc__) > 50)
    
    def test_module_has_docstring(self):
        """Test that modules have docstrings."""
        import qcodes_oceanoptics
        from qcodes_oceanoptics import oceanoptics_spectrometer
        
        self.assertIsNotNone(qcodes_oceanoptics.__doc__)
        self.assertIsNotNone(oceanoptics_spectrometer.__doc__)


if __name__ == '__main__':
    unittest.main()
