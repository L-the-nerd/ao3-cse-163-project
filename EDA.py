"""
Lexie Payton
Explores data in enriched_ao3_dataset.csv
Implements methods for determining how much
of the dataset is missing data and plotting
some of the data.
"""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

pd.set_option('display.float_format', '{:.6f}'.format)
# ^ removes scientific notations when printing

sns.set_theme()

ao3_df = pd.read_csv("enriched_ao3_dataset.csv")
num_cols = len(ao3_df.columns)
num_rows = len(ao3_df.index)

# columns of interest
relationship_tags = ao3_df["Relationship Tags"]
word_count = ao3_df["Words"]
kudos_count = ao3_df["Kudos"]
comment_count = ao3_df["Comments"]
bookmark_count = ao3_df["Bookmarks"]
hit_count = ao3_df["Hits"]

unique_relationships = relationship_tags.unique()
# ^ not actually all the unique relationships,
# just the unique lists of relationships


def percent_missing_tags(column: pd.Series[str]) -> float:
    """
    Parameters: column is a series of strings.
    Returns the percent of "[]" values in column.
    """
    no_tags_condition = column == "[]"
    num_rows_missing = len(column[no_tags_condition])
    percent_missing = (num_rows_missing / len(column)) * 100
    return round(percent_missing, 2)


def percent_missing_values(column: pd.Series) -> float:
    """
    Parameters: column is a series of integers.
    Returns the percent of NaN values in column.
    """
    missing_condition = column.isnull()
    num_missing = len(column[missing_condition])
    percent = (num_missing / len(column)) * 100
    return round(percent, 2)


def hits_vs_word_count(data: pd.DataFrame) -> None:
    """
    Parameters: data is a dataframe of
    work stats from Archive of Our Own.
    Plots the amount of hits a work has vs its word count.
    """
    word_count = data["Words"]
    hits = data["Hits"]
    sns.relplot(kind="scatter", x=word_count, y=hits)
    plt.title("Work Hits vs Word Count")
    plt.xlabel("Word count")
    plt.ylabel("Hits")
    fig = plt.gcf()
    fig.text(0, -0.05,
             "Figure 1. Most works have a word count less than one million\n" +
             "words and less than half a million hits.")
    plt.savefig("Hits_vs_word_count.png", bbox_inches='tight')


def comments_vs_word_count(data: pd.DataFrame) -> None:
    """
    Parameters: data is a dataframe of
    work stats from Archive of Our Own.
    Plots the amount of comments a work has vs its word count
    """
    comments = data["Comments"]
    word_count = data["Words"]
    sns.relplot(kind="scatter", x=word_count, y=comments)
    plt.title("Work Comments vs Word Count")
    plt.xlabel("Word Count")
    plt.ylabel("Comments")
    fig = plt.gcf()
    fig.text(0, -0.05,
             "Figure 2. Most works have a word count less than one million\n" +
             "and less than 2,500 comments.")
    plt.savefig("Comments_vs_word_count.png", bbox_inches='tight')


def main():
    tag_cols = {name.lower(): ao3_df[name]
                for name in list(ao3_df.columns)[3:12]}
    not_tag_cols = {"URL": ao3_df["URL"],
                    "title": ao3_df["Title"],
                    "publish date": ao3_df["Published"],
                    "Update date": ao3_df["Updated"],
                    "series postion": ao3_df["Pos_in_series"],
                    "completion": ao3_df["Completion"],
                    "chapter count": ao3_df["Chapters"],
                    "intended chapter count": ao3_df["Intended_chapters"],
                    "word count": word_count,
                    "kudos": kudos_count,
                    "comments": comment_count,
                    "bookmarks": bookmark_count,
                    "hits": hit_count,
                    "summary paragraph count": ao3_df["Summary Paragraphs"],
                    "summary word count": ao3_df["Summary Words"],
                    "summary character count": ao3_df["Summary Characters"],
                    "high kudos classification": ao3_df["High_Kudos"],
                    "log words": ao3_df["Log_Words"],
                    "word count per chapter": ao3_df["Words_Per_Chapter"],
                    "tag count": ao3_df["Tag_Count"],
                    "summary length": ao3_df["Summary_Length"]}
    print("Column names" + str(list(ao3_df.columns)))
    print("Number of columns: " + str(num_cols))
    print("Number of rows: " + str(num_rows))
    for col_name, column in tag_cols.items():
        print("Percent of works with missing",
              col_name + ":", percent_missing_tags(column))
    for col_name, column in not_tag_cols.items():
        print("Percent of works with missing",
              col_name + ":", percent_missing_values(column))
        if col_name in ["word count", "kudos", "comments",
                        "bookmarks", "hits"]:
            print(col_name, "summary:", column.describe())
    print(len(unique_relationships))
    hits_vs_word_count(ao3_df)
    comments_vs_word_count(ao3_df)


if __name__ == '__main__':
    main()
