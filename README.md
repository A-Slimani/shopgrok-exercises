# ShopGrok Test

## Question 1 - Creating python environment

1. Initialise environment with command `python3 -m venv .venv`
2. Activate environment with command `. .venv/bin/activate`
3. Install required packages with command `pip install -r requirements.txt`

## Question 2 - Crawler for aaindustrial

Output for the crawler can be found in `./scrapy_exercise/industrial_products.csv`

To run the scraper 
1. Activate environment with command `. .venv/bin/activate`
2. Change into `scrapy_exercise` directory with command `cd scrapy_exercise`
3. Run with command `scrapy crawl industrial_supplies`
    - (Optional) Add `-o output_file_name.csv` to store data from the crawler into a csv file

## Question 3 & 4 - Crawler for liquor legends 

Output stores is found here `./scrapy_exercise/liqour_stores.csv`

Output products is found here `./scrapy_exercise/liqour_products.csv`

To run the scraper 
1. Activate environment with command `. .venv/bin/activate`
2. Change into `scrapy_exercise` directory with command `cd scrapy_exercise`
3. To get store data run command `scrapy crawl liqour_legends`
    - (Optional) Add `-o output_file_name.csv` to store data from the crawler into a csv file
4. To get product data run command `scrapy crawl liquour_legends -a products=True`
    - (Optional) Add `-o output_file_name.csv` to store data from the crawler into a csv file
    - (Optional) Add `-a store_id={insert_no_here}` to get data from a specific store

## Question 5 - Regex Solution 

Found in `./scrapy_exercise/regex.py`
