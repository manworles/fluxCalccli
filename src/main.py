#!/usr/bin/env python3
"""
Flux Calculator CLI - Real-time blockchain gas price analyzer with alerts.
Monitors gas prices across BSC, Ethereum, and Polygon chains.
"""

import os
import sys
import logging
import json
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from dotenv import load_dotenv
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from config import (
    NETWORKS,
    API_ENDPOINTS,
    ALERT_THRESHOLD_GWEI,
    LOG_FILE,
    REQUEST_TIMEOUT,
    MAX_RETRIES,
    BACKOFF_FACTOR,
)

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)


class GasPriceMonitor:
    """Monitor and analyze gas prices across multiple blockchain networks."""

    def __init__(self) -> None:
        """Initialize the gas price monitor with API keys and session."""
        self.etherscan_key: str = os.getenv('ETHERSCAN_API_KEY', '')
        self.bscscan_key: str = os.getenv('BSCSCAN_API_KEY', '')
        self.polygonscan_key: str = os.getenv('POLYGONSCAN_API_KEY', '')
        self.telegram_token: str = os.getenv('TELEGRAM_BOT_TOKEN', '')
        self.telegram_chat_id: str = os.getenv('TELEGRAM_CHAT_ID', '')
        self.session: requests.Session = self._create_session()
        self.gas_history: Dict[str, List[float]] = {chain: [] for chain in NETWORKS.keys()}

    def _create_session(self) -> requests.Session:
        """Create a requests session with retry strategy."""
        session = requests.Session()
        retry_strategy = Retry(
            total=MAX_RETRIES,
            backoff_factor=BACKOFF_FACTOR,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount('http://', adapter)
        session.mount('https://', adapter)
        return session

    def fetch_gas_price_ethereum(self) -> Optional[float]:
        """Fetch gas price from Ethereum using Etherscan API."""
        try:
            url = API_ENDPOINTS['etherscan']
            params = {
                'apikey': self.etherscan_key,
                'action': 'gastracker',
                'module': 'gastracker',
            }
            response = self.session.get(
                url, params=params, timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            data = response.json()
            if data['status'] == '1':
                standard_gwei = float(data['result']['SafeGasPrice'])
                logger.info(f'Ethereum gas price: {standard_gwei} Gwei')
                return standard_gwei
        except Exception as e:
            logger.error(f'Error fetching Ethereum gas price: {e}')
        return None

    def fetch_gas_price_bsc(self) -> Optional[float]:
        """Fetch gas price from BSC using BscScan API."""
        try:
            url = API_ENDPOINTS['bscscan']
            params = {
                'apikey': self.bscscan_key,
                'action': 'gastracker',
                'module': 'gastracker',
            }
            response = self.session.get(
                url, params=params, timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            data = response.json()
            if data['status'] == '1':
                standard_gwei = float(data['result']['SafeGasPrice'])
                logger.info(f'BSC gas price: {standard_gwei} Gwei')
                return standard_gwei
        except Exception as e:
            logger.error(f'Error fetching BSC gas price: {e}')
        return None

    def fetch_gas_price_polygon(self) -> Optional[float]:
        """Fetch gas price from Polygon using PolygonScan API."""
        try:
            url = API_ENDPOINTS['polygonscan']
            params = {
                'apikey': self.polygonscan_key,
                'action': 'gastracker',
                'module': 'gastracker',
            }
            response = self.session.get(
                url, params=params, timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            data = response.json()
            if data['status'] == '1':
                standard_gwei = float(data['result']['SafeGasPrice'])
                logger.info(f'Polygon gas price: {standard_gwei} Gwei')
                return standard_gwei
        except Exception as e:
            logger.error(f'Error fetching Polygon gas price: {e}')
        return None

    def fetch_all_gas_prices(self) -> Dict[str, Optional[float]]:
        """Fetch gas prices from all networks."""
        prices = {
            'ethereum': self.fetch_gas_price_ethereum(),
            'bsc': self.fetch_gas_price_bsc(),
            'polygon': self.fetch_gas_price_polygon(),
        }
        return prices

    def calculate_statistics(self, prices: Dict[str, Optional[float]]) -> Dict[str, float]:
        """Calculate statistics from current gas prices."""
        valid_prices = [p for p in prices.values() if p is not None]
        
        if not valid_prices:
            return {}
        
        stats = {
            'average': sum(valid_prices) / len(valid_prices),
            'minimum': min(valid_prices),
            'maximum': max(valid_prices),
            'standard_deviation': self._calculate_std_dev(valid_prices),
        }
        return stats

    def _calculate_std_dev(self, values: List[float]) -> float:
        """Calculate standard deviation of values."""
        if len(values) < 2:
            return 0.0
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
        return variance ** 0.5

    def update_history(self, prices: Dict[str, Optional[float]]) -> None:
        """Update gas price history for trend analysis."""
        for chain, price in prices.items():
            if price is not None and chain in self.gas_history:
                self.gas_history[chain].append(price)
                if len(self.gas_history[chain]) > 100:
                    self.gas_history[chain].pop(0)

    def detect_alerts(self, prices: Dict[str, Optional[float]]) -> List[str]:
        """Detect gas price alerts based on thresholds."""
        alerts = []
        for chain, price in prices.items():
            if price is None:
                continue
            threshold = ALERT_THRESHOLD_GWEI.get(chain, 100)
            if price > threshold:
                alert_msg = f'⚠️ {chain.upper()} gas price ALERT: {price} Gwei (threshold: {threshold} Gwei)'
                alerts.append(alert_msg)
                logger.warning(alert_msg)
        return alerts

    def send_telegram_alert(self, message: str) -> bool:
        """Send alert notification via Telegram."""
        if not self.telegram_token or not self.telegram_chat_id:
            logger.debug('Telegram credentials not configured')
            return False
        
        try:
            url = f'https://api.telegram.org/bot{self.telegram_token}/sendMessage'
            payload = {
                'chat_id': self.telegram_chat_id,
                'text': message,
                'parse_mode': 'HTML',
            }
            response = self.session.post(url, json=payload, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            logger.info('Telegram alert sent successfully')
            return True
        except Exception as e:
            logger.error(f'Failed to send Telegram alert: {e}')
            return False

    def run(self) -> None:
        """Main execution loop for monitoring gas prices."""
        logger.info('Starting Flux Calculator - Gas Price Monitor')
        
        prices = self.fetch_all_gas_prices()
        self.update_history(prices)
        
        stats = self.calculate_statistics(prices)
        if stats:
            logger.info(f'Gas Price Statistics: {json.dumps(stats, indent=2)}')
        
        alerts = self.detect_alerts(prices)
        if alerts:
            alert_text = '\n'.join(alerts)
            logger.warning(f'Alerts detected:\n{alert_text}')
            self.send_telegram_alert(alert_text)
        
        summary = {
            'timestamp': datetime.now().isoformat(),
            'prices': prices,
            'statistics': stats,
            'alerts_count': len(alerts),
        }
        logger.info(f'Summary: {json.dumps(summary, indent=2)}')


def main() -> None:
    """Entry point for the application."""
    try:
        monitor = GasPriceMonitor()
        monitor.run()
    except KeyboardInterrupt:
        logger.info('Application interrupted by user')
        sys.exit(0)
    except Exception as e:
        logger.critical(f'Critical error: {e}', exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
