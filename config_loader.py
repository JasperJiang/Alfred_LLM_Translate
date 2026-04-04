# -*- coding: utf-8 -*-
import json
import os

def load_config():
    """Load config from Alfred environment variables or local config.json file.

    Environment variables (Alfred Workflow settings):
        LLMT_API_BASE: API endpoint
        LLMT_API_KEY: API key
        LLMT_MODEL: Model name
        LLMT_JSON_OUTPUT_DIR: Output directory for JSON files

    If env vars not set, falls back to local config.json for local testing.
    """
    # Try Alfred environment variables first (prefix LLMT_)
    env_config = {
        'api_base': os.environ.get('LLMT_API_BASE'),
        'api_key': os.environ.get('LLMT_API_KEY'),
        'model': os.environ.get('LLMT_MODEL'),
        'json_output_dir': os.environ.get('LLMT_JSON_OUTPUT_DIR'),
    }

    # Check if all required env vars are set
    if all(env_config.values()):
        return env_config

    # Fall back to local config.json for development/testing
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')
    if os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    # Return None if no config found
    return None

def is_configured():
    """Check if configuration is available (either from env vars or config.json)."""
    config = load_config()
    return config is not None and all(config.values())
