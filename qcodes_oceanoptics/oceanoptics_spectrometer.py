"""
QCoDeS driver for Ocean Optics spectrometers.

This module provides a QCoDeS instrument driver for Ocean Optics spectrometers,
supporting common operations like acquiring spectra, setting integration time,
and configuring measurement parameters.
"""

from typing import Optional, List
import numpy as np
from qcodes import VisaInstrument, InstrumentChannel
from qcodes.utils.validators import Numbers, Ints, Enum


class OceanOpticsSpectrometer(VisaInstrument):
    """
    QCoDeS driver for Ocean Optics spectrometers.
    
    This driver provides control over Ocean Optics spectrometers through
    the QCoDeS instrument framework. It supports common operations such as:
    - Setting integration time
    - Acquiring spectra
    - Setting number of averages
    - Controlling trigger modes
    - Reading wavelength calibration
    
    Args:
        name: Name of the instrument instance
        address: VISA resource address (e.g., 'USB0::0x2457::0x1022::SERIALNUMBER::RAW')
        **kwargs: Additional arguments passed to VisaInstrument
        
    Example:
        >>> from qcodes_oceanoptics import OceanOpticsSpectrometer
        >>> spectrometer = OceanOpticsSpectrometer('oceanoptics', 'USB0::0x2457::0x1022::SERIALNUMBER::RAW')
        >>> spectrometer.integration_time(100000)  # Set to 100ms
        >>> spectrum = spectrometer.spectrum()
        >>> wavelengths = spectrometer.wavelengths()
    """
    
    def __init__(self, name: str, address: str, **kwargs):
        """Initialize the Ocean Optics spectrometer driver."""
        super().__init__(name, address, **kwargs)
        
        # Integration time in microseconds
        self.add_parameter(
            'integration_time',
            label='Integration Time',
            unit='us',
            get_cmd='?INTTIME',
            set_cmd='!INTTIME {}',
            get_parser=int,
            vals=Numbers(min_value=10, max_value=65000000),
            docstring='Integration time in microseconds (10 us to 65 s)'
        )
        
        # Number of averages
        self.add_parameter(
            'averages',
            label='Number of Averages',
            get_cmd='?AVERAGES',
            set_cmd='!AVERAGES {}',
            get_parser=int,
            vals=Ints(min_value=1, max_value=5000),
            docstring='Number of spectra to average for each measurement'
        )
        
        # Boxcar width (smoothing)
        self.add_parameter(
            'boxcar_width',
            label='Boxcar Width',
            get_cmd='?BOXCAR',
            set_cmd='!BOXCAR {}',
            get_parser=int,
            vals=Ints(min_value=0, max_value=15),
            docstring='Boxcar smoothing width (0 = disabled, 1-15 = number of pixels)'
        )
        
        # Trigger mode
        self.add_parameter(
            'trigger_mode',
            label='Trigger Mode',
            get_cmd='?TRIG',
            set_cmd='!TRIG {}',
            val_mapping={
                'normal': 0,
                'software': 1,
                'external': 2,
                'external_sync': 3
            },
            docstring='Trigger mode: normal (free-running), software, external, or external_sync'
        )
        
        # Spectrum acquisition
        self.add_parameter(
            'spectrum',
            label='Spectrum',
            unit='counts',
            get_cmd=self._get_spectrum,
            snapshot_value=False,
            docstring='Acquire a spectrum from the spectrometer'
        )
        
        # Wavelengths
        self.add_parameter(
            'wavelengths',
            label='Wavelengths',
            unit='nm',
            get_cmd=self._get_wavelengths,
            snapshot_value=False,
            docstring='Get wavelength calibration array'
        )
        
        # Serial number
        self.add_parameter(
            'serial_number',
            label='Serial Number',
            get_cmd='?SERIAL',
            docstring='Spectrometer serial number'
        )
        
        # Model name
        self.add_parameter(
            'model',
            label='Model',
            get_cmd='?MODEL',
            docstring='Spectrometer model name'
        )
        
        # Number of pixels
        self.add_parameter(
            'num_pixels',
            label='Number of Pixels',
            get_cmd='?PIXELS',
            get_parser=int,
            docstring='Number of pixels in the detector'
        )
        
        # Dark spectrum correction enable
        self.add_parameter(
            'dark_correction',
            label='Dark Correction',
            get_cmd='?DARKCORR',
            set_cmd='!DARKCORR {}',
            val_mapping={'off': 0, 'on': 1},
            docstring='Enable/disable dark spectrum correction'
        )
        
        # Nonlinearity correction enable
        self.add_parameter(
            'nonlinearity_correction',
            label='Nonlinearity Correction',
            get_cmd='?NLCORR',
            set_cmd='!NLCORR {}',
            val_mapping={'off': 0, 'on': 1},
            docstring='Enable/disable nonlinearity correction'
        )
        
        self.connect_message()
    
    def _get_spectrum(self) -> np.ndarray:
        """
        Acquire a spectrum from the spectrometer.
        
        Returns:
            numpy array containing the spectrum data
        """
        # Send command to acquire spectrum
        self.write('!ACQUIRE')
        
        # Read the spectrum data
        # Format expected: binary data or ASCII depending on spectrometer mode
        raw_data = self.ask('?SPECTRUM')
        
        # Parse the spectrum data
        # This is a simplified implementation - actual parsing depends on the
        # Ocean Optics communication protocol being used
        spectrum = self._parse_spectrum_data(raw_data)
        
        return spectrum
    
    def _parse_spectrum_data(self, raw_data: str) -> np.ndarray:
        """
        Parse raw spectrum data into numpy array.
        
        Args:
            raw_data: Raw data string from spectrometer
            
        Returns:
            numpy array with spectrum values
        """
        # This is a simplified parser. The actual implementation would depend
        # on the specific Ocean Optics protocol (e.g., OmniDriver, SeaBreeze)
        try:
            # Try parsing as comma-separated values
            values = [float(x.strip()) for x in raw_data.split(',')]
            return np.array(values)
        except ValueError:
            # If that fails, try space-separated
            values = [float(x.strip()) for x in raw_data.split()]
            return np.array(values)
    
    def _get_wavelengths(self) -> np.ndarray:
        """
        Get the wavelength calibration array.
        
        Returns:
            numpy array containing wavelengths for each pixel
        """
        raw_data = self.ask('?WAVELENGTHS')
        wavelengths = self._parse_spectrum_data(raw_data)
        return wavelengths
    
    def acquire_dark_spectrum(self) -> None:
        """
        Acquire and store a dark spectrum for background subtraction.
        
        This should be called with the light source blocked to measure
        the dark current and electronic noise.
        """
        self.write('!ACQUIREDARK')
        self.log.info('Dark spectrum acquired')
    
    def save_dark_spectrum(self, filename: Optional[str] = None) -> None:
        """
        Save the current dark spectrum to internal memory or file.
        
        Args:
            filename: Optional filename to save dark spectrum
        """
        if filename:
            self.write(f'!SAVEDARK {filename}')
        else:
            self.write('!SAVEDARK')
        self.log.info(f'Dark spectrum saved{" to " + filename if filename else ""}')
    
    def load_dark_spectrum(self, filename: Optional[str] = None) -> None:
        """
        Load a previously saved dark spectrum.
        
        Args:
            filename: Optional filename to load dark spectrum from
        """
        if filename:
            self.write(f'!LOADDARK {filename}')
        else:
            self.write('!LOADDARK')
        self.log.info(f'Dark spectrum loaded{" from " + filename if filename else ""}')
    
    def get_idn(self) -> dict:
        """
        Get instrument identification.
        
        Returns:
            Dictionary with vendor, model, serial, and firmware information
        """
        try:
            vendor = 'Ocean Optics'
            model = self.model()
            serial = self.serial_number()
            firmware = self.ask('?FIRMWARE')
            
            return {
                'vendor': vendor,
                'model': model,
                'serial': serial,
                'firmware': firmware
            }
        except Exception as e:
            self.log.warning(f'Could not get IDN: {e}')
            return {
                'vendor': 'Ocean Optics',
                'model': 'Unknown',
                'serial': 'Unknown',
                'firmware': 'Unknown'
            }
