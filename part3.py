"""
Lexie Payton
Implements functions for processing Relationship Tags column of
enriched_ao3_dataset.csv.
Reports respective percentage, average word count,
and average engagement of romantic and platonic works.
"""
import pandas as pd
import statsmodels.stats.weightstats as sm
import statsmodels.formula.api as smf
import plotly.express as px

ao3_df = pd.read_csv("enriched_ao3_dataset.csv")

missing_tags_filter = ao3_df["Relationship Tags"] != "[]"

filtered_df = ao3_df[missing_tags_filter]
word_count = filtered_df["Words"]
kudos_count = filtered_df["Kudos"]
comment_count = filtered_df["Comments"]
bookmark_count = filtered_df["Bookmarks"]
hit_count = filtered_df["Hits"]


def romantic_or_platonic(tag: str) -> str:
    """
    Parameters: tag is an ao3 relationship tag in the format
    Person A/Person B or Person A & Person B. tag is a string.
    Returns a string indicating whether the tag is for a
    romantic relationship, platonic relationship, or neither.
    """
    if "/" in tag:
        return "romantic"
    elif "&" in tag:
        return "platonic"
    else:
        return "neither"


def count_relationship_type(tags: str) -> tuple[int]:
    """
    Parameters: tags is a string representing a list of
    ao3 relationship tags in the format Person A/Person B
    or Person A & Person B.
    Returns a tuple of integers representing the count of
    romantic, platonic, and neither relationship types in tags.
    """
    tags_lst = tags.strip("[]").split(", ")
    count_romantic = 0
    count_platonic = 0
    count_neither = 0
    for i in range(len(tags_lst)):
        if romantic_or_platonic(tags_lst[i]) == "romantic":
            count_romantic += 1
        elif romantic_or_platonic(tags_lst[i]) == "platonic":
            count_platonic += 1
        else:
            count_neither += 1
    return (count_romantic, count_platonic, count_neither)


def primary_label(tags: str) -> str:
    """
    Parameters: tags is a string representing a list of
    ao3 relationship tags in the format Person A/Person B
    or Person A & Person B.
    Returns a string indicating whether tags contains primarily
    romantic relationships, primarily platonic relationships, or
    a neutral amount.
    """
    rcount = count_relationship_type(tags)[0]
    pcount = count_relationship_type(tags)[1]
    ncount = count_relationship_type(tags)[2]
    if rcount > pcount and rcount > ncount:
        return "primarily romantic"
    elif pcount > rcount and pcount > ncount:
        return "primarily platonic"
    else:
        return "neutral"


filtered_df["Relationship_Label"] = filtered_df[
    "Relationship Tags"].apply(primary_label)
romantic_mask = filtered_df[
    "Relationship_Label"] == "primarily romantic"
platonic_mask = filtered_df[
    "Relationship_Label"] == "primarily platonic"
filtered_df["Total_Engagement"] = (kudos_count + comment_count +
                                   bookmark_count + hit_count)


def percent_relationship_type(type: str,
                              column: pd.Series,
                              row_num: int) -> float:
    """
    Parameters: type is a string representing
    the type of relationship a work is mostly tagged with.
    type must be 'romantic', 'platonic', or 'neutral'.
    Returns the percent of works of the given type.
    """
    if type == "romantic" or type == "platonic":
        mask = column == "primarily " + type
    else:
        mask = column == type
    num = len(column[mask])
    percent = round((num / row_num) * 100, 2)
    return percent


# Making plots
fig1 = px.histogram(filtered_df,
                    x="Relationship_Label",
                    color="Relationship_Label",
                    labels={"Relationship_Label": "Relationship Label" +
                            "<br><sup>Figure 1: There are slightly more than" +
                            " 50 thousand primarily romantic works, about 15" +
                            " thousand primarily platonic works, and about" +
                            " 10 thousand neutral works in the data.</sup>"},
                    title="Frequency of AO3 Work Relationship Tag Types")
fig1.update_layout(showlegend=False)
fig2 = px.scatter(filtered_df, x="Words",
                  y="Total_Engagement",
                  color="Relationship_Label",
                  labels={"Words": "Word Count" +
                          "<br><sup align='right'>Figure 2: Most works" +
                          " regardless of relationship label have less than" +
                          " a million words and engagement.<br>Some romantic" +
                          " and neutral works have greater values for word" +
                          " count and engagement, but no platonic works do" +
                          " .<br>Each relationship type has a different," +
                          " but quite shallow trendline</sup>",
                          "Total_Engagement": "Total Engagement",
                          "Relationship_Label": "Relationship Label"},
                  trendline="ols",
                  title="AO3 Work Engagement vs Word Count")

p_value = sm.ttest_ind(filtered_df["Total_Engagement"][romantic_mask],
                       filtered_df["Total_Engagement"][platonic_mask],
                       usevar="unequal")[1]

# Making models for linear regression t-test
model1 = smf.ols(formula="Words ~ Total_Engagement",
                 data=filtered_df[romantic_mask]).fit()
model2 = smf.ols(formula="Words ~ Total_Engagement",
                 data=filtered_df[platonic_mask]).fit()


def main():
    print("Percent of primarily romantic works:",
          percent_relationship_type("romantic",
                                    filtered_df["Relationship_Label"],
                                    len(ao3_df.index)))
    print("Percent of primarily platonic works:",
          percent_relationship_type("platonic",
                                    filtered_df["Relationship_Label"],
                                    len(ao3_df.index)))
    print("Percent of primarily neutral works:",
          percent_relationship_type("neutral",
                                    filtered_df["Relationship_Label"],
                                    len(ao3_df.index)))
    # use median because outliers might be throwing off mean
    print("Median and average word count of romantic works:",
          round(word_count[romantic_mask].median()),
          round(word_count[romantic_mask].mean()))
    print("Median and average word count of platonic works:",
          round(word_count[platonic_mask].median()),
          round(word_count[platonic_mask].mean()))
    print("Median and average engagement for romantic works:",
          round(
              filtered_df["Total_Engagement"][romantic_mask].median()),
          round(filtered_df["Total_Engagement"][romantic_mask].mean()))
    print("Median and average engagement for platonic works:",
          round(
              filtered_df["Total_Engagement"][platonic_mask].median()),
          round(filtered_df["Total_Engagement"][platonic_mask].mean()))
    print("Standard Deviation of word count for romantic works:",
          word_count[romantic_mask].std())
    print("Standard Deviation of word count for platonic works:",
          word_count[platonic_mask].std())
    print("Standard Deviation of total engagement for romantic works:",
          filtered_df["Total_Engagement"][romantic_mask].std())
    print("Standard Deviation of total engagement for platonic works:",
          filtered_df["Total_Engagement"][platonic_mask].std())
    print("Two Sample T-Test for Total Engagement P-Value:",
          p_value)
    if p_value <= 0.05:
        print("Reject null hypothesis")
    else:
        print("Do not reject null hypothesis")
    print(model1.summary())
    print(model2.summary())
    fig1.write_html("histogram.html")
    fig2.write_html("scatter_plot.html")


if __name__ == '__main__':
    main()
