
import pandas as pd
from src.matcher import detect_duplicates

# Step 1: Load dataset
print("Loading product listings...")
df = pd.read_csv("data/listings.csv")
print("Total listings:", len(df))

# Step 2: Detect duplicate products
results = detect_duplicates(df)

# Step 3: Display first 20 results
print("\nFirst 20 grouped listings:")
print(results.head(20).to_string(index=False))

# Step 4: Generate organized duplicate review
review = df.merge(results, on="id")

duplicate_groups = review.groupby("group_id").filter(
    lambda group: len(group) > 1
)

duplicate_groups = duplicate_groups.sort_values(
    by=["group_id", "id"]
)

duplicate_groups[
    ["group_id", "id", "brand", "category", "title"]
].to_csv("duplicates_review.csv", index=False)

print("\nDuplicate review saved to duplicates_review.csv")
