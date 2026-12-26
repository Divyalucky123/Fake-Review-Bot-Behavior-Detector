import csv
from collections import Counter

# 1. Read the CSV file using Python's built-in csv module
reviews = []
with open('reviews_data.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        row['rating'] = int(row['rating'])
        reviews.append(row)

print(f"--- Total Reviews: {len(reviews)} ---")

# 2. Count occurrences of each IP address and Review Text
ip_counts = Counter(r['ip_address'] for r in reviews)
text_counts = Counter(r['review_text'] for r in reviews)

# 3. Separate Fake/Bot reviews and Genuine reviews
fake_reviews = []
genuine_reviews = []

for r in reviews:
    if ip_counts[r['ip_address']] > 2 or text_counts[r['review_text']] > 1:
        fake_reviews.append(r)
    else:
        genuine_reviews.append(r)

# 4. Calculate ratings and print results
print(f"\nDetected Fake/Bot Reviews: {len(fake_reviews)}")
for f in fake_reviews:
    print(f"ID: {f['review_id']} | User: {f['user_id']} | IP: {f['ip_address']} | Text: {f['review_text']}")

total_avg = sum(r['rating'] for r in reviews) / len(reviews)
genuine_avg = sum(r['rating'] for r in genuine_reviews) / len(genuine_reviews)

print(f"\nGenuine Rating (After removing fake reviews): {genuine_avg:.2f} / 5.0")
print(f"Inflated Rating (Including fake reviews): {total_avg:.2f} / 5.0")

# 5. Save cleaned genuine reviews to a new CSV file
with open('clean_genuine_reviews.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=reviews[0].keys())
    writer.writeheader()
    writer.writerows(genuine_reviews)

print("\n'clean_genuine_reviews.csv' file saved successfully!")



