"""
Lexie Payton
Tests functions in part3.py
"""
import pandas as pd
import part3

# test cases
romantic_tag = "Caleb Widogast/Essek Thelyss"
platonic_tag = "Caleb Widogast & Essek Thelyss"
neither_tag1 = "Shadowgast"
neither_tag2 = "Caleb Widogast ~ Essek Thelyss"
relationships1 = ("['Cecil Palmer/Carlos Robles', "
                  + "'Cecil Palmer & Dana Cardinal', "
                  + "'Cecil Palmer & Kevin', 'Cecilos']")
relationships2 = ("['Caleb Widogast/Essek Thelyss', "
                  + "'Yasha Nydoorin/Beauregard Lionett', "
                  + "'Jester Lavorre & Caduceus Clay']")
relationships3 = ("['Lumity', 'Huntlow', 'King Clawthorne & Eda Clawthorne']")
test_reltags = pd.Series([relationships1, relationships2, relationships3])
test_column = test_reltags.apply(part3.primary_label)


def test_romantic_or_platonic(tag: str) -> None:
    """
    Tests the romantic_or_platonic function
    """
    if tag == romantic_tag:
        assert "romantic" == part3.romantic_or_platonic(tag)
    elif tag == platonic_tag:
        assert "platonic" == part3.romantic_or_platonic(tag)
    else:
        assert "neither" == part3.romantic_or_platonic(tag)


def test_count_relationship_type(tags: str) -> None:
    """
    Tests the count_relationship_type function
    """
    assert ["'Cecil Palmer/Carlos Robles'",
            "'Cecil Palmer & Dana Cardinal'",
            "'Cecil Palmer & Kevin'",
            "'Cecilos'"] == tags.strip("[]").split(", ")
    assert 1 == part3.count_relationship_type(tags)[0]
    assert 2 == part3.count_relationship_type(tags)[1]
    assert 1 == part3.count_relationship_type(tags)[2]


def test_primary_label(tags: str) -> None:
    """
    Tests the primary_label function
    """
    if tags == relationships1:
        assert "primarily platonic" == part3.primary_label(tags)
    elif tags == relationships2:
        assert "primarily romantic" == part3.primary_label(tags)
    else:
        assert "neutral" == part3.primary_label(tags)


def test_percent_relationship_type(type: str, column: pd.Series) -> None:
    """
    Tests the percent_relationship_type function
    """
    assert 33.33 == part3.percent_relationship_type(type, column, len(column))


def main():
    test_romantic_or_platonic(romantic_tag)
    test_romantic_or_platonic(platonic_tag)
    test_romantic_or_platonic(neither_tag1)
    test_romantic_or_platonic(neither_tag2)
    test_count_relationship_type(relationships1)
    test_primary_label(relationships1)
    test_primary_label(relationships2)
    test_primary_label(relationships3)
    test_percent_relationship_type("romantic", test_column)
    test_percent_relationship_type("platonic", test_column)
    test_percent_relationship_type("neutral", test_column)
    print("All Tests Passed")


if __name__ == '__main__':
    main()
