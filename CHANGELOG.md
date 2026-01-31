# Changelog

All notable changes to the QCoDeS Ocean Optics driver will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-01-31

### Added
- Initial release of QCoDeS Ocean Optics spectrometer driver
- Core driver implementation (`OceanOpticsSpectrometer` class)
- Support for spectrum acquisition with configurable parameters:
  - Integration time (10 µs to 65 s)
  - Number of averages (1 to 5000)
  - Boxcar smoothing (0 to 15 pixels)
  - Trigger modes (normal, software, external, external sync)
- Dark spectrum correction functionality:
  - Acquire dark spectrum
  - Save/load dark spectrum
  - Enable/disable dark correction
- Signal processing features:
  - Nonlinearity correction
  - Boxcar smoothing
- Instrument identification and metadata:
  - Serial number query
  - Model name query
  - Firmware version query
  - Number of pixels query
- Wavelength calibration support
- Comprehensive documentation (DOCUMENTATION.md)
- Installation guide (INSTALL.md)
- Usage examples (examples.py) including:
  - Basic spectrum acquisition
  - Dark spectrum correction workflow
  - Advanced settings configuration
  - Time series measurements with visualization
- Unit tests for package structure and basic functionality
- Python package setup (setup.py, requirements.txt, MANIFEST.in)
- MIT License
- .gitignore for Python projects

### Dependencies
- QCoDeS >= 0.37.0
- NumPy >= 1.20.0
- PyVISA >= 1.11.0
- PyVISA-py >= 0.5.0

### Documentation
- Comprehensive API documentation
- Quick start guide
- Installation instructions
- Troubleshooting guide
- Integration examples with QCoDeS Station
- Measurement examples
- VISA address configuration guide

### Testing
- Basic import and structure tests
- Data parsing tests
- Package metadata validation

### Known Limitations
- Communication protocol is generic and may require customization for specific Ocean Optics models
- Binary data format not yet supported (ASCII only)
- Requires VISA-compatible interface

### Future Enhancements (Planned)
- Support for binary data transfer
- Additional Ocean Optics specific features
- Enhanced error handling
- More comprehensive test suite
- Support for specific Ocean Optics models (USB2000+, USB4000, Flame, etc.)
- Integration with SeaBreeze library
- Async spectrum acquisition
- Spectrum analysis utilities

## Version History

- **0.1.0** - Initial release with core functionality
