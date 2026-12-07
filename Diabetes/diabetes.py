import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn import svm
from sklearn.metrics import accuracy_score

#DATA Collection
df = pd.read_csv('C:\\Users\\Haresh Prasad\\Desktop\\projects\\New folder\\diabetes.csv')

#printing the 5 rows of dataset
df.head()

#number of rows and columns in the dataset
df.shape

#getting the statistical measures of the data
df.describe()

df['Outcome'].value_counts()
#0-> non-diabetic
#1-> diabetic

df.groupby('Outcome').mean()

#seperating the data and labels
x = df.drop(columns='Outcome')
y = df['Outcome']

print(x)
print(y)

#data standardization
scaler = StandardScaler()
scaler.fit(x)
standardized_data = scaler.transform(x)
print(standardized_data)

x = standardized_data
y = df['Outcome']

print(x)
print(y)

#train and test split
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,stratify = y, random_state=2)
print(x.shape, x_train.shape, x_test.shape)

#training the model
classifier = svm.SVC(kernel='linear')
classifier.fit(x_train, y_train)

#evaluating the model
#accuracy score on training data
x_train_prediction = classifier.predict(x_train)
training_data_accuracy = accuracy_score(y_train, x_train_prediction)
print('Accuracy score of training data : ',training_data_accuracy)

#accuracy score on test data
x_test_prediction = classifier.predict(x_test)
test_data_accuracy = accuracy_score(y_test, x_test_prediction)
print('Accuracy score of test data : ',test_data_accuracy)

#making a predictive system
input = (1,115,70,30,96,34.6,0.529,32)
input_np = np.asarray(input)
input_reshaped = input_np.reshape(1,-1)

#standardize the input data
std_data = scaler.transform(input_reshaped)
print(std_data)
prediction = classifier.predict(std_data)
print(prediction)
if(prediction[0]==1):
    print("The person is diabetic")
else:
    print("The person is not diabetic")