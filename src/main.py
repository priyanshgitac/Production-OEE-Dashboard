import pandas as pd
from oee import calculate_oee
from visualization import plot_oee_metrics

# Read production data
df = pd.read_csv("../data/production_data.csv")

# Calculate OEE
df = calculate_oee(df)

# Convert to %
for col in ["Availability", "Performance", "Quality", "OEE"]:
    df[col] = (df[col] * 100).round(2)

print("\n========== Production Line OEE Report ==========\n")

print(df[[
    "Machine",
    "Availability",
    "Performance",
    "Quality",
    "OEE"
]])

# ------------------------
# Manufacturing Insights
# ------------------------

best_machine = df.loc[df["OEE"].idxmax()]
worst_machine = df.loc[df["OEE"].idxmin()]
average_oee = round(df["OEE"].mean(), 2)

print("\n--------------------------------------")

print(f"🏆 Best Performing Machine : {best_machine['Machine']} ({best_machine['OEE']}%)")
print(f"⚠️ Worst Performing Machine : {worst_machine['Machine']} ({worst_machine['OEE']}%)")
print(f"📊 Average Plant OEE       : {average_oee}%")

if average_oee >= 85:
    status = "Excellent 🟢"
elif average_oee >= 60:
    status = "Good 🟡"
else:
    status = "Needs Improvement 🔴"

print(f"🏭 Plant Performance       : {status}")

print("--------------------------------------")

# Save report
df.to_csv("../data/oee_report.csv", index=False)

plot_oee_metrics(df)

print("\n✅ Report saved successfully!")