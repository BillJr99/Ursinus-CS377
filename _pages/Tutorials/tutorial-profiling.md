---
layout: textbook
permalink: /Tutorials/Profiling
title: "CS377: Profiling a Dataset, Worked in Python"

info:
  coursenum: CS377
  eyebrow: "Tutorial"
  numbering: false
  objectives:
    - To profile a CSV with pandas: shape, dtypes, summary statistics, missing values, duplicates, and out-of-range values
    - To clean a dataset deliberately, recording what each step removes or fills
    - To validate rows with pydantic and read the exact field that failed

readings:
  - rtitle: "Data Integrity activity"
    rlink: Activities/liascript-dataintegrity.md
    liapage: true

tags:
  - data
  - pandas
  - pydantic
  - profiling
---

This is the worked companion to the [Data Integrity activity]({{ site.lia_viewer_url }}{{ site.raw_pages_url }}Activities/liascript-dataintegrity.md). The activity introduces profiling, cleansing and validation inline; this page does the whole pass on one small dataset, in order, with the code and its real output. The data is different from the deck's example on purpose, so nothing here is a graded answer.

The dataset is seven sensor readings, [`readings.csv`]({{ site.baseurl }}/files/examples/profiling/readings.csv), and the program is [`profile_readings.py`]({{ site.baseurl }}/files/examples/profiling/profile_readings.py). Run it yourself:

```bash
pip install pandas pydantic
python3 profile_readings.py
```

The file has four problems planted in it: one duplicated row, one row with no temperature, one row with no humidity, and one temperature of `120.0` that no sensor in this room could have reported. The job is to find all four, decide what to do about each, and prove the result is clean.

---

## 1. Profile the raw data

Profiling means asking the data what it looks like before you change anything. Load it and print the shape, the first rows, the dtypes, the summary statistics, the missing values, and the duplicates:

```python
import pandas as pd

df = pd.read_csv("readings.csv")

print("raw shape:", df.shape)
print(df.to_string(index=False))
print(df.dtypes)
print(df.describe())
print(df.isnull().sum())
print("duplicate rows:", int(df.duplicated().sum()))
```

The script prints the following. An older pandas shows `object` where this one shows `str`:

```text
raw shape: (7, 5)

first rows:
 reading_id sensor_id      recorded_at  temperature  humidity
          1        S1 2026-11-01 08:00         21.5      44.0
          2        S1 2026-11-01 09:00         22.0      43.0
          3        S2 2026-11-01 08:00         19.8       NaN
          1        S1 2026-11-01 08:00         21.5      44.0
          5        S3 2026-11-01 10:00        120.0      50.0
          6        S2 2026-11-01 09:00          NaN      41.0
          7        S1 2026-11-01 10:00         23.1      39.0

dtypes:
reading_id       int64
sensor_id          str
recorded_at        str
temperature    float64
humidity       float64

summary statistics:
       reading_id  temperature  humidity
count    7.000000     6.000000   6.00000
mean     3.571429    37.983333  43.50000
std      2.439750    40.193901   3.72827
min      1.000000    19.800000  39.00000
25%      1.500000    21.500000  41.50000
50%      3.000000    21.750000  43.50000
75%      5.500000    22.825000  44.00000
max      7.000000   120.000000  50.00000

missing values per column:
reading_id     0
sensor_id      0
recorded_at    0
temperature    1
humidity       1
duplicate rows: 1
```

Three things stand out. The `max` temperature is `120.0`, far above every other value. The `count` for `temperature` and `humidity` is `6`, not `7`, so one of each is missing. And `duplicate rows: 1` says two rows are identical. Notice what the summary statistics did *not* do: the `mean` temperature is `37.98`, pulled up by the `120.0`, and the `max` is `120.0`. A profile that stopped at `describe()` would report a nonsense average and never mention the missing values. That is why the profile asks each question separately.

The out-of-range row is easy to isolate once you say the range out loud:

```python
print(df[(df["temperature"] < -40) | (df["temperature"] > 60)])
```

```text
temperature outside -40..60:
 reading_id sensor_id      recorded_at  temperature  humidity
          5        S3 2026-11-01 10:00        120.0      50.0
```

---

## 2. Clean the data, one decision at a time

Cleaning is a sequence of decisions, and each one should say what it removed. Do the steps in order and print the row count before and after each:

```python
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
df["humidity"] = df["humidity"].fillna(median_humidity)
print("fill missing humidity with the median", median_humidity)
```

```text
drop duplicates: 7 -> 6
drop rows with no temperature: 6 -> 5
drop out-of-range temperature: 5 -> 4
fill 1 missing humidity with the median 43.0
```

Four readings are left. The duplicate row is gone, the row with no temperature is gone, the `120.0` row is gone, and the missing humidity was filled with `43.0`, the median of the humidity values that remain. The cleansed data:

```text
cleansed data:
 reading_id sensor_id      recorded_at  temperature  humidity
          1        S1 2026-11-01 08:00         21.5      44.0
          2        S1 2026-11-01 09:00         22.0      43.0
          3        S2 2026-11-01 08:00         19.8      43.0
          7        S1 2026-11-01 10:00         23.1      39.0
```

Every step is reversible in principle: you could keep the raw file and write the cleansed one to a new file, which is what the activity's cleansing slide says to do. The point of printing the counts is that you can defend each decision: "I dropped one duplicate, one row with no temperature, and one out-of-range temperature, and I filled one humidity with the median."

---

## 3. Validate the rows with pydantic

Profiling finds the problems; validation proves the fix. A pydantic model states the rules once, and every row is checked against them. The rules are the same ones you would write as SQL `CHECK` constraints: the temperature is between `-40` and `60`, and the humidity is between `0` and `100`.

```python
from pydantic import BaseModel, ValidationError, field_validator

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
```

Run every row of the raw file through the model and print the field that failed:

```text
validating the raw data (7 rows)
  row 3 -> humidity: Input should be a valid number
  row 5 -> temperature: Value error, temperature 120.0 is outside -40..60
  row 6 -> temperature: Input should be a valid number
  rows that fail validation: 3
```

Three failures, and each one names the field and the reason: row 3 has no humidity, row 5 has a temperature outside the range, and row 6 has no temperature. The duplicate row does not fail validation, because it is a valid reading; it is a *duplicate*, which is a different problem, and that is why profiling and validation are two passes, not one.

Now the cleansed data:

```text
validating the cleansed data (4 rows)
  rows that fail validation: 0
```

Zero failures. Every remaining row meets the rules you wrote. This is also the answer to the activity's question about what to do with a column that shows many missing values: profile it, decide a rule, apply it, and then validate that the rule now holds for every row.

---

## 4. Try it on new data

Add rows to `readings.csv` and predict the output before you run:

1. Add a row with `humidity` equal to `105`. Which validator catches it, and what message does it print?
2. Add a row with `sensor_id` left blank. Does the profile catch it? Does the validator?
3. Add a second row for `S3` with a valid temperature. How does the humidity median change?
4. Change the out-of-range temperature to `-45.0`. Does the range check catch it, and does the profile's `min` change?
5. Replace the humidity fill with the mean instead of the median. How far apart are the two results here? Describe a humidity column where they would be far apart, and say which one you would use.

The script is short enough to extend: write the cleansed data to `readings_cleansed.csv` and hash both files with `hashlib`, or add a `recorded_at` validator that parses the timestamp and rejects a date outside the week.
