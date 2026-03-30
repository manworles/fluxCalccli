# Flux Calculator CLI

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/fluxcalccli/fluxcalccli/graphs/commit-activity)

A real-time blockchain gas price analyzer and alert system for BSC, Ethereum, and Polygon networks. Monitor network congestion, track historical trends, and receive notifications when gas prices exceed your thresholds.

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Example Output](#example-output)
- [API Support](#api-support)
- [FAQ](#faq)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Multi-Chain Monitoring**: Real-time gas price tracking for BSC, Ethereum, and Polygon
- **Smart Alerts**: Customizable threshold-based notifications when gas prices spike
- **Historical Analysis**: Track and analyze gas price trends over time
- **Persistent Logging**: Comprehensive logs for debugging and monitoring
- **Retry Logic**: Robust HTTP request handling with exponential backoff
- **CLI Interface**: User-friendly command-line tool with multiple commands
- **JSON Export**: Export gas price data for external analysis
- **Docker Support**: Pre-configured containerized deployment

## Architecture

```
fluxCalccli/
├── main.py              # Entry point, CLI argument parsing
├── config.py            # Configuration constants and network definitions
├── utils.py             # Helper functions, API wrappers, data formatters
├── alerts.py            # Alert generation and notification logic
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
└── Dockerfile           # Container configuration
```

**Data Flow**:
1. CLI receives user command
2. `GasPriceMonitor` fetches prices from configured API endpoints
3. Data validated and formatted by utility functions
4. Alerts triggered if thresholds exceeded
5. Results logged and displayed to user

## Installation

### From Source

```bash
git clone https://github.com/fluxcalccli/fluxcalccli.git
cd fluxCalccli
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Using pip

```bash
pip install fluxcalccli
```

### Docker

```bash
docker build -t fluxcalccli:latest .
docker run --rm fluxcalccli:latest monitor --chain ethereum
```

## Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

**Available Variables**:

```env
# API Configuration
GASPRICE_API_KEY=your_api_key_here
REQUEST_TIMEOUT=10
MAX_RETRIES=3
BACKOFF_FACTOR=0.5

# Alert Configuration
ALERT_THRESHOLD_GWEI=50
ALERT_EMAIL=your_email@example.com
ALERT_SLACK_WEBHOOK=https://hooks.slack.com/services/YOUR/WEBHOOK

# Logging
LOG_LEVEL=INFO
LOG_FILE=flux_monitor.log
```

## Usage

### Monitor Single Chain

```bash
flux-cli monitor --chain ethereum
flux-cli monitor --chain bsc
flux-cli monitor --chain polygon
```

### Monitor All Chains

```bash
flux-cli monitor --all
```

### Get Historical Data

```bash
flux-cli history --chain ethereum --hours 24
```

### Export to JSON

```bash
flux-cli export --output prices.json --chain ethereum
```

### Continuous Monitoring with Alerts

```bash
flux-cli watch --threshold 75 --interval 60
```

## Example Output

```
┌─────────────────────────────────────────────────────────────────┐
│ Gas Price Report - 2025-01-15 14:32:45 UTC                     │
├─────────────────────────────────────────────────────────────────┤
│ ETHEREUM                                                        │
│   Standard:  45.23 Gwei  (↑ 3.2% from 1h ago)                 │
│   Fast:      52.18 Gwei  (↑ 1.8% from 1h ago)                 │
│   Instant:   78.50 Gwei  (↓ 2.1% from 1h ago)                 │
│   Est. Tx:   $12.40                                            │
├─────────────────────────────────────────────────────────────────┤
│ BSC                                                             │
│   Standard:   3.45 Gwei   (↑ 0.5% from 1h ago)                │
│   Fast:       4.12 Gwei   (↑ 1.2% from 1h ago)                │
│   Instant:    5.89 Gwei   (↓ 0.3% from 1h ago)                │
│   Est. Tx:    $0.18                                            │
├─────────────────────────────────────────────────────────────────┤
│ POLYGON                                                         │
│   Standard:   28.15 Gwei  (↑ 2.8% from 1h ago)                │
│   Fast:       35.42 Gwei  (↑ 1.5% from 1h ago)                │
│   Instant:    52.78 Gwei  (↓ 1.9% from 1h ago)                │
│   Est. Tx:    $2.15                                            │
└─────────────────────────────────────────────────────────────────┘

⚠ ALERT: Ethereum gas price exceeds threshold of 75 Gwei
```

## API Support

Supported data providers:

| Network | Provider | Endpoint |
|---------|----------|----------|
| Ethereum | Etherscan | `https://api.etherscan.io/api` |
| Ethereum | Infura | `https://mainnet.infura.io/v3/` |
| BSC | BscScan | `https://api.bscscan.com/api` |
| Polygon | PolygonScan | `https://api.polygonscan.com/api` |

## FAQ

**Q: How often are gas prices updated?**
A: By default, every 60 seconds. Configure with `--interval` flag.

**Q: Can I use multiple alert thresholds?**
A: Yes, set separate thresholds per chain in `.env` or via CLI flags.

**Q: What happens if API fails?**
A: Automatic retry with exponential backoff (up to 3 attempts).

**Q: How are historical prices stored?**
A: In memory during session or exported to JSON for persistence.

**Q: Can I run this 24/7?**
A: Yes, use Docker with restart policy: `--restart=always`

**Q: Is there a web interface?**
A: Currently CLI-only. Web dashboard planned for v2.0.

## Contributing

Contributions welcome! Please:

1. Fork repository
2. Create feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Submit Pull Request

## License

MIT License - see [LICENSE](LICENSE) file for details.

---

**Disclaimer**: This tool provides information only. Always verify gas prices independently before transactions. Not responsible for transaction failures or financial losses.
