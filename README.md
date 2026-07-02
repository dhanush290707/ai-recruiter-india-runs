# 🤖 Redrob AI Ranker

An AI-powered candidate ranking system developed for the **Redrob AI Hiring Challenge**. The project intelligently ranks candidates for a given job description using a hybrid scoring approach that combines semantic similarity, rule-based evaluation, behavioral analysis, consistency checks, and feature engineering.

---

## 📌 Overview

Recruiters often spend hours manually screening resumes. This project automates that process by ranking candidates based on their relevance to a job description.

The ranking engine combines Natural Language Processing (NLP) with domain-specific heuristics to generate an explainable score for every candidate.

---

## ✨ Features

- Semantic similarity using Sentence Transformers
- Hybrid AI + Rule-Based Ranking
- Feature Engineering
- Behavioral Analysis
- Consistency Analysis
- Recruiter Signal Integration
- Explainable Rankings
- CSV Submission Generator
- Modular Architecture
- Tested Components

---

## 🏗 Project Architecture

```
Job Description
        │
        ▼
 Job Parser
        │
        ▼
Candidate Loader
        │
        ▼
Feature Engineering
        │
        ▼
Hybrid Scoring Engine
        │
 ┌──────┼────────┐
 ▼      ▼        ▼
Semantic Rule  Behavior
Engine   Engine Engine
        │
        ▼
Consistency Engine
        │
        ▼
Hybrid Score
        │
        ▼
Ranker
        │
        ▼
Reason Generator
        │
        ▼
submission.csv
```

---

## 📂 Project Structure

```
Redrob-AI-Ranker/
│
├── core/
│   ├── semantic_engine.py
│   ├── rule_engine.py
│   ├── behavior_engine.py
│   ├── consistency_engine.py
│   ├── hybrid_scorer.py
│   ├── ranker.py
│   ├── loader.py
│   ├── job_parser.py
│   ├── feature_engineering.py
│   ├── reason_generator.py
│   └── submission_generator.py
│
├── models/
│
├── submission/
│
├── tests/
│
├── ui/
│
├── utils/
│
├── outputs/
│
├── data/
│
├── main.py
├── config.py
├── requirements.txt
└── README.md
```

---

## 🧠 Ranking Pipeline

The final candidate score is computed using a weighted hybrid scoring model.

```
Final Score =
40% Semantic Similarity
20% Rule Engine
15% Behavioral Analysis
15% Consistency Analysis
10% Feature Bonus
```

The score is normalized before generating the final submission.

---

## 🔍 Scoring Components

### Semantic Engine
Uses Sentence Transformers to measure semantic similarity between the job description and candidate profile.

### Rule Engine
Evaluates:
- Skills
- Experience
- Education
- Work Mode
- Notice Period
- Domain Match

### Behavioral Engine
Analyzes candidate behaviour using:
- Recruiter response rate
- GitHub activity
- Open-to-work status
- Profile views
- Profile completeness

### Consistency Engine
Detects inconsistencies between:
- Skills
- Experience
- Career history
- Recruiter signals

### Feature Engineering
Creates structured ML-friendly features from candidate profiles.

---

## 📊 Output

The final submission contains:

| Column | Description |
|----------|-------------|
| candidate_id | Candidate Identifier |
| rank | Final Rank |
| score | Normalized Confidence Score |
| reasoning | Short explanation for the ranking |

Example:

| candidate_id | rank | score | reasoning |
|---------------|------|--------|-----------|
| CAND_0000031 | 1 | 1.0000 | ML Engineer; 6.2 yrs; Python; FAISS |

---

## ⚙ Installation

Clone the repository

```bash
git clone https://github.com/dhanush290707/ai-recruiter-india-runs.git
```

Move into the project

```bash
cd ai-recruiter-india-runs
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

```bash
python main.py
```

The generated submission file will be available at

```
outputs/submission/submission.csv
```

---

## 🧪 Testing

Run any test individually:

```bash
python tests/test_ranker.py
```

or

```bash
python tests/test_submission_generator.py
```

---

## 🛠 Technologies Used

- Python
- Sentence Transformers
- PyTorch
- scikit-learn
- NumPy
- Pandas
- python-docx

---

## 🚀 Future Improvements

- GPU acceleration
- Cross-encoder re-ranking
- Resume parsing from PDF
- Interactive recruiter dashboard
- REST API
- Explainable AI visualizations

---

## 👨‍💻 Author

**Dhanush Sai Pavan Battula**

Developed as part of the **Redrob AI Hiring Challenge**.

---

## 📄 License

This project is intended for educational and hackathon purposes.