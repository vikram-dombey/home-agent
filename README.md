# Home Agent

A smart home automation agent that understands natural language commands and controls your smart devices.

## Features

- 🎤 **Natural Language Processing**: Tell the agent what you want (e.g., "turn on my gym lights")
- 💡 **Smart Device Control**: Control WeMo lights, switches, and other connected devices
- 🏠 **Room-based Organization**: Organize devices by room/location
- 🔌 **Multiple Device Support**: Extensible to support various smart device types

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

### Device Mapping

Create a `devices.json` file to map natural language device names to actual devices:

```json
{
  "gym lights": {
    "type": "wemo",
    "device_name": "Basement Light",
    "ip_address": "192.168.1.100",
    "location": "basement"
  },
  "bedroom lights": {
    "type": "wemo",
    "device_name": "Bedroom Light",
    "ip_address": "192.168.1.101",
    "location": "bedroom"
  }
}
```

## Usage

```python
from home_agent import HomeAgent

agent = HomeAgent('devices.json')
agent.execute_command("turn on my gym lights")
agent.execute_command("dim bedroom lights to 50%")
agent.execute_command("turn off all lights")
```

## Project Structure

```
home-agent/
├── home_agent/
│   ├── __init__.py
│   ├── agent.py              # Main agent logic
│   ├── device_controller.py  # Device control interface
│   ├── nlp_parser.py         # Natural language processing
│   └── devices/
│       ├── wemo.py           # WeMo device driver
│       └── base.py           # Base device class
├── devices.json              # Device configuration
├── requirements.txt
└── README.md
```

## Supported Devices

- **WeMo Smart Switches & Lights**
- More devices coming soon!

## Development

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## License

MIT
