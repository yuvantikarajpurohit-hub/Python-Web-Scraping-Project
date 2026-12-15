
import pandas as pd

# Load scraped dataset
df = pd.read_csv("books_dataset.csv")

# Display first five records
print(df.head())

# Dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Convert prices into numeric values

# Convert prices into numeric values
df["Price"] = pd.to_numeric(
    df["Price"].astype(str).str.replace(
        r"[^0-9.]",
        "",
        regex=True
    ),
    errors="coerce"
)


# Convert ratings into numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating_Number"] = df["Rating"].map(rating_map)

# Calculate statistics
print("Average Price:", df["Price"].mean())
print("Highest Price:", df["Price"].max())
print("Lowest Price:", df["Price"].min())
print("Average Rating:", df["Rating_Number"].mean())

# Most expensive books
print(
    df.nlargest(5, "Price")[
        ["Title", "Price"]
    ]
)

# Rating distribution
print(df["Rating"].value_counts())

# Save cleaned dataset
df.to_csv("cleaned_books_dataset.csv", index=False)

print("Analysis completed!")
