import psycopg2
import pandas as pd
import warnings
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from collections import Counter
from matplotlib import font_manager, rc
from numpy import shape

font_path = "C:/Windows/Fonts/gulim.ttc"
font = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font)

warnings.filterwarnings('ignore')

db = psycopg2.connect(host='localhost', dbname='aitestdb', user='aiuser', password='user', port=5432)
cursor = db.cursor()
query = "select * from writing order by id"
data = pd.read_sql(query, db)

# print(data)

df = data.drop(['channel', 'writer', 'reg_date', 'likes', 'unlikes', 'link'], axis=1)
df.rename(columns={"ham": "label"}, inplace=True)

for n in range(0, (df.size-1)):
    try:
        s = df.loc[n, 'texts']
        s = s.replace('\n', "")
        s = s.replace('🔞', "")
        s = s.replace('🔫', "")
        s = s.replace('🎨', "")
        df.loc[n, 'texts'] = s
    except KeyError:
        pass
# print(df.head(10), "\n")

print(df.label.value_counts())

df['length'] = df['texts'].apply(len)
# print(df.head(5))

# df['length'].plot(bins=50, kind='hist')
# plt.show()

# df.hist(column='length', by='ham', bins=50, figsize=(10, 4))
# plt.show()

# count_Class = pd.value_counts(df["label"], sort=True)
# count_Class.plot(kind="bar", color=["blue", "orange"])
# plt.title('Bar chart')
# plt.show()
#
# count_Class.plot(kind="pie", autopct='%1.1f%%')
# plt.title('Pie Chart')
# plt.ylabel(' ')
# plt.show()

count1 = Counter(" ".join(df[df['label'] == 'ham']["texts"]).split()).most_common(20)
df1 = pd.DataFrame.from_dict(count1)
df1 = df1.rename(columns={0: "words in non-spam", 1: "count"})
count2 = Counter(" ".join(df[df['label'] == 'spam']["texts"]).split()).most_common(20)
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

df.loc[:, 'label'] = df.label.map({'ham': 0, 'spam': 1})
print(df.shape)
print(df.head())

documents = [i for i in df.loc[:, 'texts']]
print(documents)

import string

sans_punctuation_documents = []
for i in documents:
    sans_punctuation_documents.append(i.translate(str.maketrans("", "", string.punctuation)))

print(sans_punctuation_documents)

from konlpy.tag import Okt

okt = Okt()

preprocessed_documents = [[okt.morphs(d)] for d in sans_punctuation_documents]
preprocessed_documents = np.squeeze(preprocessed_documents)
print(preprocessed_documents)

frequency_list = []
import pprint
from collections import Counter

frequency_list = [Counter(d) for d in preprocessed_documents]
pprint.pprint(frequency_list)

from sklearn.feature_extraction.text import CountVectorizer

count_vector = CountVectorizer()

count_vector.fit(documents)
print(count_vector.get_feature_names_out())

doc_array = count_vector.transform(documents).toarray()
print(doc_array)

frequency_matrix = pd.DataFrame(doc_array, columns=count_vector.get_feature_names_out())
print(frequency_matrix)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(df['texts'], df['label'], test_size=0.20, random_state=1)

from sklearn.feature_extraction.text import CountVectorizer

count_vector = CountVectorizer()

training_data = count_vector.fit_transform(X_train)

testing_data = count_vector.transform(X_test)

from sklearn.naive_bayes import MultinomialNB

naive_bayes = MultinomialNB()
naive_bayes.fit(training_data, y_train)

predictions = naive_bayes.predict(testing_data)
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
print('Accuracy score: {}'.format(accuracy_score(y_test, predictions)))
print('Precision score: {}'.format(precision_score(y_test, predictions)))
print('Recall score: {}'.format(recall_score(y_test, predictions)))
print('F1 score: {}'.format(f1_score(y_test, predictions)))
