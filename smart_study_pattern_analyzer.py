import csv
import math

def load_data(filename):
    data = []

    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append({
                    "date": row["date"],
                    "subject": row["subject"],
                    "study_hours": float(row["study_hours"]),
                    "break_minutes": float(row["break_minutes"]),
                    "productivity_score": float(row["productivity_score"]),
                    "test_score": float(row["test_score"])
                })
        print("✅ Data Loaded Successfully\n")
    except FileNotFoundError:
        print("❌ File not found.")
        exit()

    return data


def mean(values):
    return sum(values) / len(values)


def variance(values):
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def std_dev(values):
    return math.sqrt(variance(values))


def correlation(x, y):
    mean_x = mean(x)
    mean_y = mean(y)

    numerator = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y))
    denominator = math.sqrt(
        sum((a - mean_x) ** 2 for a in x) *
        sum((b - mean_y) ** 2 for b in y)
    )

    return numerator / denominator


def burnout_detection(data):
    print("🔥 Burnout Analysis:")
    for row in data:
        if row["study_hours"] > 3 and row["break_minutes"] < 20 and row["productivity_score"] < 6:
            print(f"⚠ High burnout risk on {row['date']}")
    print()


def generate_insights(data):
    study_hours = [d["study_hours"] for d in data]
    test_scores = [d["test_score"] for d in data]
    productivity = [d["productivity_score"] for d in data]

    print("📊 Statistical Summary")
    print("Average Study Hours:", round(mean(study_hours), 2))
    print("Average Test Score:", round(mean(test_scores), 2))
    print("Standard Deviation (Scores):", round(std_dev(test_scores), 2))

    corr = correlation(study_hours, test_scores)
    print("Correlation (Study Hours vs Test Score):", round(corr, 3))

    if corr > 0.5:
        print("✅ Strong positive relationship between study hours and performance.")
    else:
        print("⚠ Weak relationship between study hours and performance.")

    if mean(productivity) < 6:
        print("⚠ Productivity levels are low.")
    else:
        print("✅ Productivity levels are healthy.")

    print()


def linear_regression(x, y):
    mean_x = mean(x)
    mean_y = mean(y)

    numerator = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y))
    denominator = sum((a - mean_x) ** 2 for a in x)

    slope = numerator / denominator
    intercept = mean_y - slope * mean_x

    return slope, intercept


def predict_score(hours, slope, intercept):
    return slope * hours + intercept


def subject_analysis(data):
    subject_scores = {}

    for row in data:
        subject = row["subject"]
        if subject not in subject_scores:
            subject_scores[subject] = []
        subject_scores[subject].append(row["test_score"])

    print("📚 Subject Performance:")
    for subject, scores in subject_scores.items():
        print(f"{subject} -> Average Score: {round(mean(scores), 2)}")

    print()


def main():
    data = load_data("study_data.csv")

    burnout_detection(data)
    generate_insights(data)
    subject_analysis(data)

    # Regression Prediction
    study_hours = [d["study_hours"] for d in data]
    test_scores = [d["test_score"] for d in data]

    slope, intercept = linear_regression(study_hours, test_scores)

    print("🤖 Prediction Model:")
    print("Regression Formula:")
    print(f"Test Score = {round(slope,2)} * Study Hours + {round(intercept,2)}")

    future_hours = 3
    predicted = predict_score(future_hours, slope, intercept)
    print(f"Predicted score if studying {future_hours} hours: {round(predicted,2)}")


if __name__ == "__main__":
    main()