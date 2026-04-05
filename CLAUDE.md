# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Alfred Workflow for LLM-based translation with automatic language detection (Chinese ↔ English, other languages → Chinese).

## Commands

```bash
# Install dependencies
uv sync

# Test translation locally (requires config.json)
python translate.py "hello"
```

## Architecture

**Entry Point Flow:**
1. `translate.py` receives input via CLI argv, outputs Alfred JSON format directly
2. `translator.py` handles language detection (langdetect) + API call (OpenAI-compatible)
3. `config_loader.py` loads config from Alfred environment variables (LLMT_*) or local config.json
4. `json_storage.py` saves translations to date-named JSON files

**Key Design Decisions:**
- Does NOT use the deprecated `workflow/` library - outputs JSON directly to stdout
- Uses `openai` SDK for API calls (replaces raw `requests`)
- `translator.py` filters out `<think>` tags from LLM responses (for models like DeepSeek)
- Translation prompt instructs model to skip thinking and return result directly
- Configuration uses `LLMT_` prefix for environment variables to avoid conflicts

**Language Detection Logic (LANG_MAP in translator.py):**
- `zh-cn`, `zh-tw` → translate to English
- `en` → translate to Chinese
- All other languages → translate to Chinese

## Environment Variables

When running as Alfred Workflow, configure in Workflow Settings → Environment:

| Variable | Description |
|----------|-------------|
| `LLMT_API_BASE` | API endpoint (e.g., `https://api.openai.com/v1`) |
| `LLMT_API_KEY` | API key |
| `LLMT_MODEL` | Model name (e.g., `gpt-4o-mini`) |
| `LLMT_JSON_OUTPUT_DIR` | Output directory for JSON translation history |

## Alfred Workflow Setup

1. Create new Workflow → Add Script Filter
2. Keyword: `trans` (uncheck "with space")
3. Script: `python3 translate.py "{query}"`
4. Add **Run Script** Action after Script Filter
   - Script: `python3 save_to_file.py "{query}"`
   - Connect both Script Filter options to this Action
5. Configure environment variables above

## Deployment

```bash
# Copy workflow files to Alfred directory
./deploy.sh

# The script will:
# 1. Check if ALFRED_PATH is configured (edit deploy.sh to set it)
# 2. Verify target directory exists
# 3. Copy all necessary files
# 4. Prompt to run uv sync in target directory

# deploy.sh.example is the git-safe template with empty ALFRED_PATH
```

## Files

- `translate.py` - Main entry point, outputs Alfred JSON
- `save_to_file.py` - Handles save/copy via Alfred post-action
- `translator.py` - Translation logic + language detection
- `config_loader.py` - Config loading (env vars + config.json)
- `json_storage.py` - JSON file storage
- `deploy.sh` - Deployment script (gitignored, contains user-specific path)
- `deploy.sh.example` - Deployment script template (can be committed)
