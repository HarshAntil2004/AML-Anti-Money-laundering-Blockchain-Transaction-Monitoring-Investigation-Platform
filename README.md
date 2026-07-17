# AML-Anti-Money-laundering-Blockchain-Transaction-Monitoring-Investigation-Platform

## Overview

## Abstract

This project presents an **Anti-Money Laundering (AML) System using Blockchain Technology** designed to improve the detection and investigation of suspicious financial transactions. Money laundering is a significant financial crime in which illegally obtained funds are processed through multiple transactions to disguise their origin and appear legitimate. As digital financial transactions continue to grow, traditional AML systems face challenges such as limited transparency, delayed detection, and difficulty identifying complex laundering patterns.

To address these issues, the proposed system leverages **blockchain technology** to provide a secure, transparent, and tamper-resistant environment for recording financial transactions. Every transaction is stored within a block and cryptographically linked to previous blocks using hash functions, ensuring data integrity, immutability, and complete traceability of funds across the network.

The platform focuses on detecting common money laundering techniques, including **layering**, where funds are transferred through multiple accounts in rapid succession, and **transaction rings**, where money circulates among a group of accounts in cyclic patterns. A **heuristic-based detection approach** is employed to analyze transaction behavior and efficiently identify suspicious activities.

The system is implemented using **Python** for blockchain simulation and backend logic, with **FastAPI** providing RESTful API services. **Swagger UI** is integrated for testing and interacting with the application's endpoints. Various transaction scenarios are simulated to evaluate the system's effectiveness, demonstrating its ability to detect suspicious transaction patterns with good accuracy and performance.

Overall, this project demonstrates how blockchain technology can strengthen Anti-Money Laundering systems by enhancing transparency, security, and detection efficiency. Although the implementation is simulation-based, it establishes a strong foundation for future enhancements, including the integration of machine learning techniques, advanced analytics, and deployment within real-world financial ecosystems.


---

## Features

- Blockchain transaction monitoring
- Wallet address investigation
- Transaction history analysis
- Suspicious transaction detection
- AML-focused investigation workflow
- Interactive user interface
- Data visualization and reporting
- Blockchain forensic analysis

---

## Technologies Used

- Python 3.12
- Streamlit
- Pandas
- NumPy
- Requests
- Plotly / Matplotlib (if applicable)
- Blockchain APIs
- Other dependencies listed in `requirements.txt`

---

## Project Structure

```
AML-Anti-Money-Laundering-Blockchain-Transaction-Monitoring-Investigation-Platform/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── assets/
├── data/
├── modules/
└── ...
```

---

# Getting Started

## Prerequisites

Before running the project, make sure you have:

- Python **3.12**
- Git

You can verify your Python version:

```bash
python --version
```

Expected output:

```
Python 3.12.x
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/HarshAntil2004/AML-Anti-Money-laundering-Blockchain-Transaction-Monitoring-Investigation-Platform.git
```

Move into the project directory:

```bash
cd AML-Anti-Money-laundering-Blockchain-Transaction-Monitoring-Investigation-Platform
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
```

### macOS / Linux

```bash
python3.12 -m venv venv
```

---

## 3. Activate the Virtual Environment

### Windows (Command Prompt)

```cmd
venv\Scripts\activate.bat
```

### Windows (PowerShell)

```powershell
.\venv\Scripts\activate.ps1
```

### macOS / Linux

```bash
source venv/bin/activate
```

Once activated, your terminal should show:

```
(venv)
```

---

## 4. Install Dependencies

Upgrade pip first:

```bash
pip install --upgrade pip
```

Install all required packages:

```bash
pip install -r requirements.txt
```

---

## 5. Run the Application

Run the main application:

```bash
python app.py
```

If this project uses Streamlit instead, run:

```bash
streamlit run app.py
```

---

## 6. Deactivate the Virtual Environment

When you're finished:

```bash
deactivate
```

---

# Requirements

All required Python packages are listed in:

```
requirements.txt
```

Install them anytime with:

```bash
pip install -r requirements.txt
```

---

# Virtual Environment

The `venv/` folder is intentionally **not included** in this repository.

Each user should create their own virtual environment using the setup instructions above.

---

# .gitignore

The following files/folders should be ignored by Git:

```gitignore
venv/
.venv/
__pycache__/
*.pyc
.env
```

---

# Screenshots

You can add screenshots of:

- Dashboard
- Wallet Analysis
- Transaction Monitoring
- Investigation Report
- Risk Analysis

Example:

```
screenshots/dashboard.png
```

---

# Future Improvements

- Machine Learning-based anomaly detection
- Real-time blockchain monitoring
- Multi-chain support
- Wallet risk scoring
- Automatic report generation
- Graph-based transaction visualization
- API integration with blockchain intelligence services

---

# Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# License

This project is intended for educational and research purposes.

---

# Author

**Harsh Antil**

GitHub:
https://github.com/HarshAntil2004

---

## Disclaimer

This project is intended for educational, research, and demonstration purposes only. It should not be considered a replacement for professional blockchain forensic or regulatory compliance tools.
