
import pandas as pd

# Create a sample record with an invalid date
test_data = pd.DataFrame({
    "order_id": ["TEST-001"],
    "date": ["invalid-date"],
    "unit_price": [250.0]
})

# Validate the date
test_data["date"] = pd.to_datetime(
    test_data["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Check whether the date is invalid
if test_data["date"].isna().any():
    print("Test passed: Invalid date detected.")
    print("Record must be quarantined.")
else:
    print("Test failed: Invalid date was not detected.")
