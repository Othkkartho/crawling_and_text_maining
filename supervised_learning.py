import psycopg2
import pandas as pd

db = psycopg2.connect(host='localhost', dbname='aitestdb', user='aiuser', password='user', port=5432)
cursor = db.cursor()
query = "select * from writing order by id"
data = pd.read_sql(query, db)

data = data.drop(['channel', 'writer', 'reg_date', 'likes', 'unlikes', 'link'], axis=1)
data.rename(columns={"ham": "label"}, inplace=True)

from sklearn.preprocessing import LabelEncoder

encoder = LabelEncoder()
data['label'] = encoder.fit_transform(data['label'])

import re

compiles = re.compile("[^ ㄱ-ㅣ가-힣]+")

for n in range(0, (data.size - 1)):
    try:
        data.loc[n, 'texts'] = compiles.sub("", data.loc[n, 'texts'])
    except KeyError:
        pass

data['transformed_text'] = data['texts']

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

cv = CountVectorizer()
tfidf = TfidfVectorizer(max_features=3000)

X = tfidf.fit_transform(data['transformed_text']).toarray()

y = data['label'].values

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=2)

from sklearn.naive_bayes import GaussianNB, MultinomialNB, BernoulliNB
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

gnb = GaussianNB()
mnb = MultinomialNB()
bnb = BernoulliNB()

gnb.fit(X_train, y_train)
y_pred1 = gnb.predict(X_test)
print('GaussianNB Accuracy score: {}'.format(accuracy_score(y_test, y_pred1)))
print('GaussianNB Precision score: {}'.format(precision_score(y_test, y_pred1)))
print('GaussianNB Recall score: {}'.format(recall_score(y_test, y_pred1)))
print('GaussianNB F1 score: {}'.format(f1_score(y_test, y_pred1)), '\n\n')

mnb.fit(X_train, y_train)
y_pred2 = mnb.predict(X_test)
print('MultinomialNB Accuracy score: {}'.format(accuracy_score(y_test, y_pred2)))
print('MultinomialNB Precision score: {}'.format(precision_score(y_test, y_pred2)))
print('MultinomialNB Recall score: {}'.format(recall_score(y_test, y_pred2)))
print('MultinomialNB F1 score: {}'.format(f1_score(y_test, y_pred2)), '\n\n')

bnb.fit(X_train, y_train)
y_pred3 = bnb.predict(X_test)
print('BernoulliNB Accuracy score: {}'.format(accuracy_score(y_test, y_pred3)))
print('BernoulliNB Precision score: {}'.format(precision_score(y_test, y_pred3)))
print('BernoulliNB Recall score: {}'.format(recall_score(y_test, y_pred3)))
print('BernoulliNB F1 score: {}'.format(f1_score(y_test, y_pred3)))
