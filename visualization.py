import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Load Analysis Results

state_df = pd.read_csv(BASE_DIR / "state_analysis.csv")
repeat_df = pd.read_csv(BASE_DIR / "repeat_analysis.csv")
segment_df = pd.read_csv(BASE_DIR / "segment_analysis.csv")
zip_df = pd.read_csv(BASE_DIR / "zip_analysis.csv")

# 1. Top 10 States

top_states = state_df.head(10)

sns.barplot(
    data=top_states,
    x="customers",
    y="state_name"
)

plt.title("Top 10 States by Customer Count")
plt.xlabel("Number of Customers")
plt.ylabel("State")

plt.tight_layout()
plt.show()

# 2. Top States by Repeat Rate

top_repeat = repeat_df.sort_values(
    "repeat_rate_percent",
    ascending=False
).head(10)

sns.barplot(
    data=top_repeat,
    x="repeat_rate_percent",
    y="state_name"
)

plt.title("Top States by Repeat Customer Rate")
plt.xlabel("Repeat Customer Rate (%)")
plt.ylabel("State")

plt.tight_layout()
plt.show()

# 3. Customer Order Frequency

sns.barplot(
    data=segment_df,
    x="customer_segment",
    y="customers"
)

plt.title("Customer Order Frequency")
plt.xlabel("Order Frequency")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()

# 4. Top Zip Code Areas

top_zip = zip_df.head(10)

sns.barplot(
    data=top_zip,
    x="customer_records",
    y="customer_zip_code_prefix"
)

plt.title("Top Customer Zip Code Areas")
plt.xlabel("Customer Records")
plt.ylabel("Zip Code")

plt.tight_layout()
plt.show()