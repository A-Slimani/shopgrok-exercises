import scrapy

class StoreItem(scrapy.Item):
    store_id = scrapy.Field() 
    store_name = scrapy.Field() 
    store_address = scrapy.Field() 
    store_suburb = scrapy.Field() 
    store_postcode = scrapy.Field() 
    store_state = scrapy.Field() 


class ProductItem(scrapy.Item):
    product_id = scrapy.Field() 
    sku_name = scrapy.Field() 
    image_url = scrapy.Field() 
    price_now = scrapy.Field() 
    product_url = scrapy.Field() 

