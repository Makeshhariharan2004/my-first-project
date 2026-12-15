campaign_data = [
    {"name": "Summer Sale", "impressions": 10000, "clicks": 500},
    {"name": "Winter Sale", "impressions": 15000, "clicks": 700},
    {"name": "New Product", "impressions": 8000, "clicks": 300},
    {"name": "Brand Awareness", "impressions": 20000, "clicks": 1000}
]

# print(campaign_data[0]["name"])
# print(len(campaign_data))

# totalimpression = 0

# for campaign in campaign_data:
#     totalimpression += campaign["impressions"]

# print(totalimpression)

# totalclicks = 0

# for campaign in campaign_data:
#     totalclicks += campaign["clicks"]

# print(totalclicks)


# for campaign in campaign_data:
#     if campaign["clicks"] > 400:
#      print(campaign["name"])


# campaign_names = [
#     "Summer Sale",
#     "Winter Sale",
#     "Summer Sale",
#     "New Product",
#     "Winter Sale",
#     "Brand Awareness"
# ]

# unique_names = set(campaign_names)
# print(unique_names)

# print(len(unique_names))

# print("Summer Sale" in unique_names)

# campaign_names = [
#     campaign["name"] for campaign in campaign_data
# ]

# print("Campaign Names:", campaign_names)

# clicks = [
#     campaign for campaign in campaign_data
#     if campaign["clicks"] > 400
# ]

# print(clicks)


# impression = [
#     campaign for campaign in campaign_data
#     if campaign["impressions"] > 10000
# ]

# print(impression)


# campaign_impressions = {
#     campaign["name"]: campaign["impressions"]
#     for campaign in campaign_data
# }

# print(campaign_impressions)

# click_campaign_impressions = {
#     campaign["name"]: campaign["impressions"]
#     for campaign in campaign_data
#       if campaign["clicks"] > 400
# }

# print(click_campaign_impressions)


total_campaigns = len(campaign_data)
print("Total Campaign Records:", total_campaigns)

unique_name = set(
    [campaign["name"] for campaign in campaign_data]
    )
print(unique_name)

unique_campaign_count = len(unique_name)
print(unique_campaign_count)

filterclicks =[
    campaign for campaign in campaign_data
    if campaign["clicks"] > 500
]
print(filterclicks)

totimpression = 0

for campaign in campaign_data:
    totimpression += campaign["impressions"]

print(totimpression)


##ctr:

for campaign in campaign_data:
    clicks = campaign["clicks"]
    impression = campaign["impressions"]
    ctr = (clicks/impression) * 100
    print(ctr)


campaign_ctr = {
    campaign["name"]:campaign["clicks"]/campaign["impressions"] * 100
    for campaign in campaign_data
}
print(campaign_ctr)