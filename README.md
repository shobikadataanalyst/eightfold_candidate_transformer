# Multi-Source Candidate Data Transformer

A production-oriented candidate data transformation pipeline developed for the **Eightfold AI Engineering Internship Assignment**.

The application consolidates candidate information from multiple heterogeneous sources into a single canonical profile through parsing, normalization, conflict resolution, validation, and projection.

---

# Features

- Parse candidate data from multiple sources
  - Recruiter CSV
  - Resume (TXT)
  - GitHub JSON

- Normalize
  - Name
  - Email
  - Phone Number
  - Skills

- Merge duplicate candidate profiles

- Deterministic conflict resolution

- Confidence scoring

- Provenance tracking

- Validation

- Configuration-driven output projection

- Interactive Web Dashboard

---

# Architecture

```

Browser (Frontend)

↓

Flask Web Server

↓

Pipeline

↓

Parser Layer

↓

Normalization Layer

↓

Merge Engine

↓

Validation Layer

↓

Projection Layer

↓

Canonical JSON Output

```

---

# Project Structure

```

candidate_transformer/

├── app.py
├── main.py

├── cli/
├── config/
├── merger/
├── models/
├── normalizers/
├── parsers/
├── pipeline/
├── projection/
├── validation/

├── templates/
├── static/

├── sample_data/

├── tests/

└── README.md

```

---

# Technologies Used

- Python 3.12
- Flask
- HTML5
- CSS3
- JavaScript
- Bootstrap 5

---

# Sample Input Files

Located inside

```

sample_data/

```

Contains

```

recruiter_export.csv

resume.txt

github.json

```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/<your-github-username>/candidate-transformer.git
```

---

## Navigate to Project

```bash
cd candidate-transformer
```

---

## Install Flask

```bash
pip install flask
```

---

# Run the Application

```bash
python app.py
```

Open your browser

```

http://127.0.0.1:5000

```

---

# How to Use

1. Upload **Recruiter CSV**
2. Upload **Resume TXT**
3. Upload **GitHub JSON**
4. Click **Transform Candidate**
5. View the canonical candidate profile
6. Download the generated JSON

---

# Output

The application produces a canonical candidate profile containing

- Personal Information
- Contact Information
- Skills
- Education
- Experience
- Validation Status
- Confidence Score
- Provenance
- Downloadable JSON

---

# Pipeline Workflow

```

CSV
Resume
GitHub

↓

Parser Layer

↓

Normalization

↓

Merge Engine

↓

Validation

↓

Projection

↓

Candidate Dashboard

```

---

# Design Decisions

- Clean Architecture
- SOLID Principles
- Single Responsibility Principle
- Open/Closed Principle
- Configuration-driven Projection
- Deterministic Merge Strategy
- No Data Invention
- Missing values returned as `null`

---

# Edge Cases Handled

- Missing candidate fields
- Empty resume
- Duplicate skills
- Duplicate emails
- Invalid phone numbers
- Conflicting values across sources
- Missing GitHub profile
- Empty input files

---

# Running Tests

```bash
python -m unittest discover tests
```

---

# Future Improvements

- LinkedIn Parser
- PDF Resume Parser
- REST API
- Database Storage
- Docker Deployment

---

# Author

Shobika D

Developed as part of the **Eightfold AI Engineering Internship Assignment**.