import psycopg2

from bs4 import BeautifulSoup
from selenium import webdriver


class Databases:
    def __init__(self):
        self.db = psycopg2.connect(host='localhost', dbname='testdb', user='postgres', password='password', port=5432)
        self.cursor = self.db.cursor()

    def __del__(self):
        self.db.close()
        self.cursor.close()

    def execute(self, query, args=None):
        if args is None:
            args = {}
        self.cursor.execute(query, args)
        row = self.cursor.fetchall()
        return row

    def commit(self):
        self.cursor.commit()


class CRUD(Databases):
    def insertDB(self, schema, table, colum, data):
        sql = "insert into {schema}.{table}({colum}) values ('{data}');".format(schema=schema, table=table, colum=colum,
                                                                                data=data)
        try:
            self.cursor.execute(sql)
            self.db.commit()
        except Exception as e:
            print("insert DB err ", e)

    def readDB(self, schema, table, colum):
        sql = " SELECT {colum} from {schema}.{table}".format(colum=colum, schema=schema, table=table)
        try:
            self.cursor.execute(sql)
            result = self.cursor.fetchall()
        except Exception as e:
            result = (" read DB err", e)

        return result


browser = webdriver.Chrome('C:/chromedriver.exe')

if __name__ == "__main__":
    def move_page(page):
        url = f'https://arca.live/b/holopro/{page}'
        return url


    i = 0

    while True:
        i += 1
        url = move_page(i)

        browser.get(url)

        html = browser.page_source
        soup = BeautifulSoup(html, 'html.parser')
        try:
            if soup.select("body > div.root-container > div.content-wrapper.clearfix > article > div > "
                           "div.board-title > div.right > div.head > a.title > span")[0].text == '비활성화':
                pass

            else:
                channel = soup.select("body > div.root-container > div.content-wrapper.clearfix > article > div > "
                                      "div.board-title > div.right > div.head > a.title > span")[0].text
                print(channel)

                title = soup.select("body > div.root-container > div.content-wrapper.clearfix > article > div > "
                                    "div.article-wrapper > div.article-head > div.title-row > div")[0].text
                print(title)

                content = soup.select('div.article-content')[0].text
                print(content)

                like = soup.select('#ratingUp')[0].text
                print(like)

                unlike = soup.select('#ratingDown')[0].text
                print(unlike)
        except IndexError:
            error = soup.select('body > div.root-container > div.content-wrapper.clearfix > article > div > '
                                'div.col-sm-12.col-md-8 > div > div > p:nth-child(2)')[0].text
            print(error)

            if i > 660000 and error == '존재하지 않는 글입니다.':
                break

    browser.close()
