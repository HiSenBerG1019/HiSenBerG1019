- 👋 Hi, I’m @HiSenBerG1019
- 👀 I’m interested in matlab and python
- 🌱 I’m currently learning matlab
- 💞️ I’m looking to collaborate on ...
- 📫 How to reach me ...

<!---
HiSenBerG1019/HiSenBerG1019 is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
You can click the Preview link to take a look at your changes.
--->

## QCoDeS Ocean Optics Driver

This repository includes a QCoDeS driver for controlling Ocean Optics spectrometers.

### Features

- 🔬 Full QCoDeS integration for Ocean Optics spectrometers
- 📊 Easy spectrum acquisition and data handling
- ⚙️ Configurable parameters (integration time, averages, trigger modes)
- 🌑 Dark spectrum correction support
- 📈 Signal processing (smoothing, nonlinearity correction)
- 📖 Comprehensive documentation and examples

### Quick Start

```python
from qcodes_oceanoptics import OceanOpticsSpectrometer

# Connect to spectrometer
spectrometer = OceanOpticsSpectrometer('oceanoptics', 'USB0::0x2457::0x1022::SERIAL::RAW')

# Configure and acquire spectrum
spectrometer.integration_time(100000)  # 100 ms
wavelengths = spectrometer.wavelengths()
spectrum = spectrometer.spectrum()
```

### Installation

```bash
pip install -r requirements.txt
pip install -e .
```

### Documentation

See [DOCUMENTATION.md](DOCUMENTATION.md) for comprehensive documentation and [examples.py](examples.py) for usage examples.

### Requirements

- Python 3.8+
- QCoDeS >= 0.37.0
- PyVISA >= 1.11.0
- NumPy >= 1.20.0
