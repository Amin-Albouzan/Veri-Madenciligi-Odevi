import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Dataset
df = pd.read_excel("customer_dataset_cleaned.xlsx")   

# 2. Histogram – Age
plt.figure(figsize=(6,4))
plt.hist(df['Age'], bins=15)
plt.title("Age Dağılımı")
plt.xlabel("Age")
plt.ylabel("Count")
plt.savefig("age_hist.png", dpi=300)
plt.close()

# 3. Histogram – MonthlyIncome
plt.figure(figsize=(6,4))
plt.hist(df['MonthlyIncome'], bins=15)
plt.title("Monthly Income Dağılımı")
plt.xlabel("Monthly Income")
plt.ylabel("Count")
plt.savefig("income_hist.png", dpi=300)
plt.close()

# 4. Histogram – TotalSpent
plt.figure(figsize=(6,4))
plt.hist(df['TotalSpent'], bins=15)
plt.title("Total Spent Dağılımı")
plt.xlabel("Total Spent")
plt.ylabel("Count")
plt.savefig("spent_hist.png", dpi=300)
plt.close()

# 5. Pie Chart – Gender
plt.figure(figsize=(5,5))
df['Gender'].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Dağılımı")
plt.ylabel("")
plt.savefig("gender_pie.png", dpi=300)
plt.close()

# 6. Bar Chart – MembershipLevel
plt.figure(figsize=(6,4))
df['MembershipLevel'].value_counts().plot(kind="bar")
plt.title("Membership Level Dağılımı")
plt.xlabel("Level")
plt.ylabel("Count")
plt.savefig("membership_bar.png", dpi=300)
plt.close()
