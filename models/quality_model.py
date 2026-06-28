def calculate_quality(df):

    accuracy = df["match_accuracy"].mean()

    relevance = df["relevance_score"].mean()


    quality_score = (
        (accuracy * 0.6) +
        (relevance * 0.4)
    )


    return round(quality_score,2) 