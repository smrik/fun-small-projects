# evas_flat - Holland2Stay Residence Monitor

Web scraper and WhatsApp notification bot for monitoring apartment availability on the Holland2Stay residential platform.

## Overview

This bot automatically checks for new 1-bedroom apartment listings in Leiden on holland2stay.com and sends WhatsApp notifications when new properties become available. Features a role-based notification system distinguishing between owners and regular users.

## Features

- **Automated Monitoring**: Periodic checks for new residence listings
- **WhatsApp Notifications**: Real-time alerts via CallMeBot API
- **Role-Based Alerts**: Different notification levels for owners vs. regular users
- **Caching**: Saves HTML pages for debugging and analysis
- **Error Handling**: Robust logging and exception handling

## Tech Stack

- **Python 3**
- **Selenium**: Browser automation for web scraping
- **webdriver-manager**: Automatic ChromeDriver management
- **requests**: HTTP calls for WhatsApp API
- **CallMeBot API**: Third-party WhatsApp notification service

## Installation

```bash
pip install selenium webdriver-manager requests
```

## Usage

⚠️ **Before first use**: Configure credentials in `tracker_bot.py`:
- Replace phone number placeholders with actual numbers
- Add CallMeBot API keys (get from https://www.callmebot.com/)
- Update target location/bedroom count if needed

```python
# Edit these lines in tracker_bot.py
OWNER_PHONE = "your_phone_number"
OWNER_API_KEY = "your_api_key"
# ... etc
```

Run the bot:
```bash
python tracker_bot.py
```

## Files

- `tracker_bot.py` - Main production bot with role-based notifications (211 lines)
- `tracker_bot copy.py` - Backup/variant version
- `whatsapptest.py` - Simple test version (97 lines)
- `*.htm` - Cached web pages from target website

## Configuration

The bot monitors:
- **Location**: Leiden
- **Type**: 1 bedroom apartments
- **Source**: holland2stay.com

To change monitoring parameters, edit the search URL and parsing logic in `tracker_bot.py`.

## Security Notes

⚠️ **Important**:
- Never commit files with actual phone numbers or API keys
- Use environment variables for credentials in production
- Consider using `.env` file with `python-dotenv` package

## Legal Considerations

- Ensure compliance with holland2stay.com terms of service
- Respect rate limiting and robots.txt
- For personal use only

## Status

**75% Complete** - Functional but needs:
- [ ] Environment variables for credentials
- [ ] Configuration file for parameters
- [ ] Better error handling for network issues
- [ ] Rate limiting to avoid being blocked
- [ ] Unit tests

## Future Improvements

- Add email notifications as alternative to WhatsApp
- Support multiple locations/property types
- Add database to track historical availability
- Create web dashboard for monitoring

## License

MIT License

## Attribution

Organization and documentation created with assistance from Claude Code. All code is original work.

---

*Created 2023-2024*
