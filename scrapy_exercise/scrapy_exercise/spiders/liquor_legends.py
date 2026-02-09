from ..items import StoreItem, ProductItem
import scrapy
import json


class LiquorLegendsSpider(scrapy.Spider):
    name = 'liquor_legends'
    allowed_domains = ['liquorlegends.com.au']


    def __init__(self, products=False, store_id=66, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.store_id = int(store_id)
        self.products = products


    def start_requests(self):
        if self.products:
            yield scrapy.Request(
                url=f'https://rewardsapi.liquorlegends.com.au/api/v1/products/filter-index/{self.store_id}',
                method="POST",
                headers={"Content-Type": "application/json"},
                body=json.dumps({"user_id": 0}),
                callback=self.parse_products
            )
        else:
            yield scrapy.Request(
                url='https://rewardsapi.liquorlegends.com.au/api/v1/venue/geo-json/',
                callback=self.parse_stores
            )


    def parse_stores(self, response):
        stores = json.loads(response.text)['features']

        for store in stores:
            item = StoreItem()
            item['store_name'] = store['properties']['name']
            item['store_id'] = store['id']
            item['store_address'] = store['properties']['address']
            item['store_suburb'] = store['properties']['suburb']
            item['store_postcode'] = store['properties']['postcode']
            item['store_state'] = store['properties']['state']

            yield item
            
    
    def parse_products(self, response):
        json_data = json.loads(response.text)

        current_page = int(json_data['current_page'])
        last_page = int(json_data['last_page'])

        products = json_data['data']

        for product in products:
            item = ProductItem()
            item['product_id'] = product['plu']  
            item['sku_name'] = product['product_name'] 
            item['product_url'] = f"https://liquorlegends.com.au/{product['category_name']}/{product['slug']}"
            item['price_now'] = product['price']
            item['image_url'] = f"https://assets.liquorlegends.com.au/products/hi-res/{product['plu']}.png" 

            yield item

        if current_page <= last_page:
            next_page_no = current_page + 1
            next_page_url = f"https://rewardsapi.liquorlegends.com.au/api/v1/products/filter-index/{self.store_id}?page={next_page_no}"
            yield response.follow(
                url=next_page_url, 
                method="POST",
                headers={"Content-Type": "application/json"},
                body=json.dumps({"user_id": 0}),
                callback=self.parse_products
            )
