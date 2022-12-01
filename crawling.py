import time
import psycopg2
import re
from selenium import webdriver
from bs4 import BeautifulSoup as bs

conn = psycopg2.connect(host='localhost', user='aiuser', password='user', db='aitestdb', charset='utf8', port=5432)
curs = conn.cursor()

# chrome 드라이버
driver = webdriver.Chrome("c:/chromedriver.exe")
driver.get("")
# 카페로 이동
driver.get("")
driver.find_element_by_xpath("").send_keys("")
time.sleep(35)

driver.get('')  # 스크래핑할 주소

# 게시판 리스트 이동
for i in range(50):
    pg = str(i + 1)
    addr = '' + pg

    driver.get(addr)
    driver.switch_to.frame('cafe_main')

    html = driver.page_source

    soup = bs(html, 'html.parser')

    a_num_list = soup.findAll("div", {"class": ""})
    a_title_list = soup.findAll()
    a_writer_list = soup.findAll("div", {"class": "<empty>"})
    a_regdate_list = soup.findAll()

    total_list = []
    article_link_list = []  # 글 링크

    if i == 0:
        for a, b, c, d in zip(a_num_list, a_title_list[7:], a_writer_list[7:], a_regdate_list[7:]):
            list = []
            list.append(a.text)
            list.append(b.text.strip())
            list.append(c.text)
            list.append(d.text)
            total_list.append(list)
            article_link_list.append()
    else:
        for a, b, c, d in zip(a_num_list, a_writer_list, a_writer_list, a_regdate_list):
            list = []
            list.append(a.text)
            list.append(b.text.strip())
            list.append(c.text)
            list.append(d.text)
            total_list.append(list)
            article_link_list.append()

    # DB 저장
    for x in total_list:
        print("")
        sql = ""

        curs.execute(sql)
        conn.commit()

    # 글 스크랩핑
    for x in total_list:
        adrs = ""
        print(adrs)

        driver.get(adrs)

        time.sleep(2)
        driver.switch_to.frame('cafe_main')

        html = driver.page_source

        soup = bs(html, 'html.parser')

        list = soup.find_all()

        for xx in list:
            cont = ''
            cont += re.sub()

        print(cont)

        sql = ""
        print(sql)

        curs.execute(sql)
        conn.commit()

    # 리스트 변수 초기화
    a_num_list = []
    a_title_list = []
    a_writer_list = []
    a_regdate_list = []

    print("")

    driver.close()
