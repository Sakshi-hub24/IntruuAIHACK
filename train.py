import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pickle  
from geopy.distance import geodesic
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error    

#Load the datase
df = pd.read_csv("Dataset.csv")

#Data Cleaning and Preprocessing
print(df.head())
df.info()
df.isnull().sum()

# Handle missing values (if any)
df = df.dropna() 

# Feature Engineering : Distance Calculation
def calculate_distance(row):
    pickup = (row['Restaurant_latitude'], row['Restaurant_longitude'])
    dropoff = (row['Delivery_location_latitude'], row['Delivery_location_longitude'])
    return geodesic(pickup, dropoff).km

df['distance_km'] = df.apply(calculate_distance, axis=1)
print("Distance column added successfully!")
print(df[['distance_km']].head())


#Exploratory Data Analysis

df.describe()

# Distribution of Delivery Time
plt.figure()
sns.histplot(df['Delivery Time_taken(min)'], kde=True)
plt.title("Distribution of Delivery Time")
plt.xlabel("Delivery Time (minutes)")
plt.show()

# Distance vs Delivery Time
plt.figure()
sns.scatterplot(x='distance_km', y='Delivery Time_taken(min)', data=df)
plt.title("Distance vs Delivery Time")
plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time")
plt.show()

#Rating vs Delivery Time
rating_avg = df.groupby('Delivery_person_Ratings')['Delivery Time_taken(min)'].mean()

plt.figure()
rating_avg.plot(kind='line', marker='o')
plt.title("Average Delivery Time vs Ratings")
plt.xlabel("Delivery Partner Rating")
plt.ylabel("Avg Delivery Time")
plt.show()

#type of order vs delivery time
plt.figure()
sns.boxplot(x='Type_of_order', y='Delivery Time_taken(min)', data=df)
plt.title("Type of Order vs Delivery Time")
plt.xlabel("Type of Order")
plt.ylabel("Delivery Time (minutes)")
plt.show()



# Vehicle Type Count
plt.figure()
sns.countplot(x='Type_of_vehicle', data=df)
plt.title("Vehicle Type Distribution")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(10, 6))
numeric_df = df.select_dtypes(include=np.number)
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

df = pd.get_dummies(df, columns=['Type_of_order', 'Type_of_vehicle'], drop_first=True)

# Drop unnecessary IDs
df = df.drop(['ID', 'Delivery_person_ID'], axis=1)


# Split Features & Target
X = df.drop("Delivery Time_taken(min)", axis=1)
y = df["Delivery Time_taken(min)"]

# Save feature columns for app
feature_columns = X.columns
pickle.dump(feature_columns, open("features.pkl", "wb"))


# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

#Train Model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)


# Evaluate Model

pred = model.predict(X_test)
mae = mean_absolute_error(y_test, pred)
rmse = np.sqrt(mean_squared_error(y_test, pred))

print("\n📊 Model Evaluation:")
print("MAE:", mae)
print("RMSE:", rmse)


# Save Model
pickle.dump(model, open("model.pkl", "wb"))
print("\n✅ Model trained and saved as model.pkl")


