import pandas as pd
from great_expectations.data_context import DataContext
from great_expectations.dataset import PandasDataset

# Load your data (e.g., from CSV)
df = pd.read_csv('/path/to/your/data.csv')

# Initialize Great Expectations Data Context
context = DataContext("/path/to/your/great_expectations")

# Create an expectation suite
expectation_suite_name = "my_expectation_suite"
suite = context.create_expectation_suite(expectation_suite_name)

# Apply expectations to the data
# Expect that column 'age' should have no null values
df.expect_column_values_to_not_be_null("age")

# Expect that the 'age' column values are between 18 and 100
df.expect_column_values_to_be_between("age", min_value=18, max_value=100)

# Expect that 'income' should have unique values
df.expect_column_values_to_be_unique("income")

# Save the expectation suite
context.save_expectation_suite(suite)

# Optional: Save the modified DataFrame with expectations applied
df.to_csv("/path/to/your/data_with_expectations.csv")
