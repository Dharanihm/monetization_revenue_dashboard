from flask import Flask, render_template
import pandas as pd

from models.quality_model import calculate_quality


app = Flask(__name__)


# Load data
data = pd.read_csv("data/matching_data.csv")


@app.route("/")
def dashboard():

    total_revenue = data["revenue"].sum()

    avg_arpu = data["revenue"].mean()

    matches = len(data)

    quality_score = calculate_quality(data)


    return render_template(
        "index.html",
        revenue=total_revenue,
        arpu=round(avg_arpu,2),
        matches=matches,
        quality=quality_score
    )



@app.route("/quality")
def quality():

    result = calculate_quality(data)

    status = "APPROVED" if result >= 85 else "REVIEW REQUIRED"


    return render_template(
        "quality.html",
        score=result,
        status=status
    )



if __name__=="__main__":
    app.run(host="0.0.0.0",
            port=5000) 