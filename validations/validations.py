import great_expectations as ge

def validate_not_null(df, column_name):
    print(f"Validating if {column_name} contains no null values...")
    ge_df = ge.from_pandas(df)
    validation_result = ge_df.expect_column_values_to_not_be_null(column_name)
    print(f"Validation result for {column_name} - Not Null: {validation_result['success']}")
    return validation_result['success']

def validate_unique(df, column_name):
    print(f"Validating if {column_name} contains only unique values...")
    ge_df = ge.from_pandas(df)
    validation_result = ge_df.expect_column_values_to_be_unique(column_name)
    print(f"Validation result for {column_name} - Unique: {validation_result['success']}")
    return validation_result['success']

def validate_regex(df, column_name, pattern):
    print(f"Validating if {column_name} matches the regex pattern '{pattern}'...")
    ge_df = ge.from_pandas(df)
    validation_result = ge_df.expect_column_values_to_match_regex(column_name, pattern)
    print(f"Validation result for {column_name} - Regex match: {validation_result['success']}")
    return validation_result['success']