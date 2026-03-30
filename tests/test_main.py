#!/usr/bin/env python3
"""
Unit tests for Flux Calculator CLI.
Tests core functionality with mocked external API calls.
"""

import unittest
from unittest.mock import patch, MagicMock, Mock
import json
from datetime import datetime

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils import (
    validate_gas_price,
    convert_wei_to_gwei,
    convert_gwei_to_usd,
    format_gas_report,
    check_alert_threshold,
    parse_json_response,
    sanitize_network_name,
    create_session_with_retries,
)


class TestGasPriceValidation(unittest.TestCase):
    """Test gas price validation functions."""

    def test_validate_gas_price_valid_float(self):
        """Test validation with valid float input."""
        result = validate_gas_price(45.5)
        self.assertEqual(result, 45.5)

    def test_validate_gas_price_valid_string(self):
        """Test validation with valid string input."""
        result = validate_gas_price('50.0')
        self.assertEqual(result, 50.0)

    def test_validate_gas_price_negative(self):
        """Test validation rejects negative prices."""
        result = validate_gas_price(-10.0)
        self.assertIsNone(result)

    def test_validate_gas_price_invalid(self):
        """Test validation rejects invalid input."""
        result = validate_gas_price('invalid')
        self.assertIsNone(result)


class TestConversionFunctions(unittest.TestCase):
    """Test unit conversion functions."""

    def test_convert_wei_to_gwei(self):
        """Test Wei to Gwei conversion."""
        result = convert_wei_to_gwei(1e9)
        self.assertEqual(result, 1.0)

    def test_convert_wei_to_gwei_large_value(self):
        """Test Wei to Gwei with large value."""
        result = convert_wei_to_gwei(1e10)
        self.assertEqual(result, 10.0)

    def test_convert_gwei_to_usd(self):
        """Test Gwei to USD conversion."""
        result = convert_gwei_to_usd(50.0, 2000.0)
        self.assertAlmostEqual(result, 0.0001, places=6)


class TestFormatting(unittest.TestCase):
    """Test formatting functions."""

    def test_format_gas_report(self):
        """Test gas report formatting."""
        gas_data = {
            'standard': 45.5,
            'fast': 50.0,
            'instant': 55.0,
            'usd_estimate': 0.0005
        }
        result = format_gas_report('Ethereum', gas_data)
        self.assertIn('Ethereum', result)
        self.assertIn('45.5', result)
        self.assertIn('50.0', result)

    def test_sanitize_network_name(self):
        """Test network name sanitization."""
        result = sanitize_network_name('ethereum_mainnet')
        self.assertEqual(result, 'Ethereum Mainnet')

    def test_sanitize_network_name_lowercase(self):
        """Test network name sanitization with lowercase."""
        result = sanitize_network_name('bsc')
        self.assertEqual(result, 'Bsc')


class TestAlertThreshold(unittest.TestCase):
    """Test alert threshold checking."""

    def test_check_alert_threshold_exceeds(self):
        """Test threshold exceeded."""
        result = check_alert_threshold(100.0, 50.0)
        self.assertTrue(result)

    def test_check_alert_threshold_below(self):
        """Test price below threshold."""
        result = check_alert_threshold(25.0, 50.0)
        self.assertFalse(result)

    def test_check_alert_threshold_equal(self):
        """Test price equal to threshold."""
        result = check_alert_threshold(50.0, 50.0)
        self.assertFalse(result)


class TestJSONParsing(unittest.TestCase):
    """Test JSON parsing functions."""

    def test_parse_json_response_valid(self):
        """Test parsing valid JSON."""
        json_str = '{"price": 45.5, "network": "ethereum"}'
        result = parse_json_response(json_str)
        self.assertEqual(result['price'], 45.5)
        self.assertEqual(result['network'], 'ethereum')

    def test_parse_json_response_invalid(self):
        """Test parsing invalid JSON."""
        result = parse_json_response('{invalid json}')
        self.assertIsNone(result)


class TestSessionCreation(unittest.TestCase):
    """Test session creation with retries."""

    def test_create_session_with_retries(self):
        """Test session is created successfully."""
        session = create_session_with_retries(max_retries=3)
        self.assertIsNotNone(session)
        self.assertTrue(hasattr(session, 'get'))
        self.assertTrue(hasattr(session, 'post'))


if __name__ == '__main__':
    unittest.main()
