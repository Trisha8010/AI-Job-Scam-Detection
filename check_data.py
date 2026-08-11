import pandas as pd

scam = pd.read_csv("data/scam.csv")
genuine = pd.read_csv("data/genuine.csv")

print("Scam Data:")
print(scam)

print("\nGenuine Data:")
print(genuine)
