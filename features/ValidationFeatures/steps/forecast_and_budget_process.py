from behave import when, then
from sql_queries.queries import *

@when('I run the base criteria check for "{tab_name}" with scenarioid "{scenarioid}" and start date "{datadate}" and initiated date "{initiated_date}"')
def step_impl(context, tab_name, scenarioid, datadate, initiated_date):
    cursor = context.cursor_source  # DB connection from Given step

    # Ensure correct formats are passed:
    # datadate expected as MM/DD/YYYY
    # initiated_date expected as YYYY-MM-DD
    query = CONSENSUS_QUERY.format(
        datadate=datadate,
        initiated_date=initiated_date,
        scenarioid=scenarioid
    )

    print(f"[DEBUG] Running query for {tab_name} (scenarioid={scenarioid})")
    print(query)

    cursor.execute(query)
    context.query_result = cursor.fetchall()


@then("the result should be empty")
def step_impl(context):
    assert context.query_result is not None
    if len(context.query_result) == 0:
        print("✅ Query returned no rows as expected.")
    else:
        raise AssertionError(
            f"❌ Query returned {len(context.query_result)} rows: {context.query_result}"
        )


@when('I run the duplicate check query for scenarioid "{scenarioid}"')
def step_impl(context, scenarioid):
    cursor = context.cursor_source

    query = CONSENSUS_DUPLICATE_CHECK.format(scenarioid=scenarioid)

    print(f"[DEBUG] Running duplicate check for scenarioid={scenarioid}")
    print(query)

    cursor.execute(query)
    context.query_result = cursor.fetchall()


@then("the duplicate check result should be empty")
def step_impl(context):
    assert context.query_result is not None
    if len(context.query_result) == 0:
        print("✅ Duplicate check passed — no duplicates found.")
    else:
        raise AssertionError(
            f"❌ Duplicate check failed. Found {len(context.query_result)} duplicates: {context.query_result}"
        )
