import matplotlib.pyplot as plt


def plot_oee_metrics(df):
    metrics = ["Availability", "Performance", "Quality", "OEE"]

    for metric in metrics:
        plt.figure(figsize=(8, 5))
        plt.bar(df["Machine"], df[metric])
        plt.title(f"{metric} Comparison Across Machines")
        plt.xlabel("Machine")
        plt.ylabel(f"{metric} (%)")

        plt.ylim(0, 100)

        # Show values on top of bars
        for i, value in enumerate(df[metric]):
            plt.text(i, value + 1, f"{value:.1f}%", ha="center")

        plt.tight_layout()
        plt.savefig(f"../images/{metric.lower()}.png")
        plt.close()

    print("✅ Charts saved in images/ folder")