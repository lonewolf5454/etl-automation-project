## Test 1: Schema Check 

from utils.config_loader import load_config
from utils.db_utils import get_schema

def normalize_schema(schema):
    type_mapping = {
        "integer": "int",
        "double precision": "float",
        "numeric": "numeric",
        "date": "date"
    }
    return [(col, type_mapping.get(dtype, dtype)) for col, dtype in schema]    

def test_schema_check():
    config=load_config("orders")

    target_table = config["stage2"]["target"]
    expected_schema = config["stage2"]["expected_schema"]
    actual_schema = get_schema(target_table)

    print(f"\nExpected Schema: {expected_schema}\nActual Schema: {actual_schema}")

    assert normalize_schema(actual_schema) == normalize_schema(expected_schema), f"Expected schema: {expected_schema}, but got: {actual_schema}"

## Test 2: Row Count Check

from utils.config_loader import load_config
from utils.db_utils import get_single_value

def test_row_count_check():
    config=load_config("orders")

    source=config["stage2"]["source"]
    target=config["stage2"]["target"]

    source_count = get_single_value(f"SELECT COUNT(*) FROM {source};")
    target_count = get_single_value(f"SELECT COUNT(*) FROM {target};")

    print(f"\nSource Count: {source_count}\nTarget Count: {target_count}")

    assert source_count >= target_count, f"Expected row count: {source_count}, but got: {target_count}"

