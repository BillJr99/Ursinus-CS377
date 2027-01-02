#!/usr/bin/env python3
"""A worked profiling, cleaning and validation pass over a small sensor CSV.

Companion to the Data Integrity activity.  Run:
    pip install pandas pydantic
    python3 profile_readings.py
"""
import pandas as pd
from pydantic import BaseModel, ValidationError, field_validator

RAW = "readings.csv"

df = pd.read_csv(RAW)

print("raw shape:", df.shape)
print()
print("first rows:")
print(df.to_string(index=False))
print()
print("dtypes:")
print(df.dtypes.to_string())
print()
print("summary statistics:")
print(df.describe().to_string())
print()
print("missing values per column:")
print(df.isnull().sum().to_string())
print("duplicate rows:", int(df.duplicated().sum()))
print()
print("temperature outside -40..60:")
print(df[(df["temperature"] < -40) | (df["temperature"] > 60)].to_string(index=False))
print()

# --- clean --------------------------------------------------------------

before = len(df)
df = df.drop_duplicates()
print(f"drop duplicates: {before} -> {len(df)}")

before = len(df)
df = df.dropna(subset=["temperature"])
print(f"drop rows with no temperature: {before} -> {len(df)}")

before = len(df)
df = df[(df["temperature"] >= -40) & (df["temperature"] <= 60)]
print(f"drop out-of-range temperature: {before} -> {len(df)}")

median_humidity = df["humidity"].median()
missing_humidity = int(df["humidity"].isnull().sum())
df["humidity"] = df["humidity"].fillna(median_humidity)
print(f"fill {missing_humidity} missing humidity with the median {median_humidity}")

print()
print("cleansed data:")
print(df.to_string(index=False))
print()

# --- validate -----------------------------------------------------------

class Reading(BaseModel):
    reading_id: int
    sensor_id: str
    recorded_at: str
    temperature: float
    humidity: float

    @field_validator("temperature")
    @classmethod
    def temperature_in_range(cls, v):
        if not -40 <= v <= 60:
            raise ValueError(f"temperature {v} is outside -40..60")
        return v

    @field_validator("humidity")
    @classmethod
    def humidity_in_range(cls, v):
        if not 0 <= v <= 100:
            raise ValueError(f"humidity {v} is outside 0..100")
        return v


def validate(frame, label, show_errors=0):
    print(f"validating {label} ({len(frame)} rows)")
    failures = 0
    for _, row in frame.iterrows():
        payload = {
            "reading_id": int(row["reading_id"]),
            "sensor_id": str(row["sensor_id"]),
            "recorded_at": str(row["recorded_at"]),
            "temperature": None if pd.isna(row["temperature"]) else float(row["temperature"]),
            "humidity": None if pd.isna(row["humidity"]) else float(row["humidity"]),
        }
        try:
            Reading(**payload)
        except ValidationError as exc:
            failures += 1
            if show_errors > 0:
                reasons = "; ".join(f"{err['loc'][0]}: {err['msg']}" for err in exc.errors())
                print(f"  row {payload['reading_id']} -> {reasons}")
                show_errors -= 1
    print(f"  rows that fail validation: {failures}")
    return failures


validate(pd.read_csv(RAW), "the raw data", show_errors=10)
validate(df, "the cleansed data", show_errors=10)
