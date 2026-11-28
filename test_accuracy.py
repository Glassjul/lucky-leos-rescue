# Accuracy test for the Adoptable Dogs filters.
# For every breed, age group, and size, check that the filtered list has:
#   - 0 missing: every dog with that value is shown
#   - 0 extra: no dog with a different value is shown
# The filtering is done by the Search / Filter microservice,
# so it must be running (port 5003) when this test runs.

from dogs import DOGS, BREEDS, AGE_GROUPS, SIZES
from filters import filter_dogs

all_passed = True


# Check one filter value, for example field "size" and value "Large"
def check_filter(field, value, shown):
    global all_passed

    # What it should return: every dog in the data with this exact value
    expected = []
    for dog in DOGS:
        if dog[field] == value:
            expected.append(dog)

    # Count dogs that should be shown but are not
    missing = 0
    for dog in expected:
        if dog not in shown:
            missing = missing + 1

    # Count dogs that are shown but have a different value
    extra = 0
    for dog in shown:
        if dog[field] != value:
            extra = extra + 1

    if missing == 0 and extra == 0:
        result = "PASS"
    else:
        result = "FAIL"
        all_passed = False

    print(f"{value:<25}  {len(shown):>5}  {missing:>7}  {extra:>5}  {result}")


print("Filter value               Shown  Missing  Extra  Result")
print("-------------------------  -----  -------  -----  ------")

print("Breed")
for breed in BREEDS:
    shown = filter_dogs(DOGS, breed, "", "")
    check_filter("breed", breed, shown)

print("Age")
for age_group in AGE_GROUPS:
    shown = filter_dogs(DOGS, "", age_group, "")
    check_filter("age_group", age_group, shown)

print("Size")
for size in SIZES:
    shown = filter_dogs(DOGS, "", "", size)
    check_filter("size", size, shown)

print()
if all_passed:
    print("All filters passed: 0 missing, 0 extra.")
else:
    print("At least one filter failed.")
