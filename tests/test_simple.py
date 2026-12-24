import pytest 
from app.main import sum

@pytest.mark.parametrize(
    "a,b,expected", 
    [
        (2,3,5)
    ]
)
def test_sum(a,b,expected):
    assert sum(a,b) == expected