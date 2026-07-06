import pandas as pd

# Customer Dataset
data = {
    "CustomerID":[101,102,103,104,105],
    "Subscription":["Yes","No","Yes","No","Yes"],
    "Activity":[15,2,20,1,18],
    "Engagement":[80,20,90,15,85],
    "Churn":["No","Yes","No","Yes","No"]
}

df = pd.DataFrame(data)

print("Customer Dataset")
print(df)

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistics")
print(df.describe())

print("\nChurn Count")
print(df["Churn"].value_counts())

print("\nAverage Activity")
print(df.groupby("Churn")["Activity"].mean())

print("\nAverage Engagement")
print(df.groupby("Churn")["Engagement"].mean())

print("\nCustomers Who Left")
print(df[df["Churn"]=="Yes"])

print("\nRetention Suggestions")

for index,row in df.iterrows():
    if row["Churn"]=="Yes":
        print("Customer",row["CustomerID"],": Offer discounts and increase engagement.")