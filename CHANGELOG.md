# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-01-07

### Added

- Initial release of Camb.ai MARS-8 TTS integration for Pipecat
- Support for MARS-8 model variants: `mars-8`, `mars-8-flash`, `mars-8-instruct`
- HTTP streaming for real-time audio delivery
- 24kHz PCM audio output
- Language mapping for 40+ languages
- Adjustable speech speed (0.5x - 2.0x)
- Custom voice instructions support for `mars-8-instruct` model
- `list_voices()` static method to fetch available voices
- Comprehensive error handling (401, 403, 404, 429, 5xx)
- Text length validation (3-3000 characters)
- Metrics and tracing support
- Basic example with local audio transport

### Compatibility

- Tested with Pipecat 0.0.47+
- Python 3.10+
