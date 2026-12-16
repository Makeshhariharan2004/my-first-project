# Day 06 — CSV Data Cleaning and Type Conversion

## What I learned
- Cleaning strings using `strip()`.
- Removing unwanted characters using `replace()`.
- Converting strings into integers using `int()`.
- Validating numeric values using `isdigit()`.
- Handling missing and invalid values.
- Using `None` to represent unavailable data.
- Tracking data quality using counters.

## What I implemented
Built a Campaign Data Cleaner that:
- Cleans campaign names.
- Converts impressions, clicks and conversions into integers.
- Identifies missing and invalid values.
- Preserves cleaned records in a separate list.
- Tracks valid, missing, invalid and fully valid records.
- Generates a data quality summary.

## What I understood
Missing values and zero values have different meanings. Each campaign field should be validated independently so that one invalid value does not prevent the remaining fields from being checked.

## Next day's objective
Learn data validation techniques and duplicate detection for campaign records.

## GitHub commit
Day 06: implement campaign data cleaning and validation.