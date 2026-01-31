"""
QCoDeS drivers for Ocean Optics spectrometers.

This package provides QCoDeS instrument drivers for Ocean Optics spectrometers,
allowing integration with the QCoDeS measurement framework.
"""

from .oceanoptics_spectrometer import OceanOpticsSpectrometer

__version__ = "0.1.0"
__all__ = ["OceanOpticsSpectrometer"]
