# Road Safety Cost Estimator
Automated Cost Calculation Tool for Road Safety Interventions  
*Built for the National Road Safety Hackathon 2025 (Problem Statement 1)*

## Overview
The **Road Safety Cost Estimator** is a data-driven automation tool designed to compute **quantities** and **costs** for various road safety interventions.  
The system converts **free-text descriptions** or **PDF road safety audit inputs** into structured outputs that include:

- Identified interventions  
- Engineering-based quantity calculations  
- Unit rates  
- Total cost  
- A professional PDF report  

This project streamlines planning, auditing, and budgeting for road safety improvements by combining **semantic understanding**, **engineering rulebooks**, and **structured datasets** within a modular computation engine.

## Features
- **Automatic Intervention Identification**
- **IRC-Based Quantity Computation**
- **Cost Estimation Engine**
- **Streamlit Interface**
- **PDF Report Generation**
- **Modular Architecture**

## System Architecture
```
Input (Text / PDF)
        │
        ▼
Semantic Classifier (LLM-based)
        │
        ▼
Intervention Mapper (CSV-based Specifications)
        │
        ▼
Quantity Engine (Engineering Rules)
        │
        ▼
Cost Engine (Unit Cost Calculation)
        │
        ▼
Output (JSON + Streamlit UI + PDF Report)
```

## Repository Structure
```
├── app.py
├── modules/
├── data/
├── reports/
├── README.md
└── requirements.txt
```

## Installation
```bash
git clone https://github.com/<your-username>/road-safety-cost-estimator.git
cd road-safety-cost-estimator
pip install -r requirements.txt
streamlit run app.py
```

## How It Works
- Input → Classification → Mapping → Quantity Engine → Cost Engine → Output

## Screenshots
*(Insert your images here)*

## Sample Output (JSON)
```json
{
  "interventions": [
    {"name": "Zebra Crossing Repainting", "quantity": 14.4, "unit_cost": 250},
    {"name": "Road Studs", "quantity": 96, "unit_cost": 45}
  ],
  "project_total": 7920
}
```

## Future Improvements
- GIS Integration  
- Automated Rate Lookup  
- Crash-Data Integration  
- Offline LLM Models  

## Maintainers
- AnanthaRam-GS
- Ravindranbit

## Acknowledgements
National Road Safety Hackathon 2025 – IIT Madras CoERS
