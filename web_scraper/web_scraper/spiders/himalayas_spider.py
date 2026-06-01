import scrapy
from scrapy_playwright.page import PageMethod

from web_scraper.adapters.jobs.himalayas import HimalayasJobAdapter


class HimalayasSpider(scrapy.Spider):
    name = "himalayas-jobs"

    async def start(self):
        adapter = HimalayasJobAdapter()
        urls = [adapter.construct_crawl_url()]

        stealth_script = """
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            window.chrome = { runtime: {} };
        """

        for url in urls:
            yield scrapy.Request(
                url=url,
                callback=self.parse,
                meta={
                    "playwright": True,
                    "playwright_page_methods": [
                        # Inject evasion script before the page loads
                        PageMethod("add_init_script", script=stealth_script),
                        # Wait for network idle or a human-like delay
                        PageMethod("wait_for_timeout", 5000),
                        PageMethod(
                            "evaluate", "window.scrollBy(0, window.innerHeight)"
                        ),
                    ],
                },
            )

    def parse(self, response):
        print(self.start_urls, response.css("a.absolute"))
        pass
