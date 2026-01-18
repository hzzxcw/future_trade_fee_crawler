# Future Trade Fee Crawler

A robust, asynchronous web scraping engine built with Python to collect and validate trading fees from various futures exchanges.

## 🚀 Features

- **Asynchronous Execution**: High-performance crawling using `httpx` and `asyncio`.
- **Data Validation**: Strict schema enforcement with `Pydantic` models.
- **Resilient Parsing**: Flexible extraction logic designed to handle inconsistent HTML structures in exchange notices.
- **Anti-Bot Ready**: Built-in support for TLS fingerprinting (`curl_cffi`) and headless browsers (`Playwright`) where needed.
- **Project Governance**: Integrated developer guidelines and changelog management under `.opencode/`.

## 🛠️ Tech Stack

- **Language**: Python 3.10+
- **HTTP Client**: `httpx` (with SOCKS proxy support)
- **Parsing**: `parsel` (XPath/CSS Selectors)
- **Validation**: `Pydantic V2`
- **Logging**: `loguru`

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/hzzxcw/future_trade_fee_crawler.git
   cd future_trade_fee_crawler
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Usage

Run the main crawler by specifying the target exchange:

```bash
# Run the SHFE (Shanghai Futures Exchange) crawler
export PYTHONPATH=$PYTHONPATH:.
python main.py --exchange shfe
```

## 📂 Project Structure

```text
future_trade_fee_crawler/
├── .opencode/             # Project metadata and configuration
│   └── docs/              # Changelogs and internal documentation
├── src/
│   ├── crawlers/          # Exchange-specific crawler implementations
│   ├── core/              # Shared data models and base classes
│   └── utils/             # Helpers (proxies, encryption, etc.)
├── main.py                # CLI Entry point
├── AGENTS.md              # Developer guidelines for AI agents
└── requirements.txt       # Project dependencies
```

## 📜 Development Guidelines

If you are a developer or an AI agent working on this project, please refer to [AGENTS.md](./AGENTS.md) for detailed coding standards, workflow protocols, and interaction rules.

## 📝 Changelog

See [.opencode/docs/CHANGELOG.md](.opencode/docs/CHANGELOG.md) for the latest updates.
