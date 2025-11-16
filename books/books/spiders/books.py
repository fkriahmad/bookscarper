import scrapy
from books.items import BookItem

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        categories = response.css("ul.nav-list ul li a::attr(href)").getall()
        for cat in categories:
            url = response.urljoin(cat)
            yield scrapy.Request(url, callback=self.parse_category)

    def parse_category(self, response):
        books = response.css("article.product_pod h3 a::attr(href)").getall()
        for book in books:
            url = response.urljoin(book)
            yield scrapy.Request(url, callback=self.parse_book)

        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield scrapy.Request(response.urljoin(next_page), callback=self.parse_category)

    def parse_book(self, response):
        item = BookItem()

        item["title"] = response.css("div.product_main h1::text").get()
        item["price"] = response.css("p.price_color::text").get()
        item["stock"] = response.css("p.instock.availability::text").re_first(r'\d+')
        item["category"] = response.css("ul.breadcrumb li:nth-child(3) a::text").get()
        item["rating"] = response.css("p.star-rating::attr(class)").get().split()[-1]

        yield item
