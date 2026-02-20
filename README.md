📘 Smart Study Pattern Analyzer (Pure Python)
## 📌 Project Overview

The Smart Study Pattern Analyzer is a pure Python data science project that analyzes student study behavior and performance using fundamental statistical techniques implemented manually — without external libraries.

This project demonstrates core data science concepts such as:

- Data loading from CSV
- Statistical analysis (mean, variance, standard deviation)
- Correlation analysis
- Manual linear regression implementation
- Burnout risk detection
- Subject-wise performance analysis
- Insight generation engine

   All calculations are implemented from scratch using only Python’s standard library.

---

## Table of Contents

- [Objectives](objectives)
- [Project Structure](project-structure)
- [Dataset Format](dataset-format)
- [Features Implemented](features-implemented)
- [Future Improvements](future-improvements)
- [Resume Description](resume-description)
- [Author](author)

---

## 🎯 Objectives

The system analyzes:

- Study hours
- Break duration
- Productivity score
- Test score
- Subject performance

It then:

- Detects burnout risk patterns
- Calculates statistical metrics
- Computes correlation between study hours and test scores
- Builds a manual linear regression model
- Predicts future performance
- Generates intelligent insights

---

## 📂 Project Structure

smart-study-analyzer/
│
├── smart_study_Pattern_analyzer.py
├── study_data.csv
└── README.md

---

## 📊 Dataset Format (study_data.csv)

date,subject,study_hours,break_minutes,productivity_score,test_score
2026-01-01,Math,3,20,8,85
2026-01-02,Science,2,30,6,70
2026-01-03,Math,4,15,9,90
2026-01-04,English,1.5,40,5,60
2026-01-05,Science,3.5,25,8,88
2026-01-06,Math,2,35,6,65

---

## 🧠 Features Implemented
1️⃣ Statistical Analysis
 - Mean
 - Variance
 - Standard Deviation
   All formulas are implemented manually using mathematical definitions.

2️⃣ Correlation Analysis

Pearson correlation coefficient is calculated manually:

r =  Σ (x − x̄)(y − ȳ)
     ----------------------------
     √[ Σ (x − x̄)²  ×  Σ (y − ȳ)² ]

This measures the strength of relationship between:
 - Study Hours
 - Test Score

3️⃣ Burnout Detection Logic

The system flags high burnout risk when:

Study hours > 3

Break minutes < 20

Productivity score < 6

4️⃣ Manual Linear Regression

Implements:

                y=mx+b

Where:
 - m = slope
 - b = intercept

  Used to predict future test scores based on study hours.

5️⃣ Subject Performance Analysis

Calculates average test score per subject to identify strengths and weaknesses.

---

## 🏆 What This Project Demonstrates

This project shows understanding of:

- Core statistics
- Data aggregation
- Mathematical modeling
- Correlation analysis
- Linear regression logic
- Feature engineering
- Insight generation

Importantly, all calculations are built without using:
- pandas
- numpy
- scikit-learn
- matplotlib

  This proves foundational understanding of data science mathematics.

## 📈 Sample Output

📊 Statistical Summary
Average Study Hours: 2.67
Average Test Score: 76.33
Standard Deviation (Scores): 10.45
Correlation (Study Hours vs Test Score): 0.82
✅ Strong positive relationship between study hours and performance.

🤖 Prediction Model:
Test Score = 8.75 * Study Hours + 52.1
Predicted score if studying 3 hours: 78.35

---

## 🔥 Future Improvements

- Add R² model evaluation
- Add outlier detection
- Implement moving average trend analysis
- Add CLI menu system
- Export report to file
- Add time-series tracking

---

## 📝 Resume Description 

Developed a Smart Study Pattern Analyzer using pure Python, implementing statistical analysis, Pearson correlation, and manual linear regression to model and predict academic performance patterns.

---

## 👨‍💻 Author

**Ranjan Singh**

📧Email: singhranjano602@gmail.com

🔗[linkedIn](https://www.linkedin.com/in/ranjan-singh-699735354/)