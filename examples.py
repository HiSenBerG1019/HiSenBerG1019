"""
Example usage of the QCoDeS Ocean Optics spectrometer driver.

This script demonstrates how to use the OceanOpticsSpectrometer driver
to control an Ocean Optics spectrometer and acquire spectral data.
"""

import numpy as np
import matplotlib.pyplot as plt
from qcodes_oceanoptics import OceanOpticsSpectrometer


def example_basic_acquisition():
    """Basic example of acquiring a spectrum."""
    print("=" * 60)
    print("Basic Spectrum Acquisition Example")
    print("=" * 60)
    
    # Connect to the spectrometer
    # Replace 'USB0::0x2457::0x1022::SERIALNUMBER::RAW' with your actual VISA address
    spectrometer = OceanOpticsSpectrometer(
        'oceanoptics',
        'USB0::0x2457::0x1022::SERIALNUMBER::RAW'
    )
    
    # Print instrument information
    idn = spectrometer.get_idn()
    print(f"\nInstrument Information:")
    print(f"  Vendor: {idn['vendor']}")
    print(f"  Model: {idn['model']}")
    print(f"  Serial: {idn['serial']}")
    print(f"  Firmware: {idn['firmware']}")
    
    # Set integration time to 100ms
    spectrometer.integration_time(100000)  # microseconds
    print(f"\nIntegration time set to: {spectrometer.integration_time()} µs")
    
    # Set number of averages
    spectrometer.averages(10)
    print(f"Number of averages: {spectrometer.averages()}")
    
    # Acquire spectrum
    print("\nAcquiring spectrum...")
    wavelengths = spectrometer.wavelengths()
    spectrum = spectrometer.spectrum()
    
    print(f"Spectrum acquired: {len(spectrum)} data points")
    print(f"Wavelength range: {wavelengths[0]:.2f} - {wavelengths[-1]:.2f} nm")
    print(f"Intensity range: {spectrum.min():.0f} - {spectrum.max():.0f} counts")
    
    # Plot the spectrum
    plt.figure(figsize=(10, 6))
    plt.plot(wavelengths, spectrum, linewidth=1)
    plt.xlabel('Wavelength (nm)')
    plt.ylabel('Intensity (counts)')
    plt.title('Ocean Optics Spectrum')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('spectrum.png', dpi=150)
    print("\nSpectrum saved to 'spectrum.png'")
    
    # Close the instrument connection
    spectrometer.close()
    print("\nInstrument connection closed.")


def example_dark_spectrum_correction():
    """Example of using dark spectrum correction."""
    print("\n" + "=" * 60)
    print("Dark Spectrum Correction Example")
    print("=" * 60)
    
    # Connect to the spectrometer
    spectrometer = OceanOpticsSpectrometer(
        'oceanoptics',
        'USB0::0x2457::0x1022::SERIALNUMBER::RAW'
    )
    
    # Set parameters
    spectrometer.integration_time(100000)
    spectrometer.averages(10)
    
    # Enable dark correction
    spectrometer.dark_correction('on')
    print("\nDark correction enabled")
    
    # Acquire dark spectrum (with light source blocked)
    print("\nPlease block the light source and press Enter...")
    input()
    
    print("Acquiring dark spectrum...")
    spectrometer.acquire_dark_spectrum()
    spectrometer.save_dark_spectrum()
    print("Dark spectrum acquired and saved")
    
    # Unblock light source and acquire spectrum
    print("\nPlease unblock the light source and press Enter...")
    input()
    
    print("Acquiring corrected spectrum...")
    wavelengths = spectrometer.wavelengths()
    spectrum = spectrometer.spectrum()
    
    # Plot
    plt.figure(figsize=(10, 6))
    plt.plot(wavelengths, spectrum, linewidth=1)
    plt.xlabel('Wavelength (nm)')
    plt.ylabel('Intensity (counts)')
    plt.title('Ocean Optics Spectrum (Dark Corrected)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('spectrum_dark_corrected.png', dpi=150)
    print("\nCorrected spectrum saved to 'spectrum_dark_corrected.png'")
    
    spectrometer.close()


def example_advanced_settings():
    """Example of advanced spectrometer settings."""
    print("\n" + "=" * 60)
    print("Advanced Settings Example")
    print("=" * 60)
    
    # Connect to the spectrometer
    spectrometer = OceanOpticsSpectrometer(
        'oceanoptics',
        'USB0::0x2457::0x1022::SERIALNUMBER::RAW'
    )
    
    # Configure advanced settings
    print("\nConfiguring advanced settings...")
    
    # Set trigger mode to external
    spectrometer.trigger_mode('external')
    print(f"Trigger mode: {spectrometer.trigger_mode()}")
    
    # Enable boxcar smoothing
    spectrometer.boxcar_width(5)
    print(f"Boxcar width: {spectrometer.boxcar_width()}")
    
    # Enable nonlinearity correction
    spectrometer.nonlinearity_correction('on')
    print(f"Nonlinearity correction: {spectrometer.nonlinearity_correction()}")
    
    # Set integration time
    spectrometer.integration_time(50000)  # 50ms
    print(f"Integration time: {spectrometer.integration_time()} µs")
    
    print("\nSpectrometer configured for triggered acquisition with corrections.")
    
    spectrometer.close()


def example_time_series():
    """Example of acquiring a time series of spectra."""
    print("\n" + "=" * 60)
    print("Time Series Acquisition Example")
    print("=" * 60)
    
    # Connect to the spectrometer
    spectrometer = OceanOpticsSpectrometer(
        'oceanoptics',
        'USB0::0x2457::0x1022::SERIALNUMBER::RAW'
    )
    
    # Set parameters
    spectrometer.integration_time(50000)  # 50ms
    spectrometer.averages(1)  # Single acquisition for time series
    
    # Acquire time series
    n_spectra = 20
    print(f"\nAcquiring {n_spectra} spectra...")
    
    wavelengths = spectrometer.wavelengths()
    spectra = []
    
    for i in range(n_spectra):
        spectrum = spectrometer.spectrum()
        spectra.append(spectrum)
        print(f"  Spectrum {i+1}/{n_spectra} acquired")
    
    spectra = np.array(spectra)
    
    # Plot 2D spectrogram
    plt.figure(figsize=(12, 8))
    
    # Subplot 1: 2D spectrogram
    plt.subplot(2, 1, 1)
    plt.imshow(spectra.T, aspect='auto', origin='lower',
               extent=[0, n_spectra, wavelengths[0], wavelengths[-1]],
               cmap='viridis')
    plt.colorbar(label='Intensity (counts)')
    plt.xlabel('Spectrum Number')
    plt.ylabel('Wavelength (nm)')
    plt.title('Time Series Spectrogram')
    
    # Subplot 2: Mean spectrum
    plt.subplot(2, 1, 2)
    mean_spectrum = np.mean(spectra, axis=0)
    std_spectrum = np.std(spectra, axis=0)
    plt.plot(wavelengths, mean_spectrum, 'b-', linewidth=1, label='Mean')
    plt.fill_between(wavelengths,
                     mean_spectrum - std_spectrum,
                     mean_spectrum + std_spectrum,
                     alpha=0.3, label='±1 std')
    plt.xlabel('Wavelength (nm)')
    plt.ylabel('Intensity (counts)')
    plt.title('Mean Spectrum with Standard Deviation')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('time_series_spectra.png', dpi=150)
    print(f"\nTime series plot saved to 'time_series_spectra.png'")
    
    spectrometer.close()


if __name__ == '__main__':
    print("QCoDeS Ocean Optics Spectrometer Driver Examples")
    print("=" * 60)
    print("\nNote: These examples require a connected Ocean Optics spectrometer.")
    print("Please update the VISA address in the code to match your device.")
    print("\nAvailable examples:")
    print("  1. Basic spectrum acquisition")
    print("  2. Dark spectrum correction")
    print("  3. Advanced settings")
    print("  4. Time series acquisition")
    print("\nUncomment the example you want to run in the code.")
    print("=" * 60)
    
    # Uncomment the example you want to run:
    # example_basic_acquisition()
    # example_dark_spectrum_correction()
    # example_advanced_settings()
    # example_time_series()
    
    print("\nTo run an example, uncomment it in the code and run this script again.")
