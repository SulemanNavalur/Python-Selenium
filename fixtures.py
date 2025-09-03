
import pytest

@pytest.fixture
def sample_data():
    print("\n Setup Creating test data")
    data = { "name" : "Alice", "age" : 30}
    return data 

def test_example(sample_data):
    assert sample_data["name"] == "Alice"
    assert sample_data["age"] == 30
    print("Test Excecuted Successfully")

