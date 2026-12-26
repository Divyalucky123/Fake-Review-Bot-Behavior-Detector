Fake Review & Bot Activity Detector
A lightweight, automated Python data analytics pipeline designed to detect fraudulent product reviews, bot attacks, and artificially inflated ratings on e-commerce platforms using Core Python.
1. Problem Statement
E-commerce platforms often suffer from coordinated bot attacks where multiple fake 5-star reviews are posted from the same IP address or with identical copy-pasted text. This misleads genuine customers by artificially inflating product ratings.
2. Solution Overview
This project ingests raw customer review data from a CSV file, analyzes behavioral patterns (IP frequency and duplicate text), filters out suspicious entries, recalculates the true product rating, and exports a clean dataset ready for business reporting.
3. Tech Stack & Modules Used
Language: Python 3.x (Core Python — zero external dependencies)
csv Module: Used csv.DictReader for structured data ingestion and csv.DictWriter for exporting cleaned records.
collections Module: Used collections.Counter (a dict subclass) for high-speed frequency counting of IP addresses and review texts.
4. Project Structure
    Fake_Review_Detector
    |
    |----reviews_data.csv         # Inputdataset containing raw customer reviews
    |----bot_detector.py          # Core python scriptfor deyection & filtering
    |----clean_genuine_review.csv # Output dataset generated after removing fake reviews
    |----readme.md                # Project doccumentation

5. How It Works (Step-by-Step Logic)
 1. Data Ingestion & Type Casting: Reads reviews_data.csv using csv.DictReader and converts string ratings  into integers (int) for accurate numerical aggregation.
 2. Frequency Analysis: Extracts ip_address and review_text fields and computes their occurrence counts using collections.Counter.
 3. Rule-Based Anomaly Filtering: Flags a review as Fake/Bot if:
  * more than 2 reviews originate from the exact same IP address (ip_counts > 2), OR
  * The exact same review text is repeated more than once (text_counts > 1).
 4. Rating Recalculation: Computes and compares the Inflated Rating (all reviews) against the Genuine Rating (verified reviews only).
 5. Clean Data Export: Writes the verified genuine reviews into clean_genuine_reviews.csv using csv.DictWriter.

6. Sample Output
text
--- Total Reviews: 7 ---

Detected Fake/Bot Reviews: 4
ID: 101 | User: U1 | IP: 192.168.1.10 | Text: Best product ever must buy!
ID: 102 | User: U2 | IP: 192.168.1.10 | Text: Best product ever must buy!
ID: 103 | User: U3 | IP: 192.168.1.10 | Text: Best product ever must buy!
ID: 106 | User: U6 | IP: 192.168.1.10 | Text: Awesome item super fast delivery!

Genuine Rating (After removing fake reviews): 2.33 / 5.0
Inflated Rating (Including fake reviews): 4.00 / 5.0

'clean_genuine_reviews.csv' file saved successfully!


7. How to Run Locally
1.Clone or download this repository to your local machine.
2.Open the folder in VS Code or any terminal.
3.Run the script:
bash
python bot_detector.py


