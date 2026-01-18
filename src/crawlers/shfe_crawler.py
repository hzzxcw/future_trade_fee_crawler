import httpx
import asyncio
import re
from parsel import Selector
from loguru import logger
from datetime import datetime
from src.core.models import TradeFee

class SHFECrawler:
    def __init__(self):
        self.url = "https://www.shfe.com.cn/publicnotice/notice/202601/t20260107_830048.html"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
        }

    async def fetch_notice(self) -> str:
        async with httpx.AsyncClient(verify=False) as client:
            response = await client.get(self.url, headers=self.headers)
            response.raise_for_status()
            return response.text

    def parse_notice(self, html: str) -> list[TradeFee]:
        sel = Selector(text=html)
        title = sel.css("h1.title::text").get("").strip()
        date_str = sel.xpath("//div[@class='nav_left']/span/text()").get("").replace("发布日期：", "").strip()
        
        content_div = sel.css("div.TRS_Editor")
        paragraphs = content_div.xpath(".//p//text() | .//span//text()").getall()
        full_text = " ".join([p.strip() for p in paragraphs if p.strip()])
        
        fees = []
        seen = set()
        
        # Pattern for "XX期货 XX合约日内平今仓交易手续费调整为 XX"
        pattern = r"(\w+)\s*期货\s*(\w+)\s*合约日内平今仓交易手续费调整为\s*([^。&]+)"
        matches = re.finditer(pattern, full_text)
        
        for match in matches:
            symbol = match.group(1).strip()
            contract = match.group(2).strip()
            fee_value = match.group(3).strip()
            
            identifier = f"{symbol}-{contract}-{fee_value}"
            if identifier in seen:
                continue
            seen.add(identifier)
            
            fee = TradeFee(
                symbol=symbol,
                contract=contract,
                fee_value=fee_value,
                notice_title=title,
                notice_date=date_str
            )
            fees.append(fee)
            
        return fees

    async def run(self):
        logger.info(f"Fetching SHFE notice from {self.url}")
        try:
            html = await self.fetch_notice()
            fees = self.parse_notice(html)
            
            for fee in fees:
                logger.success(f"Extracted: {fee.symbol} ({fee.contract}) -> {fee.fee_value}")
                print(fee.model_dump_json(indent=2))
                
        except Exception as e:
            logger.error(f"Failed to crawl SHFE: {e}")

if __name__ == "__main__":
    crawler = SHFECrawler()
    asyncio.run(crawler.run())
