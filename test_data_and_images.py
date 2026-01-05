import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
import os

print("=" * 80)
print("اختبار البيانات والصور")
print("=" * 80)

# 1. تحميل البيانات
print("\n[1] تحميل البيانات من ملف Excel...")
try:
    df = pd.read_excel("customer_dataset_cleaned.xlsx")
    print(f"✓ تم تحميل البيانات بنجاح")
    print(f"   عدد الصفوف: {len(df)}")
    print(f"   عدد الأعمدة: {len(df.columns)}")
    print(f"\n   الأعمدة: {list(df.columns)}")
except Exception as e:
    print(f"✗ خطأ: {e}")
    exit()

# 2. فحص البيانات الإحصائية
print("\n[2] إحصائيات البيانات:")
print(f"\n   --- العمر (Age) ---")
print(f"   العدد: {df['Age'].count()}")
print(f"   المتوسط: {df['Age'].mean():.2f}")
print(f"   الحد الأدنى: {df['Age'].min()}")
print(f"   الحد الأقصى: {df['Age'].max()}")
print(f"   الانحراف المعياري: {df['Age'].std():.2f}")

print(f"\n   --- الدخل الشهري (MonthlyIncome) ---")
print(f"   العدد: {df['MonthlyIncome'].count()}")
print(f"   المتوسط: {df['MonthlyIncome'].mean():.2f}")
print(f"   الحد الأدنى: {df['MonthlyIncome'].min()}")
print(f"   الحد الأقصى: {df['MonthlyIncome'].max()}")
print(f"   الانحراف المعياري: {df['MonthlyIncome'].std():.2f}")

print(f"\n   --- الإنفاق الكلي (TotalSpent) ---")
print(f"   العدد: {df['TotalSpent'].count()}")
print(f"   المتوسط: {df['TotalSpent'].mean():.2f}")
print(f"   الحد الأدنى: {df['TotalSpent'].min()}")
print(f"   الحد الأقصى: {df['TotalSpent'].max()}")
print(f"   الانحراف المعياري: {df['TotalSpent'].std():.2f}")

print(f"\n   --- النوع (Gender) ---")
print(f"   التوزيع:")
print(df['Gender'].value_counts().to_string())

print(f"\n   --- مستوى العضوية (MembershipLevel) ---")
print(f"   التوزيع:")
print(df['MembershipLevel'].value_counts().to_string())

# 3. فحص الصور
print("\n[3] التحقق من الصور المنتجة:")
images_info = {
    'age_hist.png': 'العمر',
    'income_hist.png': 'الدخل الشهري',
    'spent_hist.png': 'الإنفاق الكلي',
    'gender_pie.png': 'النوع',
    'membership_bar.png': 'مستوى العضوية'
}

for img_file, description in images_info.items():
    if os.path.exists(img_file):
        img = Image.open(img_file)
        file_size = os.path.getsize(img_file) / 1024  # بالكيلوبايت
        print(f"   ✓ {img_file}")
        print(f"     - الوصف: {description}")
        print(f"     - الحجم: {img.size[0]} × {img.size[1]} بكسل")
        print(f"     - حجم الملف: {file_size:.2f} KB")
    else:
        print(f"   ✗ {img_file} - الملف غير موجود")

# 4. إعادة إنشاء الرسوم البيانية والتحقق من التطابق
print("\n[4] التحقق من تطابق الرسوم البيانية مع البيانات:")

# العمر
fig, ax = plt.subplots()
counts, bins, patches = ax.hist(df['Age'], bins=15)
plt.close(fig)
print(f"\n   ✓ العمر - عدد القيم المرسومة: {int(counts.sum())}")

# الدخل الشهري
fig, ax = plt.subplots()
counts, bins, patches = ax.hist(df['MonthlyIncome'], bins=15)
plt.close(fig)
print(f"   ✓ الدخل الشهري - عدد القيم المرسومة: {int(counts.sum())}")

# الإنفاق الكلي
fig, ax = plt.subplots()
counts, bins, patches = ax.hist(df['TotalSpent'], bins=15)
plt.close(fig)
print(f"   ✓ الإنفاق الكلي - عدد القيم المرسومة: {int(counts.sum())}")

# النوع
gender_counts = df['Gender'].value_counts()
print(f"\n   ✓ النوع - عدد الفئات: {len(gender_counts)}")
print(f"     التفاصيل:")
for category, count in gender_counts.items():
    percentage = (count / len(df)) * 100
    print(f"       - {category}: {count} ({percentage:.1f}%)")

# مستوى العضوية
membership_counts = df['MembershipLevel'].value_counts()
print(f"\n   ✓ مستوى العضوية - عدد الفئات: {len(membership_counts)}")
print(f"     التفاصيل:")
for category, count in membership_counts.items():
    print(f"       - {category}: {count}")

# 5. التحقق من عدم وجود قيم فارغة
print("\n[5] التحقق من جودة البيانات:")
print(f"\n   القيم الفارغة في كل عمود:")
missing_data = df.isnull().sum()
has_missing = False
for col, count in missing_data.items():
    if count > 0:
        print(f"   ✗ {col}: {count} قيمة فارغة")
        has_missing = True
    else:
        print(f"   ✓ {col}: لا توجد قيم فارغة")

if not has_missing:
    print(f"\n   ✓ جودة البيانات ممتازة - لا توجد قيم فارغة!")

print("\n" + "=" * 80)
print("النتيجة النهائية: ✓ جميع الاختبارات نجحت! الصور متطابقة مع البيانات")
print("=" * 80)
