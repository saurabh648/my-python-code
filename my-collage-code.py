pract1
import pandas as pd
df = pd.read_csv('dataset.csv')
print(df)
print("First 5 rows:\n", df.head())
print("\nDatatypes:\n", df.dtypes)
print("\nMissing values:\n", df.isnull().sum())
df = df.drop_duplicates()
print("\nShape after removing duplicates:", df.shape)

pract2
import pandas as pd
df = pd.read_csv('dataset.csv')
df['Age_in_Months'] = df['Age'] * 12
df.rename(columns={'Name': 'Full_Name', 'Country': 'Nationality'}, inplace=True)
df['Age'] = df['Age'].astype(float)
df.drop(columns=['Id'], inplace=True)
print("Updated DataFrame:\n", df.head())

pract3
import numpy as np
arr = np.random.randint(1, 1001, size=1000)
print("Mean:", arr.mean())
print("Variance:", arr.var())
print("Std Dev:", arr.std())
print("Min:", arr.min())
print("Max:", arr.max())

pract4
import pandas as pd
df = pd.read_csv('dataset.csv')
summary = df.groupby('Country')['Age'].agg(['count', 'mean', 'std'])
print("Summary statistics grouped by Country:\n", summary)

pract5
Code:
import pandas as pd
df = pd.read_csv('salesdata.csv')
threshold = 5000
print("Filtered using .loc[]:\n", df.loc[(df['Sales'] > threshold) & (df['Region'] == "North")])
print("\nFiltered using .query():\n", df.query('Sales > @threshold and Region == "North"'))

pract6
import numpy as np
A = np.random.randint(1, 11, size=(3, 3))
B = np.random.randint(1, 11, size=(3, 3))
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("\nAddition (A+B):\n", A + B)
print("\nSubtraction (A-B):\n", A - B)
print("\nMultiplication (A dot B):\n", np.dot(A, B))
print("\nElement-wise Division (A/B):\n", A / B)
print("\nDeterminant of A:", np.linalg.det(A))
try:
print("\nInverse of A:\n", np.linalg.inv(A))
except np.linalg.LinAlgError:
print("Matrix A is singular and cannot be inverted.")

pract7
import pandas as pd
customers = pd.DataFrame({
'customer_id': [1, 2, 3, 4],
'name': ['Roshan', 'Virat', 'Dhoni', 'Rahul'],
'city': ['New York', 'Los Angeles', 'Chicago', 'Houston']
})
orders = pd.DataFrame({
'order_id': [101, 102, 103, 104],
'customer_id': [2, 4, 5, 6],
'product': ['Laptop', 'Tablet', 'SmartPhone', 'Camera']
})
print("Customers:\n", customers)
print("\nOrders:\n", orders)
for how in ['inner', 'outer', 'left', 'right']:
print(f"\n{how.capitalize()} Join:\n", pd.merge(customers, orders, on='customer_id', how=how))

pract8
import pandas as pd
data = {
'date': ['2025-01-05','2025-02-06','2025-03-15','2025-04-25',
'2025-01-30','2025-02-18','2025-04-20','2025-03-02'],
'sales': [250, 300, 400, 500, 800, 230, 380, 200]
}
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['weekday'] = df['date'].dt.day_name()
print("Data with DateTime features:\n", df)
monthly = df.groupby(df['date'].dt.to_period('M'))['sales'].sum().reset_index()
monthly['date'] = monthly['date'].dt.to_timestamp()
print("\nMonthly Sales:\n", monthly)

pract9
import numpy as np
arr = np.random.randint(1, 1001, size=100)
filtered = arr[(arr > 500) & (arr < 800)]
print("Original Array:\n", arr)
print("\nFiltered Values (500 < x < 800):\n", filtered)
print("\nMean of Filtered Values:", filtered.mean())

pract10
import pandas as pd
data = {
'Region': ['North','South','East','West','North','South','East','West'],
'Product': ['Laptop','Laptop','Laptop','Laptop','Phone','Phone','Phone','Phone'],
'Sales': [1200, 1000, 900, 1100, 1500, 1300, 1250, 1400]
}
df = pd.DataFrame(data)
print("Original DataFrame:\n", df)
pivot = pd.pivot_table(df, values='Sales', index='Product', columns='Region', aggfunc='sum')
print("\nPivot Table (Product-wise Sales by Region):\n", pivot)
