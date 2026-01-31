# QCoDeS Ocean Optics Driver Documentation

## Overview

This package provides a QCoDeS instrument driver for Ocean Optics spectrometers, enabling seamless integration with the QCoDeS measurement framework. The driver supports common spectrometer operations and can be used for automated spectroscopy measurements.

## Features

- **Full QCoDeS Integration**: Native QCoDeS instrument driver with parameter support
- **Spectrum Acquisition**: Acquire spectral data with configurable integration time
- **Dark Spectrum Correction**: Built-in support for dark spectrum subtraction
- **Multiple Trigger Modes**: Support for normal, software, external, and synchronized triggers
- **Data Processing**: Boxcar smoothing and nonlinearity correction
- **Flexible Configuration**: Easy parameter adjustment through QCoDeS interface

## Installation

### Prerequisites

- Python 3.8 or higher
- QCoDeS 0.37.0 or higher
- PyVISA for instrument communication
- NumPy for data handling

### Install from source

```bash
# Clone the repository
git clone https://github.com/HiSenBerG1019/HiSenBerG1019.git
cd HiSenBerG1019

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

## Quick Start

### Basic Usage

```python
from qcodes_oceanoptics import OceanOpticsSpectrometer

# Connect to the spectrometer
# Replace with your actual VISA address
spectrometer = OceanOpticsSpectrometer(
    'oceanoptics',
    'USB0::0x2457::0x1022::SERIALNUMBER::RAW'
)

# Set integration time (in microseconds)
spectrometer.integration_time(100000)  # 100 ms

# Set number of averages
spectrometer.averages(10)

# Acquire spectrum
wavelengths = spectrometer.wavelengths()
spectrum = spectrometer.spectrum()

# Process your data
import matplotlib.pyplot as plt
plt.plot(wavelengths, spectrum)
plt.xlabel('Wavelength (nm)')
plt.ylabel('Intensity (counts)')
plt.show()

# Close connection
spectrometer.close()
```

## Supported Parameters

### Read/Write Parameters

| Parameter | Type | Range | Unit | Description |
|-----------|------|-------|------|-------------|
| `integration_time` | int | 10 - 65000000 | µs | Integration time for spectrum acquisition |
| `averages` | int | 1 - 5000 | - | Number of spectra to average |
| `boxcar_width` | int | 0 - 15 | pixels | Smoothing width (0 = disabled) |
| `trigger_mode` | str | normal/software/external/external_sync | - | Trigger mode selection |
| `dark_correction` | str | on/off | - | Enable/disable dark correction |
| `nonlinearity_correction` | str | on/off | - | Enable/disable nonlinearity correction |

### Read-Only Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `spectrum` | array | Acquire and return spectrum data |
| `wavelengths` | array | Get wavelength calibration |
| `serial_number` | str | Spectrometer serial number |
| `model` | str | Spectrometer model name |
| `num_pixels` | int | Number of detector pixels |

## Advanced Usage

### Dark Spectrum Correction

```python
# Enable dark correction
spectrometer.dark_correction('on')

# Acquire dark spectrum (block light first!)
spectrometer.acquire_dark_spectrum()
spectrometer.save_dark_spectrum()

# Now acquire spectrum with automatic dark subtraction
spectrum = spectrometer.spectrum()
```

### External Triggering

```python
# Set to external trigger mode
spectrometer.trigger_mode('external')

# Configure integration time
spectrometer.integration_time(50000)  # 50 ms

# Spectrum will be acquired on external trigger
spectrum = spectrometer.spectrum()
```

### Signal Processing

```python
# Enable boxcar smoothing (5-pixel width)
spectrometer.boxcar_width(5)

# Enable nonlinearity correction
spectrometer.nonlinearity_correction('on')

# Acquire processed spectrum
spectrum = spectrometer.spectrum()
```

## Integration with QCoDeS Station

```python
from qcodes import Station
from qcodes_oceanoptics import OceanOpticsSpectrometer

# Create a station
station = Station()

# Add the spectrometer to the station
spectrometer = OceanOpticsSpectrometer(
    'oceanoptics',
    'USB0::0x2457::0x1022::SERIALNUMBER::RAW'
)
station.add_component(spectrometer)

# Access through station
station.oceanoptics.integration_time(100000)
spectrum = station.oceanoptics.spectrum()

# Create a snapshot
snapshot = station.snapshot()
```

## Measurement Examples

### Single Spectrum Acquisition

```python
from qcodes.dataset import Measurement, new_experiment

# Create experiment
exp = new_experiment('spectroscopy', 'ocean_optics')

# Create measurement
meas = Measurement(exp=exp)
meas.register_parameter(spectrometer.spectrum)

# Run measurement
with meas.run() as datasaver:
    spectrum = spectrometer.spectrum()
    datasaver.add_result((spectrometer.spectrum, spectrum))
    
dataset = datasaver.dataset
```

### Time Series Measurement

```python
import time
import numpy as np

# Configure for fast acquisition
spectrometer.integration_time(50000)  # 50 ms
spectrometer.averages(1)

# Acquire time series
n_measurements = 100
wavelengths = spectrometer.wavelengths()
spectra = []

for i in range(n_measurements):
    spectrum = spectrometer.spectrum()
    spectra.append(spectrum)
    time.sleep(0.1)  # 100ms between measurements

spectra = np.array(spectra)

# Analyze time series
mean_spectrum = np.mean(spectra, axis=0)
std_spectrum = np.std(spectra, axis=0)
```

## Finding Your VISA Address

To find the VISA address of your Ocean Optics spectrometer:

```python
import pyvisa

# List all available VISA resources
rm = pyvisa.ResourceManager()
resources = rm.list_resources()
print("Available VISA resources:")
for resource in resources:
    print(f"  {resource}")
```

Ocean Optics spectrometers typically use USB connections with addresses like:
- `USB0::0x2457::0x1022::SERIALNUMBER::RAW`
- `USB0::0x2457::0x101E::SERIALNUMBER::INSTR`

The vendor ID (0x2457) is Ocean Optics. The product ID varies by model.

## Supported Models

This driver is designed to work with Ocean Optics spectrometers that support VISA communication. Common models include:

- USB2000+
- USB4000
- HR2000+
- Flame series
- QE65000
- Maya2000 Pro
- And other Ocean Optics USB spectrometers

**Note**: The specific command set may vary between models. This driver uses a generic command structure that should work with most models, but you may need to adjust commands for your specific device.

## Communication Protocol

Ocean Optics spectrometers can use different communication protocols:

1. **OmniDriver**: Ocean Optics' native driver (Windows)
2. **SeaBreeze**: Open-source driver for Ocean Optics devices
3. **Direct USB/VISA**: Direct communication using VISA

This QCoDeS driver uses VISA communication. Make sure your spectrometer supports VISA or use a VISA-compatible wrapper.

## Troubleshooting

### Cannot connect to spectrometer

1. Verify the VISA address is correct
2. Ensure the spectrometer is powered and connected
3. Check that appropriate drivers are installed (Ocean Optics OmniDriver or SeaBreeze)
4. Try listing resources: `pyvisa.ResourceManager().list_resources()`

### Timeout errors

- Increase VISA timeout: `spectrometer.visa_handle.timeout = 10000`  # 10 seconds
- Reduce integration time if set too high
- Check that spectrometer is not busy with another operation

### Spectrum data format issues

- The driver assumes ASCII comma or space-separated data
- If your spectrometer uses binary format, you may need to modify `_parse_spectrum_data()`
- Check the spectrometer's communication manual for data format details

## API Reference

### OceanOpticsSpectrometer Class

Main driver class for Ocean Optics spectrometers.

#### Methods

##### `__init__(name, address, **kwargs)`
Initialize the spectrometer connection.

##### `acquire_dark_spectrum()`
Acquire and store a dark spectrum for background subtraction.

##### `save_dark_spectrum(filename=None)`
Save the current dark spectrum to memory or file.

##### `load_dark_spectrum(filename=None)`
Load a previously saved dark spectrum.

##### `get_idn()`
Get instrument identification information.

Returns a dictionary with keys: `vendor`, `model`, `serial`, `firmware`

## Examples

See `examples.py` for complete working examples including:
- Basic spectrum acquisition
- Dark spectrum correction
- Advanced settings configuration
- Time series measurements

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is licensed under the MIT License.

## Acknowledgments

- QCoDeS team for the excellent measurement framework
- Ocean Optics for their spectrometers and documentation
- The open-source community for related tools and drivers

## References

- [QCoDeS Documentation](https://qcodes.github.io/Qcodes/)
- [Ocean Optics](https://www.oceaninsight.com/)
- [PyVISA Documentation](https://pyvisa.readthedocs.io/)
- [SeaBreeze (Open Source Ocean Optics Driver)](https://github.com/ap--/python-seabreeze)

## Support

For questions or issues:
- Open an issue on GitHub
- Check the Ocean Optics documentation for your specific model
- Consult the QCoDeS documentation for general QCoDeS questions
