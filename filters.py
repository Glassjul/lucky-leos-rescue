# Filtering for the Adoptable Dogs page.
# The filtering itself is done by the Search / Filter microservice.
# This file sends it an HTTP request and returns what it sends back.

import requests

SEARCH_FILTER_URL = "http://127.0.0.1:5003/search"


# Return only the dogs that match every chosen filter.
# An empty string means that filter is not being used.
# Returns None if the Search / Filter microservice cannot be reached.
def filter_dogs(dogs, breed, age_group, size):
    # Build the filters to send, using only the ones that were chosen
    chosen_filters = {}
    if breed != "":
        chosen_filters["breed"] = breed
    if age_group != "":
        chosen_filters["age_group"] = age_group
    if size != "":
        chosen_filters["size"] = size

    # No filters chosen: show all dogs, no request needed
    if len(chosen_filters) == 0:
        return dogs

    # Send the dog list and the filters to the microservice
    filter_request = {
        "data_set": dogs,
        "filters": chosen_filters,
    }
    # If the microservice is not running (or takes longer than 5 seconds),
    # requests raises an error. Catch it and return None instead of crashing.
    try:
        response = requests.post(SEARCH_FILTER_URL, json=filter_request, timeout=5)
    except requests.exceptions.RequestException:
        return None

    # 200 means success: the response is the list of matching dogs
    if response.status_code == 200:
        matching_dogs = response.json()
        return matching_dogs

    # Anything else is an error, so show no dogs and print the error
    print("Search / Filter error:", response.json())
    return []
