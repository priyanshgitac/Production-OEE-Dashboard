import pandas as pd

def calculate_oee(df):
    # Operating Time
    df["Operating_Time"] = df["Planned_Time"] - df["Downtime"]

    # Availability
    df["Availability"] = df["Operating_Time"] / df["Planned_Time"]

    # Performance
    df["Performance"] = (
        df["Ideal_Cycle_Time"] * df["Total_Produced"]
    ) / df["Operating_Time"]

    # Quality
    df["Quality"] = (
        df["Good_Produced"] / df["Total_Produced"]
    )

    # Overall Equipment Effectiveness
    df["OEE"] = (
        df["Availability"]
        * df["Performance"]
        * df["Quality"]
    )

    return df