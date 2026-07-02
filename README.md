# 🤖 Redrob AI Ranker

> An AI-powered candidate ranking system developed for the **Redrob AI Hiring Challenge**. The system intelligently ranks candidates for a given job description using a hybrid AI scoring pipeline that combines semantic similarity, rule-based evaluation, behavioral analysis, consistency checks, and feature engineering.

---

# 📌 Overview

Recruiters often spend hours manually screening resumes. This project automates that process by ranking candidates according to their relevance to a given job description.

The system leverages Natural Language Processing (NLP), feature engineering, and explainable AI techniques to produce an accurate, transparent, and reproducible ranking of candidates.

---

# ✨ Features

- ✅ Semantic Similarity using Sentence Transformers
- ✅ Hybrid AI + Rule-Based Ranking
- ✅ Feature Engineering
- ✅ Behavioral Analysis
- ✅ Consistency Analysis
- ✅ Recruiter Signal Integration
- ✅ Explainable Candidate Ranking
- ✅ Submission CSV Generator
- ✅ Modular Architecture
- ✅ Unit Tests
- ✅ Production-ready Project Structure

---

# 🏗 Project Architecture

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
Submission Generator
        │
        ▼
submission.csv
```

---

# 📂 Project Structure

```
Redrob-AI-Ranker/
│
├── core/
│   ├── behavior_engine.py
│   ├── consistency_engine.py
│   ├── embedding_cache.py
│   ├── feature_engineering.py
│   ├── hybrid_scorer.py
│   ├── job_parser.py
│   ├── loader.py
│   ├── ranker.py
│   ├── reason_generator.py
│   ├── rule_engine.py
│   ├── semantic_engine.py
│   └── submission_generator.py
│
├── data/
├── models/
├── outputs/
├── submission/
├── tests/
├── ui/
├── utils/
│
├── app.py
├── main.py
├── config.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📁 Dataset

This project **does not include the competition dataset** due to its size.

Before running the project, create a **`data/`** directory (if it does not already exist) and place the following files inside it:

```
data/
├── candidates.jsonl
└── sample_submission.csv
```

Where:

- **`candidates.jsonl`** → Candidate dataset provided by the competition.
- **`sample_submission.csv`** → Sample submission format provided by the organizers.

> **Note:** These files are intentionally excluded from the GitHub repository via `.gitignore`.

---

# 🧠 Ranking Pipeline

The final candidate score is computed using a hybrid scoring model.

```
Final Score =
45% Semantic Similarity
25% Rule Engine
15% Behavioral Analysis
10% Consistency Analysis
 5% Feature Bonus
```

The resulting scores are normalized before generating the final submission.

---

# 🔍 Scoring Components

## Semantic Engine

Uses Sentence Transformers to measure semantic similarity between the candidate profile and the job description.

---

## Rule Engine

Evaluates:

- Technical Skills
- Experience
- Education
- Work Mode
- Notice Period
- Domain Match

---

## Behavioral Engine

Analyzes candidate behavior using:

- Recruiter Response Rate
- GitHub Activity
- Open-to-Work Status
- Profile Views
- Profile Completeness

---

## Consistency Engine

Checks consistency across:

- Skills
- Experience
- Career History
- Recruiter Signals

---

## Feature Engineering

Transforms raw candidate data into structured features for downstream scoring.

---

# 📊 Output

The generated submission contains:

| Column | Description |
|---------|-------------|
| candidate_id | Candidate Identifier |
| rank | Final Rank |
| score | Normalized Confidence Score |
| reasoning | Short explanation of the ranking |

Example:

| candidate_id | rank | score | reasoning |
|---------------|------|--------|-----------|
| CAND_0000031 | 1 | 1.0000 | ML Engineer; 6.2 yrs; Python; FAISS |

---

# ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/dhanush290707/ai-recruiter-india-runs.git
```

Navigate into the project:

```bash
cd ai-recruiter-india-runs
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Project

Execute:

```bash
python main.py
```

The generated submission will be saved at:

```
outputs/submission/submission.csv
```

---

# 🧪 Running Tests

Example:

```bash
python tests/test_ranker.py
```

or

```bash
python tests/test_submission_generator.py
```

---

# 🛠 Technologies Used

- Python
- Sentence Transformers
- PyTorch
- Scikit-learn
- NumPy
- Pandas
- python-docx

---

# 🚀 Future Improvements

- GPU Acceleration
- Cross-Encoder Re-ranking
- Resume Parsing from PDF
- Interactive Recruiter Dashboard
- REST API
- Explainable AI Visualizations
- Multi-job Ranking Support

---

# 👨‍💻 Author

**Dhanush Sai Pavan Battula**

Developed as part of the **Redrob AI Hiring Challenge**.

---

# 📄 License

This project is intended for educational and hackathon purposes.