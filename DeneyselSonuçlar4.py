# run_clustering.py
import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.decomposition import PCA

# ---------- 1. Load data ----------
df = pd.read_excel("customer_dataset_cleaned.xlsx")   
# ---------- 2. Quick cleaning ----------
# Example minimal cleaning - عدّل بحسب بياناتك
df = df.copy()
# Convert PurchaseDate to datetime
df['PurchaseDate'] = pd.to_datetime(df['PurchaseDate'], errors='coerce')

# ---------- 3. RFM features (örnek) ----------
# Recency: gün olarak (en son tarihten fark)
max_date = df['PurchaseDate'].max()
recency_df = df.groupby('CustomerID').agg({
    'PurchaseDate': lambda x: (max_date - x.max()).days,
    'CustomerID': 'count',
    'TotalSpent': 'sum'
}).rename(columns={'PurchaseDate': 'Recency', 'CustomerID': 'Frequency', 'TotalSpent': 'Monetary'}).reset_index()

# Merge with customer-level static attributes (take first occurrence)
cust_static = df.groupby('CustomerID').first().reset_index()[['CustomerID','Age','Gender','City','MonthlyIncome','MembershipLevel','IsReturningCustomer']]
data = recency_df.merge(cust_static, on='CustomerID', how='left')

# ---------- 4. Handle missing / encoding ----------
# Simple impute numeric
for col in ['Age','MonthlyIncome','Monetary','Recency','Frequency']:
    data[col] = data[col].fillna(data[col].median())

# Encode categorical
# MembershipLevel ordinal example
if 'MembershipLevel' in data.columns:
    le = LabelEncoder()
    data['MembershipLevel_enc'] = le.fit_transform(data['MembershipLevel'].astype(str))
else:
    data['MembershipLevel_enc'] = 0

# Gender one-hot
if 'Gender' in data.columns:
    gender_dummies = pd.get_dummies(data['Gender'], prefix='Gender', drop_first=True)
    data = pd.concat([data, gender_dummies], axis=1)

# IsReturningCustomer ensure numeric
data['IsReturningCustomer'] = (data['IsReturningCustomer'] == 'Yes').astype(int)

# ---------- 5. Features selection ----------
features = ['Age','MonthlyIncome','Monetary','Recency','Frequency','IsReturningCustomer','MembershipLevel_enc']
# add gender dummies if exist
for c in data.columns:
    if c.startswith('Gender_'):
        features.append(c)

X = data[features].copy()

# ---------- 6. Scaling ----------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ---------- 7. Elbow method ----------
sse = []
K_range = range(1,11)
for k in K_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    sse.append(km.inertia_)

plt.figure(figsize=(6,4))
plt.plot(list(K_range), sse, marker='o')
plt.xlabel("k")
plt.ylabel("SSE")
plt.title("Elbow Method for optimal k")
plt.tight_layout()
plt.savefig("elbow.png", dpi=300)
plt.close()

# ---------- 8. Choose k (user decision) ----------
# Burada örnek olarak k=4'ü seçiyoruz. elbow.png dosyasını inceledikten sonra seçtiğiniz k değeriyle değiştirin.
k_chosen = 4
kmeans = KMeans(n_clusters=k_chosen, random_state=42, n_init=10)
data['kmeans_label'] = kmeans.fit_predict(X_scaled)
data['kmeans_distance_to_center'] = np.min(kmeans.transform(X_scaled), axis=1)
kmeans_sse = kmeans.inertia_
kmeans_sil = silhouette_score(X_scaled, data['kmeans_label'])

# PCA 2D projection for plotting
pca = PCA(n_components=2, random_state=42)
proj = pca.fit_transform(X_scaled)

plt.figure(figsize=(6,5))
for lbl in sorted(data['kmeans_label'].unique()):
    mask = data['kmeans_label']==lbl
    plt.scatter(proj[mask,0], proj[mask,1], label=f"Cluster {lbl}", s=20)
plt.title(f"K-Means clusters (k={k_chosen})")
plt.legend()
plt.tight_layout()
plt.savefig("kmeans_clusters.png", dpi=300)
plt.close()

# ---------- 9. Hierarchical clustering + dendrogram ----------
Z = linkage(X_scaled, method='ward')
plt.figure(figsize=(8,6))
dendrogram(Z, truncate_mode='level', p=5)
plt.title("Dendrogram (Ward linkage)")
plt.tight_layout()
plt.savefig("dendrogram.png", dpi=300)
plt.close()

# Choose n_clusters from dendrogram (example: 3)
hier_k = 3
agg = AgglomerativeClustering(n_clusters=hier_k, linkage='ward')
data['hier_label'] = agg.fit_predict(X_scaled)
hier_sil = silhouette_score(X_scaled, data['hier_label'])

plt.figure(figsize=(6,5))
for lbl in sorted(data['hier_label'].unique()):
    mask = data['hier_label']==lbl
    plt.scatter(proj[mask,0], proj[mask,1], label=f"Cluster {lbl}", s=20)
plt.title(f"Hierarchical clusters (k={hier_k})")
plt.legend()
plt.tight_layout()
plt.savefig("hier_clusters.png", dpi=300)
plt.close()

# ---------- 10. Küme profilleri ----------
def cluster_profile(df_in, label_col):
    cols_num = ['Age','MonthlyIncome','Monetary','Recency','Frequency']
    prof = df_in.groupby(label_col)[cols_num].mean().round(2)
    prof['size'] = df_in.groupby(label_col).size()
    # Example: percent returning
    prof['%Returning'] = (df_in.groupby(label_col)['IsReturningCustomer'].mean()*100).round(1)
    return prof.reset_index()

k_profiles = cluster_profile(data, 'kmeans_label')
h_profiles = cluster_profile(data, 'hier_label')

k_profiles.to_csv("kmeans_cluster_profiles.csv", index=False)
h_profiles.to_csv("hier_cluster_profiles.csv", index=False)

# Also save a combined table
data.to_csv("data_with_labels.csv", index=False)

# Print summary to console
print("KMeans: k=", k_chosen, "SSE=", kmeans_sse, "Silhouette=", round(kmeans_sil,3))
print("Hierarchical: k=", hier_k, "Silhouette=", round(hier_sil,3))
print("Cluster sizes (KMeans):")
print(data['kmeans_label'].value_counts().sort_index())
print("Cluster sizes (Hier):")
print(data['hier_label'].value_counts().sort_index())

# End
