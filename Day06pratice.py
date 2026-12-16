
campaign_data = [
    {"name": " Summer Sale ", "impressions": "10,000", "clicks": "500", "conversions": "50"},
    {"name": "Winter Sale", "impressions": "15000", "clicks": "", "conversions": "75"},
    {"name": "New Product", "impressions": "unknown", "clicks": "300", "conversions": "25"},
    {"name": "Brand Awareness", "impressions": "20000", "clicks": "1000", "conversions": "100"}
]

cleaned_records = []

total_records = 0
valid_impressions = 0
missing_clicks = 0
invalid_impressions = 0
invalid_clicks = 0
invalid_conversions = 0
fully_valid_records = 0

for campaign in campaign_data:

    campaign_name = campaign["name"].strip()

    impressions_text = campaign["impressions"].replace(",", "").strip()
    clicks_text = campaign["clicks"].strip()
    conversions_text = campaign["conversions"].strip()

    # Validate impressions
    if impressions_text.lower() == "unknown" or impressions_text == "":
        impressions_status = "Invalid impressions"
        impressions_value = None
    elif impressions_text.isdigit():
        impressions_status = "Valid"
        impressions_value = int(impressions_text)
    else:
        impressions_status = "Invalid impressions"
        impressions_value = None

    # Validate clicks
    if clicks_text == "":
        clicks_status = "Missing clicks"
        clicks_value = None
    elif clicks_text.isdigit():
        clicks_status = "Valid"
        clicks_value = int(clicks_text)
    else:
        clicks_status = "Invalid clicks"
        clicks_value = None

    # Validate conversions
    if conversions_text == "":
        conversions_status = "Missing conversions"
        conversions_value = None
    elif conversions_text.isdigit():
        conversions_status = "Valid"
        conversions_value = int(conversions_text)
    else:
        conversions_status = "Invalid conversions"
        conversions_value = None

    # Update counters
    total_records += 1

    if impressions_status == "Valid":
        valid_impressions += 1

    if clicks_status == "Missing clicks":
        missing_clicks += 1

    if impressions_status == "Invalid impressions":
        invalid_impressions += 1

    if clicks_status == "Invalid clicks":
        invalid_clicks += 1

    if conversions_status == "Invalid conversions":
        invalid_conversions += 1

    if (
        impressions_status == "Valid"
        and clicks_status == "Valid"
        and conversions_status == "Valid"
    ):
        fully_valid_records += 1

    # Store cleaned records
    cleaned_campaign = {
        "name": campaign_name,
        "impressions": impressions_value,
        "clicks": clicks_value,
        "conversions": conversions_value,
        "impressions_status": impressions_status,
        "clicks_status": clicks_status,
        "conversions_status": conversions_status
    }

    cleaned_records.append(cleaned_campaign)


# Display cleaned records
print("\nCLEANED RECORDS")

for record in cleaned_records:
    print(record)


print("\n DATA QUALITY SUMMARY ")

print("Total records processed:", total_records)
print("Valid impressions:", valid_impressions)
print("Missing clicks:", missing_clicks)
print("Invalid impressions:", invalid_impressions)
print("Invalid clicks:", invalid_clicks)
print("Invalid conversions:", invalid_conversions)
print("Fully valid records:", fully_valid_records)
