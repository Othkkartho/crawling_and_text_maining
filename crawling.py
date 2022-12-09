import psycopg2

from bs4 import BeautifulSoup
from selenium import webdriver

SCHEMA = 'aitestdb'
TABLE = 'writing'


def insert():
    for x in total_list:
        query = "insert into writing (channel,texts,writer,reg_date,likes,unlikes,link,ham) " \
                "values(%s,%s,%s,%s,%s,%s,%s,%s)"
        data = (x[0], x[1], x[2], x[3], int(x[4]), int(x[5]), x[6], x[7])
        cursor.mogrify(query, data)
        cursor.execute(query, data)
        db.commit()
    print("insert ok")
    total_list.clear()


if __name__ == "__main__":
    db = psycopg2.connect(host='localhost', dbname='aitestdb', user='aiuser', password='user', port=5432)
    cursor = db.cursor()

    browser = webdriver.Chrome('C:/chromedriver.exe')


    def move_page(page):
        link = f'https://arca.live/b/holopro/{page}'
        return link


    i = 64000000
    total_list = []

    while True:
        i += 1
        url = move_page(i)
        lists = []

        try:
            browser.get(url)
        except TimeoutError:
            break

        html = browser.page_source
        soup = BeautifulSoup(html, 'html.parser')
        try:
            if soup.select("body > div.root-container > div.content-wrapper.clearfix > article > div > "
                           "div.board-title > div.right > div.head > a.title > span")[0].text == '비활성화':
                pass

            else:
                channel = soup.select("body > div.root-container > div.content-wrapper.clearfix > article > div > "
                                      "div.board-title > div.right > div.head > a.title > span")[0].text
                # print(channel)
                lists.append(channel)

                title = soup.select("body > div.root-container > div.content-wrapper.clearfix > article > div > "
                                    "div.article-wrapper > div.article-head > div.title-row > div")[0].text
                # print(title)

                content = soup.select('div.article-content')[0].text
                # print(content)
                text = title + " " + content
                lists.append(text)
                try:
                    writer = soup.select('body > div.root-container > div.content-wrapper.clearfix > article > div > '
                                         'div.article-wrapper > div.article-head > div.info-row > div.member-info > '
                                         'span > a')[0].text
                    # print(writer)
                    lists.append(writer)
                except IndexError:
                    writer = soup.select('body > div.root-container > div.content-wrapper.clearfix > article > div > '
                                         'div.article-wrapper > div.article-head > div.info-row > div.member-info > '
                                         'span > span')[0].text
                    # print(writer)
                    lists.append(writer)

                reg_date = soup.select('body > div.root-container > div.content-wrapper.clearfix > article > div > '
                                       'div.article-wrapper > div.article-head > div.info-row > div.article-info > '
                                       'span.date > span.body > time')[0].text
                # print(reg_date)
                lists.append(reg_date)

                like = soup.select('#ratingUp')[0].text
                # print(like)
                lists.append(like)

                unlike = soup.select('#ratingDown')[0].text
                # print(unlike)
                lists.append(unlike)

                lists.append(url)
                lists.append("ham")

                total_list.append(lists)

                print("리스트 개수: ", len(total_list))
                if len(total_list) >= 100:
                    insert()
        except IndexError:
            try:
                error = soup.select('body > div.root-container > div.content-wrapper.clearfix > article > div > '
                                    'div.col-sm-12.col-md-8 > div > div > p:nth-child(2)')[0].text
                # print(error)
            except IndexError:
                pass

