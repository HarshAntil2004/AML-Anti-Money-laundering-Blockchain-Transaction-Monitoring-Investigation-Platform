# AML-Anti-Money-laundering-Blockchain-Transaction-Monitoring-Investigation-Platform

## Overview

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

screenshots of:

- Swagger UI : <img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/4036bb47-92ca-4fde-a394-7a0cc905c044" /> , <img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/dabdd4e3-9663-4eff-86b0-52ce18ffd57a" /> 
- Dashboard :  <img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/722aa936-0071-46df-bead-0dc51f952e5f" /> , <img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/b13d1c9a-d5bd-43cc-95e1-964297fd708c" />
- Wallet Analysis : <img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/a581f75a-31a3-43f1-a866-bd2c18dd8331" />
- Transaction Monitoring/Wallet Flow Tracing : <img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/5ba2473a-f728-4ee8-b851-99aed7005964" />
- SAR Report : <img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/51663bbd-02ee-4682-81ce-7ce900dd9977" /> , <img width="1014" height="404" alt="image" src="https://github.com/user-attachments/assets/c09d517a-2a53-4677-8adf-9bc61befcc7c" />
- Laundering Rings detection : <img width="980" height="1416" alt="image" src="https://github.com/user-attachments/assets/b5a06e2f-284c-4a69-ac43-a6700d4db1a0" />
- Layering detection : <img width="980" height="1416" alt="image" src="https://github.com/user-attachments/assets/bc13c15e-80b5-40b3-95b9-e22b7c152ee1" />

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

This project is a prototype and proof-of-concept implementation of a Blockchain-based Anti-Money Laundering (AML) monitoring system. It is not intended for deployment in production or real-world financial environments in its current state.

While the platform successfully demonstrates blockchain transaction monitoring and heuristic-based detection of suspicious activities such as layering and transaction rings, it has been developed primarily for educational, research, and demonstration purposes.

Current Limitations
The blockchain is a simulated implementation and does not connect to live blockchain networks.
Detection logic is based on heuristic rules rather than advanced machine learning or AI models.
The system has not been optimized for high transaction throughput, scalability, or real-time monitoring required by enterprise-grade financial systems.
Security, fault tolerance, and regulatory compliance features necessary for production deployment are not fully implemented.
The platform has not been validated against real-world financial datasets or integrated with banking infrastructure.
Future Scope

This project serves as a foundation for a real-world Blockchain AML Monitoring Platform. 

# Future enhancements may include:

Integration with live blockchain networks (Bitcoin, Ethereum, Hyperledger, etc.)
Machine Learning and AI-based anomaly detection
Real-time transaction monitoring and alerting
Graph analytics for identifying complex laundering networks
Risk scoring and automated compliance reporting
Integration with KYC/AML compliance systems
Cloud deployment with scalable microservices architecture

This repository should be considered a prototype that demonstrates the feasibility of using blockchain technology for Anti-Money Laundering investigations and provides a strong starting point for future research and production-grade development.
