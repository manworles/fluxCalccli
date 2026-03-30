#!/usr/bin/env python3
"""
Utility functions for Flux Calculator CLI.
Provides data validation, formatting, and API helper functions.
"""

import json
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logger = logging.getLogger(__name__)


def create_session_with_retries(
    max_retries: int = 3,
    backoff_factor: float = 0.5,
    timeout: int = 10
) -> requests.Session:
    """
    Create a requests session with automatic retry strategy.

    Args:
        max_retries: Maximum number of retry attempts
        backoff_factor: Backoff factor for exponential retry delay
        timeout: Request timeout in seconds

    Returns:
        Configured requests.Session object
    """
    session = requests.Session()
    retry_strategy = Retry(
        total=max_retries,
        backoff_factor=backoff_factor,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=['GET', 'POST']
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session


def validate_gas_price(price: Any) -> Optional[float]:
    """
    Validate and convert gas price to float.

    Args:
        price: Gas price value to validate

    Returns:
        Float value if valid, None otherwise
    """
    try:
        gas_price = float(price)
        if gas_price < 0:
            logger.warning(f"Negative gas price detected: {gas_price}")
            return None
        return gas_price
    except (ValueError, TypeError):
        logger.error(f"Invalid gas price format: {price}")
        return None


def convert_wei_to_gwei(wei_value: float) -> float:
    """
    Convert Wei to Gwei.

    Args:
        wei_value: Value in Wei

    Returns:
        Value converted to Gwei
    """
    return wei_value / 1e9


def convert_gwei_to_usd(gwei_price: float, token_price_usd: float) -> float:
    """
    Convert gas price in Gwei to USD equivalent.

    Args:
        gwei_price: Gas price in Gwei
        token_price_usd: Current token price in USD

    Returns:
        Estimated gas cost in USD
    """
    wei_price = gwei_price * 1e9
    return (wei_price / 1e18) * token_price_usd


def format_gas_report(network_name: str, gas_data: Dict[str, Any]) -> str:
    """
    Format gas price data for display.

    Args:
        network_name: Name of the blockchain network
        gas_data: Dictionary containing gas price information

    Returns:
        Formatted string representation of gas data
    """
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    report = f"\n{'='*50}\n"
    report += f"Network: {network_name}\n"
    report += f"Timestamp: {timestamp}\n"
    report += f"Standard: {gas_data.get('standard', 'N/A')} Gwei\n"
    report += f"Fast: {gas_data.get('fast', 'N/A')} Gwei\n"
    report += f"Instant: {gas_data.get('instant', 'N/A')} Gwei\n"
    if 'usd_estimate' in gas_data:
        report += f"Estimated Cost (USD): ${gas_data['usd_estimate']:.4f}\n"
    report += f"{'='*50}"
    return report


def check_alert_threshold(
    current_price: float,
    threshold: float
) -> bool:
    """
    Check if current gas price exceeds alert threshold.

    Args:
        current_price: Current gas price in Gwei
        threshold: Alert threshold in Gwei

    Returns:
        True if price exceeds threshold, False otherwise
    """
    return current_price > threshold


def parse_json_response(response: str) -> Optional[Dict[str, Any]]:
    """
    Parse JSON response with error handling.

    Args:
        response: JSON string to parse

    Returns:
        Parsed dictionary or None if parsing fails
    """
    try:
        return json.loads(response)
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON response: {e}")
        return None


def sanitize_network_name(name: str) -> str:
    """
    Sanitize network name for display.

    Args:
        name: Raw network name

    Returns:
        Cleaned network name
    """
    return name.strip().lower().replace('_', ' ').title()
