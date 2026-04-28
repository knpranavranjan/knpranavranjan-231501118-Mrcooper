Problem statement
An insurance company system that manages policy lifecycle from application to claim settlement.Customers apply for policies, which are evaluated by underwriters based on risk and coverage.Approved policies are activated after premium payment and allow claim processing during validity.The system also handles exceptions like high-risk rejection, duplicate claims, and policy lapse


Insurance Policy Management System (Flask)
A minimal web-based Insurance Policy Management System built using Python Flask + HTML.  
It simulates real-world insurance workflows including policy application, underwriting, premium calculation, and claims processing.



Features
## Customer
- Apply for insurance policy
- Submit personal details, coverage amount, and pre-existing conditions

##  Underwriter
- Approve or reject applications
- View calculated premium

## Claims System
- Raise insurance claims
- Prevent duplicate claims
- Handle policy expiry cases

## System Logic
- Automatic premium calculation:
Base Premium = Coverage × 0.5%
Age Factor:
18–35 → 0x
36–50 → 0.5x
51–60 → 1x
61+ → 2x
Pre-existing conditions → +₹500 per condition
- Policy activation after approval
- Claim validation rules

## Exception Handling

- Missing KYC → Application rejected
- High risk → Underwriter rejection
- Policy lapsed → Claim blocked
- Duplicate claim → Prevented
- Claim exceeds coverage → Auto capped


## Tech Stack

- Python 3
- Flask (Backend)
- HTML (Frontend)
- Jinja2 Templates

 Project Structure
insurance-app/
│
├── main.html # UI dashboard
└── ins.py    # Flask backend logic
└── ins.css   # UI dashboard


##  How to Run

## 1. Install Flask
```bash
pip install flask
python main.py
http://127.0.0.1:5000

Workflow
Customer applies for policy
System calculates premium
Underwriter approves/rejects
Policy is created if approved
Customer raises claims
System validates claims
Policy expires → renewal reminder (conceptual)

Purpose
This project demonstrates:
Basic insurance workflow simulation
Flask routing and form handling
Business logic implementation in backend
Minimal full-stack integration
 
UI Preview 
Simple dashboard with:
Apply Policy Form
Underwriter Controls
Claim Submission Section
Status Output Display

Future Improvements
Add database (MongoDB / SQLite)
Role-based login system
Separate dashboards for actors
Real-time claim tracking
Payment gateway integration# knpranavranjan-231501118-Mr-Cooper-
# knpranavranjan-231501118-Mr-Cooper-
# knpranavranjan-231501118-Mrcooper
