# Installation Guide

## Quick Installation

### Option 1: Install from Source (Development)

```bash
# Clone the repository
git clone https://github.com/HiSenBerG1019/HiSenBerG1019.git
cd HiSenBerG1019

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in editable mode
pip install -e .
```

### Option 2: Install Dependencies Only

If you just want to use the driver without installing the package:

```bash
pip install qcodes>=0.37.0 numpy>=1.20.0 pyvisa>=1.11.0 pyvisa-py>=0.5.0
```

## System Requirements

- **Python**: 3.8 or higher
- **Operating System**: Windows, macOS, or Linux
- **Hardware**: Ocean Optics spectrometer with VISA support

## Dependencies

The driver requires the following Python packages:

- **QCoDeS** (>= 0.37.0): Quantum Control and Data Acquisition framework
- **NumPy** (>= 1.20.0): Numerical computing library
- **PyVISA** (>= 1.11.0): Python interface to VISA
- **PyVISA-py** (>= 0.5.0): Pure Python backend for PyVISA

## VISA Backend Installation

### Option 1: NI-VISA (Recommended for Windows)

Download and install National Instruments VISA from:
https://www.ni.com/en-us/support/downloads/drivers/download.ni-visa.html

### Option 2: PyVISA-py (Pure Python, Cross-platform)

Already included in requirements.txt. No additional installation needed.

```bash
pip install pyvisa-py
```

## Ocean Optics Driver Installation

Depending on your spectrometer model, you may need Ocean Optics drivers:

### Windows
- Download Ocean Optics OmniDriver from Ocean Insight website
- Follow the installation instructions

### Linux/macOS
- Install SeaBreeze (open-source driver):
  ```bash
  # Using pip
  pip install seabreeze
  
  # Or using conda
  conda install -c conda-forge seabreeze
  ```

## Verifying Installation

Test that everything is installed correctly:

```python
# Test 1: Import the package
import qcodes_oceanoptics
print(f"Package version: {qcodes_oceanoptics.__version__}")

# Test 2: Check VISA resources
import pyvisa
rm = pyvisa.ResourceManager()
print("Available VISA resources:")
for resource in rm.list_resources():
    print(f"  {resource}")

# Test 3: Import the driver
from qcodes_oceanoptics import OceanOpticsSpectrometer
print("Driver imported successfully!")
```

## Troubleshooting

### Issue: "No module named 'qcodes'"

**Solution**: Install QCoDeS
```bash
pip install qcodes
```

### Issue: "Could not find VISA library"

**Solutions**:
1. Install NI-VISA (Windows) or libvisa (Linux/macOS)
2. Or use PyVISA-py backend:
   ```python
   import pyvisa
   rm = pyvisa.ResourceManager('@py')
   ```

### Issue: "No VISA resources found"

**Troubleshooting steps**:
1. Ensure the spectrometer is connected via USB
2. Check that Ocean Optics drivers are installed
3. Verify the device shows up in Device Manager (Windows) or lsusb (Linux)
4. Try a different USB port or cable

### Issue: "Permission denied" (Linux)

**Solution**: Add your user to the dialout/plugdev group
```bash
sudo usermod -a -G dialout $USER
sudo usermod -a -G plugdev $USER
# Log out and log back in for changes to take effect
```

## Next Steps

After installation:
1. Read [DOCUMENTATION.md](DOCUMENTATION.md) for comprehensive usage guide
2. Try the examples in [examples.py](examples.py)
3. Connect to your spectrometer and start acquiring data!

## Getting Help

If you encounter issues:
- Check the [DOCUMENTATION.md](DOCUMENTATION.md) file
- Review Ocean Optics spectrometer documentation
- Check QCoDeS documentation: https://qcodes.github.io/Qcodes/
- Open an issue on GitHub
