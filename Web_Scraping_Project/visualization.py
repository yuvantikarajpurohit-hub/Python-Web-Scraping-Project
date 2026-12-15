
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("cleaned_books_dataset.csv")

# -------------------------------
# GRAPH 1: Book Rating Distribution
# -------------------------------

rating_order = ["One", "Two", "Three", "Four", "Five"]

rating_counts = df["Rating"].value_counts().reindex(
    rating_order, fill_value=0
)

plt.figure(figsize=(9, 5))

rating_counts.plot(kind="bar")

plt.title("Distribution of Book Ratings")
plt.xlabel("Book Rating")
plt.ylabel("Number of Books")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("rating_distribution.png")
plt.show()


# -------------------------------
# GRAPH 2: Book Price Distribution
# -------------------------------


# GRAPH 2: Professional Book Price Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["Price"].dropna(),
    bins=10,
    edgecolor="black",
    alpha=0.8
)

plt.title(
    "Book Price Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Book Price (£)", fontsize=12)
plt.ylabel("Number of Books", fontsize=12)

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig("price_distribution.png", dpi=300)
plt.show()



# -------------------------------
# GRAPH 3: Average Price by Rating
# -------------------------------

df["Rating_Number"] = df["Rating"].map({
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
})

average_price = df.groupby(
    "Rating_Number"
)["Price"].mean()

plt.figure(figsize=(9, 5))

average_price.plot(kind="bar")

plt.title("Average Book Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price (£)")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("average_price_by_rating.png")
plt.show()

print("All visualizations created successfully!")
