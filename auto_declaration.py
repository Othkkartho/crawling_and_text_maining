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

df = data.drop(['channel', 'writer', 'reg_date', 'likes', 'unlikes', 'link'], axis=1)
df.rename(columns={"ham": "label"}, inplace=True)

import re

compiles = re.compile("[^ ㄱ-ㅣ가-힣]+")

for n in range(0, (df.size - 1)):
    try:
        df.loc[n, 'texts'] = compiles.sub("", df.loc[n, 'texts'])
    except KeyError:
        pass
# print(df.head(10), "\n")

df['length'] = df['texts'].apply(len)


# df['length'].plot(bins=50, kind='hist')
# plt.show()
#
# df.hist(column='length', by='label', bins=50, figsize=(10, 4))
# plt.show()
#
# count_Class = pd.value_counts(df["label"], sort=True)
# count_Class.plot(kind="pie", autopct='%1.1f%%')
# plt.title('Pie Chart')
# plt.ylabel(' ')
# plt.show()


def sans(label):
    import string

    documents = [i for i in df[df['label'] == label]["texts"]]
    sans_punctuation_documents = []
    for i in documents:
        sans_punctuation_documents.append(i.translate(str.maketrans("", "", string.punctuation)))
    return sans_punctuation_documents


def nlp(label):     # 구현 완료
    sans_punctuation_documents = sans(label)

    from konlpy.tag import Okt

    konlpy = Okt()

    preprocessed_documents = [konlpy.nouns(d) for d in sans_punctuation_documents]
    # print('nouns \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))
    preprocessed_documents = [r for i in preprocessed_documents for r in i]
    # print('list \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))
    return preprocessed_documents


# def mecab_nlp(label):
#     sans_punctuation_documents = sans(label)
#
#     from konlpy.tag import Mecab
#
#     konlpy = Mecab()
#
#     preprocessed_documents = [konlpy.nouns(d) for d in sans_punctuation_documents]
#     # print('nouns \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))
#     preprocessed_documents = [r for i in preprocessed_documents for r in i]
#     # print('list \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))
#
#     return preprocessed_documents


def komoran_nlp(label):     # 오류 해결해야 됨
    sans_punctuation_documents = sans(label)

    from konlpy.tag import Komoran

    konlpy = Komoran()

    preprocessed_documents = []
    for d in sans_punctuation_documents:
        try:
            preprocessed_documents.append(konlpy.nouns(d))
        except Exception:
            pass

    # preprocessed_documents = [konlpy.nouns(d) for d in sans_punctuation_documents]
    # print('nouns \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))
    preprocessed_documents = [r for i in preprocessed_documents for r in i]
    # print('list \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))

    return preprocessed_documents


def kkma_nlp(label):     # 오류가 살짝 나긴 하지만 되긴 됨
    sans_punctuation_documents = sans(label)

    from konlpy.tag import Kkma

    konlpy = Kkma()

    preprocessed_documents = [konlpy.nouns(d) for d in sans_punctuation_documents]
    # print('nouns \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))
    preprocessed_documents = [r for i in preprocessed_documents for r in i]
    # print('list \n', preprocessed_documents, '\n', shape(preprocessed_documents), '\n', type(preprocessed_documents))
    return preprocessed_documents


result = nlp('ham')
count1 = Counter(result).most_common(20)
df1 = pd.DataFrame.from_dict(count1)
df1 = df1.rename(columns={0: "words in non-spam", 1: "count"})

result = nlp('spam')
count2 = Counter(result).most_common(20)
df2 = pd.DataFrame.from_dict(count2)
df2 = df2.rename(columns={0: "words in spam", 1: "count_"})

df1.plot.bar(legend=False)
y_pos = np.arange(len(df1["words in non-spam"]))
plt.xticks(y_pos, df1["words in non-spam"])
plt.title('More frequent words in non-spam messages')
plt.xlabel('words')
plt.ylabel('number')
plt.show()

df2.plot.bar(legend=False, color='orange')
y_pos = np.arange(len(df2["words in spam"]))
plt.xticks(y_pos, df2["words in spam"])
plt.title('More frequent words in spam messages')
plt.xlabel('words')
plt.ylabel('number')
plt.show()

# df.loc[:, 'label'] = df.label.map({'ham': 0, 'spam': 1})
#
# documents = [i for i in df.loc[:, 'texts']]
#
# frequency_list = []
# import pprint
# from collections import Counter
#
# frequency_list = [Counter(d) for d in preprocessed_documents]
# pprint.pprint(frequency_list)

# from sklearn.feature_extraction.text import CountVectorizer
#
# count_vector = CountVectorizer()
#
# count_vector.fit(documents)
# print(count_vector.get_feature_names_out())
#
# doc_array = count_vector.transform(documents).toarray()
# print(doc_array)
#
# frequency_matrix = pd.DataFrame(doc_array, columns=count_vector.get_feature_names_out())
# print(frequency_matrix)
