# 🏥 Medical Triage CLI Automator / Automatizador de Triaje Médico

**Author:** Ernesto Rocha
**Industry:** HealthTech & Pharmaceuticals

## 🇺🇸 English

### Description
This project is a Command Line Interface (CLI) script designed to automate the triage process in a hospital's emergency room. It evaluates incoming patient data against specific medical business rules and automatically routes them to either the "Shock Room" (high priority) or the "Waiting Room" (low priority).

### Technologies Used
* **Language:** Python 3.x
* **Core Concepts:** Advanced Data Structures (Lists of Dictionaries), Functions, Control Flow (If/Else), and Iteration (For loops).

### Key Findings / Logic
The script successfully isolates the evaluation logic into a reusable function. A patient is flagged as "High Priority" if:
1. They present a severe symptom (`sintoma_grave == True`).
2. **OR** they are a senior citizen (`edad >= 65`).

### How to Run the Script
1. Clone this repository to your local machine.
2. Run the script using Python:
   ```bash
   python triage_system.py
