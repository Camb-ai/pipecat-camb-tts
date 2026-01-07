# pipecat-camb-tts

[Camb.ai](https://camb.ai) MARS-8 text-to-speech integration for [Pipecat](https://github.com/pipecat-ai/pipecat).

## Features

- **MARS-8 Models**: Support for `mars-8`, `mars-8-flash` (fastest), and `mars-8-instruct` (with custom instructions)
- **140+ Languages**: Extensive multilingual support with BCP-47 language codes
- **Real-time Streaming**: HTTP streaming for low-latency audio delivery
- **24kHz Audio**: High-quality PCM audio output
- **Voice Customization**: Adjustable speed (0.5x - 2.0x) and custom voice instructions

## Installation

```bash
pip install pipecat-camb-tts
```

Or install from source:

```bash
git clone https://github.com/camb-ai/pipecat-camb-tts.git
cd pipecat-camb-tts
pip install -e .
```

## Quick Start

```python
import aiohttp
from pipecat_camb import CambTTSService

async with aiohttp.ClientSession() as session:
    tts = CambTTSService(
        api_key="your-camb-api-key",
        aiohttp_session=session,
        voice_id=2681,  # Attic voice
        model="mars-8-flash",
    )

    # Use in your Pipecat pipeline
    pipeline = Pipeline([
        ...,
        tts,
        ...,
    ])
```

## Configuration

### Basic Usage

```python
from pipecat_camb import CambTTSService
from pipecat.transcriptions.language import Language

tts = CambTTSService(
    api_key="your-camb-api-key",
    aiohttp_session=session,
    voice_id=2681,
    model="mars-8-flash",
    params=CambTTSService.InputParams(
        language=Language.EN,
        speed=1.0,
    ),
)
```

### With Custom Instructions (mars-8-instruct)

```python
tts = CambTTSService(
    api_key="your-camb-api-key",
    aiohttp_session=session,
    voice_id=2681,
    model="mars-8-instruct",
    params=CambTTSService.InputParams(
        language=Language.EN,
        user_instructions="Speak with excitement and energy",
    ),
)
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `api_key` | str | required | Your Camb.ai API key |
| `aiohttp_session` | ClientSession | required | Shared aiohttp session |
| `voice_id` | int | 2681 | Voice ID (use `list_voices()` to see options) |
| `model` | str | "mars-8-flash" | Model: `mars-8`, `mars-8-flash`, `mars-8-instruct` |
| `base_url` | str | "https://client.camb.ai/apis" | API base URL |
| `sample_rate` | int | 24000 | Audio sample rate in Hz |

### InputParams

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `language` | Language | Language.EN | Output language |
| `speed` | float | 1.0 | Speech speed (0.5 to 2.0) |
| `user_instructions` | str | None | Custom instructions (mars-8-instruct only) |

## Listing Available Voices

```python
import aiohttp
from pipecat_camb import CambTTSService

async with aiohttp.ClientSession() as session:
    voices = await CambTTSService.list_voices(
        api_key="your-camb-api-key",
        aiohttp_session=session,
    )

    for voice in voices:
        print(f"{voice['id']}: {voice['name']} ({voice['gender']})")
```

## Supported Languages

The integration supports 40+ languages including:

- English (US, GB, AU)
- Spanish (ES, MX)
- French (FR, CA)
- German, Italian, Portuguese
- Japanese, Korean, Chinese (Simplified/Traditional)
- Hindi, Arabic, Russian
- And many more...

See the [language mapping](src/pipecat_camb/tts.py) for the complete list.

## Example

See the [examples](examples/) directory for complete working examples:

- [`basic_example.py`](examples/basic_example.py) - Local audio with microphone/speakers

To run the example:

```bash
export CAMB_API_KEY=your_camb_api_key
export OPENAI_API_KEY=your_openai_api_key
export DEEPGRAM_API_KEY=your_deepgram_api_key

python examples/basic_example.py --voice-id 2681
```

## Requirements

- Python 3.10+
- Pipecat 0.0.47+
- Camb.ai API key ([Get one here](https://camb.ai))

## Compatibility

| pipecat-camb-tts | Pipecat Version | Status |
|------------------|-----------------|--------|
| 0.1.0 | 0.0.47+ | Tested |

## License

BSD-2-Clause License. See [LICENSE](LICENSE) for details.

## About Camb.ai

[Camb.ai](https://camb.ai) provides state-of-the-art text-to-speech technology with the MARS-8 model family, offering natural-sounding voices in 140+ languages.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## Support

- [Camb.ai Documentation](https://docs.camb.ai)
- [Pipecat Discord](https://discord.gg/pipecat)
- [GitHub Issues](https://github.com/camb-ai/pipecat-camb-tts/issues)
