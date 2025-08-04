import pandas as pd

# Load dataset
df = pd.read_csv('noshow_cleaned.csv')


print("Shape:", df.shape)
print(df.head())
print(df.info())
print(df.isnull().sum())


df = df.drop_duplicates()
print(" Duplicates removed. New shape:", df.shape)

df.columns = [col.strip().lower().replace("-", "_").replace(" ", "_") for col in df.columns]
print(" Column names cleaned:", df.columns.tolist())

df['scheduledday'] = pd.to_datetime(df['scheduledday'])
df['appointmentday'] = pd.to_datetime(df['appointmentday'])
print(" Date columns converted.")


df['gender'] = df['gender'].str.strip().str.upper()
print(" Gender column standardized.")


df.columns = [col.strip().lower().replace("-", "_").replace(" ", "_") for col in df.columns]
print("Step 2: Column names cleaned:", df.columns.tolist())

print("Before mapping, unique values in no_show:", df['no_show'].unique())
df['no_show'] = df['no_show'].map({'Yes': True, 'No': False})
print("After mapping, unique values in no_show:", df['no_show'].unique())




print(" No_show column converted to boolean.")

df['sms_received'] = df['sms_received'].astype(int)

df = df[df['age'] >= 0]
print(" Negative ages removed. Final shape:", df.shape)

df.to_csv("noshow_cleaned.csv", index=False)
print(" Cleaned data saved to 'noshow_cleaned.csv'")


print("Original Shape:", df.shape)
print("Final shape:", df.shape)
