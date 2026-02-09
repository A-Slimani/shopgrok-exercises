from ..items import ProductItem
import scrapy


class IndustrialSuppliesSpider(scrapy.Spider):
    name = 'industrial_supplies'
    allowed_domains = ['aaindustrial.com.au']
    start_urls = ['https://www.aaindustrial.com.au/']


    def parse(self, response):
        menu_links = response.xpath("//div[@id='nav-left']//li[contains(@class, 'level_3')]/a/@href").getall()
        for link in menu_links:
            yield response.follow(link, self.parse_items)


    def parse_items(self, response):
        items = response.xpath("//li[contains(@class, 'product')]/div[contains(@class, 'layout_group_36')]")
        for item in items:
            product = ProductItem()
            product["product_url"] = item.xpath("./div[@class='name']/a/@href").get()
            product["product_id"] = product["product_url"].split('/')[-1].split('-')[0]
            product["sku_name"] = item.xpath("./div[@class='photo']/a/img/@title").get() 
            product["price_now"] = item.xpath("./div[@class='price-wrapper']/div[@class='price']/a/text()").get()
            product["image_url"] = item.xpath("./div[@class='photo']/a/img/@src").get()

            yield product 


