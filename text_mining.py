import psycopg2
import pandas as pd
import warnings
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter
from matplotlib import font_manager, rc

font_path = "C:/Windows/Fonts/gulim.ttc"
font = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font)

warnings.filterwarnings('ignore')

db = psycopg2.connect(host='localhost', dbname='aitestdb', user='aiuser', password='user', port=5432)
cursor = db.cursor()
query = "select * from writing order by id"
data = pd.read_sql(query, db)

# data = pd.read_csv('./writing.csv')

data = data.drop(['channel', 'writer', 'reg_date', 'likes', 'unlikes', 'link'], axis=1)
data.rename(columns={"ham": "label"}, inplace=True)

import re

compiles = re.compile("[^ ㄱ-ㅣ가-힣]+")

for n in range(0, (data.size - 1)):
    try:
        data.loc[n, 'texts'] = compiles.sub("", data.loc[n, 'texts'])
    except KeyError:
        pass

data['transformed_text'] = data['texts']

data['length'] = data['texts'].apply(len)

data['length'].plot(bins=50, kind='hist')
plt.show()

data.hist(column='length', by='label', bins=50, figsize=(10, 4))
plt.show()

count_Class = pd.value_counts(data["label"], sort=True)
count_Class.plot(kind="pie", autopct='%1.1f%%')
plt.title('Pie Chart')
plt.ylabel(' ')
plt.show()


def sans(label):
    import string

    documents = [i for i in data[data['label'] == label]["texts"]]
    sans_punctuation_documents = []
    for i in documents:
        sans_punctuation_documents.append(i.translate(str.maketrans("", "", string.punctuation)))

    return sans_punctuation_documents


def stopword(preprocessed_documents):
    stop_word = ["거", "좀", "것", "더", "임", "수", "이", "뭐", "왜", "때", "그", "개", "데", "안", "일", "번", "카", "건", "중", "아",
                 "전", "지", "디", "분"]
    preprocessed_documents = [i for i in preprocessed_documents if i not in stop_word]

    return preprocessed_documents


def nlp(label):  # 구현 완료
    sans_punctuation_documents = sans(label)

    from konlpy.tag import Okt

    konlpy = Okt()

    preprocessed_documents = [konlpy.nouns(d) for d in sans_punctuation_documents]
    preprocessed_documents = [r for i in preprocessed_documents for r in i]
    preprocessed_documents = stopword(preprocessed_documents)

    return preprocessed_documents


def komoran_nlp(label):  # 오류 해결해야 됨
    sans_punctuation_documents = sans(label)

    from konlpy.tag import Komoran

    konlpy = Komoran()

    preprocessed_documents = []
    for d in sans_punctuation_documents:
        try:
            preprocessed_documents.append(konlpy.nouns(d))
        except Exception:
            pass

    preprocessed_documents = [r for i in preprocessed_documents for r in i]
    preprocessed_documents = stopword(preprocessed_documents)

    return preprocessed_documents


def kkma_nlp(label):  # 오류가 살짝 나긴 하지만 되긴 됨
    sans_punctuation_documents = sans(label)

    from konlpy.tag import Kkma

    konlpy = Kkma()

    preprocessed_documents = [konlpy.nouns(d) for d in sans_punctuation_documents]
    preprocessed_documents = [r for i in preprocessed_documents for r in i]
    preprocessed_documents = stopword(preprocessed_documents)

    return preprocessed_documents


nlp_result = nlp('ham')
count1 = Counter(nlp_result).most_common(20)
df1 = pd.DataFrame.from_dict(count1)
df1 = df1.rename(columns={0: "words in non-spam", 1: "count"})

spam_nlp_result = nlp('spam')
count2 = Counter(spam_nlp_result).most_common(20)
df2 = pd.DataFrame.from_dict(count2)
df2 = df2.rename(columns={0: "words in spam", 1: "count_"})

df1.plot.bar(legend=False)
y_pos = np.arange(len(df1["words in non-spam"]))
plt.xticks(y_pos, df1["words in non-spam"])
plt.title('Okt로 분석한 햄 게시글에 자주 쓰인 단어들')
plt.xlabel('단어')
plt.ylabel('횟수')
plt.show()

df2.plot.bar(legend=False, color='orange')
y_pos = np.arange(len(df2["words in spam"]))
plt.xticks(y_pos, df2["words in spam"])
plt.title('Okt로 분석한 스팸 게시글에 자주 쓰인 단어들')
plt.xlabel('단어')
plt.ylabel('횟수')
plt.show()

komoran_result = komoran_nlp('ham')
count1 = Counter(komoran_result).most_common(20)
df1 = pd.DataFrame.from_dict(count1)
df1 = df1.rename(columns={0: "words in non-spam", 1: "count"})

spam_komoran_result = komoran_nlp('spam')
count2 = Counter(spam_komoran_result).most_common(20)
df2 = pd.DataFrame.from_dict(count2)
df2 = df2.rename(columns={0: "words in spam", 1: "count_"})

df1.plot.bar(legend=False)
y_pos = np.arange(len(df1["words in non-spam"]))
plt.xticks(y_pos, df1["words in non-spam"])
plt.title('Komoran로 분석한 햄 게시글에 자주 쓰인 단어들')
plt.xlabel('단어')
plt.ylabel('횟수')
plt.show()

df2.plot.bar(legend=False, color='orange')
y_pos = np.arange(len(df2["words in spam"]))
plt.xticks(y_pos, df2["words in spam"])
plt.title('Komoran로 분석한 스팸 게시글에 자주 쓰인 단어들')
plt.xlabel('단어')
plt.ylabel('횟수')
plt.show()

kkma_result = kkma_nlp('ham')
count1 = Counter(kkma_result).most_common(20)
df1 = pd.DataFrame.from_dict(count1)
df1 = df1.rename(columns={0: "words in non-spam", 1: "count"})

spam_kkma_result = kkma_nlp('spam')
count2 = Counter(spam_kkma_result).most_common(20)
df2 = pd.DataFrame.from_dict(count2)
df2 = df2.rename(columns={0: "words in spam", 1: "count_"})

df1.plot.bar(legend=False)
y_pos = np.arange(len(df1["words in non-spam"]))
plt.xticks(y_pos, df1["words in non-spam"])
plt.title('Kkma로 분석한 햄 게시글에 자주 쓰인 단어들')
plt.xlabel('단어')
plt.ylabel('횟수')
plt.show()

df2.plot.bar(legend=False, color='orange')
y_pos = np.arange(len(df2["words in spam"]))
plt.xticks(y_pos, df2["words in spam"])
plt.title('Kkma로 분석한 스팸 게시글에 자주 쓰인 단어들')
plt.xlabel('단어')
plt.ylabel('횟수')
plt.show()

from wordcloud import WordCloud

wc = WordCloud(width=500, height=500, min_font_size=10, background_color='white', font_path = font_path)

spam_wc = wc.generate(' '.join(nlp_result))
plt.figure(figsize=(15, 6))
plt.imshow(spam_wc)
plt.show()

ham_wc = wc.generate(' '.join(spam_nlp_result))
plt.figure(figsize=(15, 6))
plt.imshow(ham_wc)
plt.show()
