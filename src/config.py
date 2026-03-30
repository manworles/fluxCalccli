"""Configuration and constants for Flux Calculator CLI."""

from typing import Dict

NETWORKS: Dict[str, Dict[str, str]] = {
    'ethereum': {
        'name': 'Ethereum Mainnet',
        'chain_id': '1',
        'currency': 'ETH',
    },
    'bsc': {
        'name': 'Binance Smart Chain',
        'chain_id': '56',
        'currency': 'BNB',
    },
    'polygon': {
        'name': 'Polygon',
        'chain_id': '137',
        'currency': 'MATIC',
    },
}

API_ENDPOINTS: Dict[str, str] = {
    'etherscan': 'https://api.etherscan.io/api',
    'bscscan': 'https://api.bscscan.com/api',
    'polygonscan': 'https://api.polygonscan.com/api',
    'coingecko': 'https://api.coingecko.com/api/v3',
    'defi_llama': 'https://api.llama.fi',
}

ALERT_THRESHOLD_GWEI: Dict[str, float] = {
    'ethereum': 100.0,
    'bsc': 10.0,
    'polygon': 100.0,
}

LOG_FILE: str = 'flux_calculator.log'
REQUEST_TIMEOUT: int = 30
MAX_RETRIES: int = 3
BACKOFF_FACTOR: float = 0.3
POLL_INTERVAL: int = 60

DEFAULT_ENV_VARS: Dict[str, str] = {
    'ETHERSCAN_API_KEY': '',
    'BSCSCAN_API_KEY': '',
    'POLYGONSCAN_API_KEY': '',
    'TELEGRAM_BOT_TOKEN': '',
    'TELEGRAM_CHAT_ID': '',
}
