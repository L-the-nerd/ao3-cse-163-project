"""
Lexie Payton
Implements testing functions for EDA.py
"""
import pandas as pd
import numpy as np
from EDA import percent_missing_values, percent_missing_tags

data1 = ["[Whitney, Leyla]", "[]", "[Cassandra]",
         "[]", "[]", "[Cody, Misha, Sean]", "[Miriam]"]
data2 = [1, 2, np.nan, 4, np.nan, np.nan, 7]
test_column1 = pd.Series(data1)
test_column2 = pd.Series(data2)


def test_percent_missing_tags(column: pd.Series[str]) -> None:
    """
    Tests percent_missing_tags function on test_column1
    """
    assert 42.86 == percent_missing_tags(column)


def test_percent_missing_values(column: pd.Series) -> None:
    """
    Tests percent_missing_values function on test_column2
    """
    assert 42.86 == percent_missing_values(column)


def main():
    test_percent_missing_tags(test_column1)
    test_percent_missing_values(test_column2)
    print("All tests passed!")


if __name__ == '__main__':
    main()
