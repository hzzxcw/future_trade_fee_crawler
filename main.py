import argparse
import asyncio
from loguru import logger
from src.crawlers.shfe_crawler import SHFECrawler

async def main():
    parser = argparse.ArgumentParser(description="Future Trade Fee Crawler")
    parser.add_argument("--exchange", type=str, required=True, help="Exchange to crawl (e.g., shfe)")
    
    args = parser.parse_args()
    
    if args.exchange.lower() == "shfe":
        crawler = SHFECrawler()
        await crawler.run()
    else:
        logger.error(f"Exchange {args.exchange} is not supported yet.")

if __name__ == "__main__":
    asyncio.run(main())
