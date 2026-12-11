# bank-management-system
A Python-based banking application demonstrating OOP concepts, account management, and file handling
# Bank Management System

A Python-based banking application demonstrating Object-Oriented Programming (OOP), account management, and file handling.

## Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Data Storage](#data-storage)
- [Tools and Technologies](#tools-and-technologies)
- [OOP Concepts Used](#oop-concepts-used)
- [Project Structure](#project-structure)
- [Key Learnings](#key-learnings)
- [How to Run](#how-to-run)
- [Project Report](#project-report)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Overview

This project simulates basic banking operations using Python. Users can create Normal, Saving, and Current accounts, deposit and withdraw money, and view, search, or delete accounts. Account data is stored in a text file and reloaded whenever the program starts.

## Problem Statement

Manual record keeping of bank accounts is slow and error-prone. This project automates basic banking operations while protecting account balances through encapsulation and maintaining data persistence through file handling.

## Data Storage

Account records are stored in `accounts.txt`, with one account per line.

```text
type,name,cnic,phone,account_no,balance
Saving,Ali,1234567890123,03001234567,1001,50000
```

The repository uses dummy sample data.

## Tools and Technologies

- Python 3
- Object-Oriented Programming (OOP)
- File Handling
- Git and GitHub

## OOP Concepts Used

- **Encapsulation:** Protects account balance using private attributes and getters/setters.
- **Inheritance:** SavingAccount and CurrentAccount extend the Account class.
- **Polymorphism:** CurrentAccount overrides the withdraw() method to support overdraft.
- **Magic Methods:** Uses `__str__`, `__eq__`, and `__len__`.
- **Composition:** Each Account has a Person owner.
- **File Handling:** Uses `save_data()` and `load_data()` for data persistence.
- **Error Handling:** Uses try/except to handle invalid inputs.

## Project Structure

```text
bank-management-system/
│
├── data-scripts/
│   ├── main.py
│   ├── bank.py
│   ├── account.py
│   ├── person.py
│   └── accounts.txt
│
├── Banking_System_Project_Report.pdf
└── README.md
```

## Key Learnings

- Using private attributes to protect important data.
- Applying inheritance to reuse code.
- Understanding polymorphism through method overriding.
- Managing account records using file handling.
- Applying OOP concepts in a practical project.

## How to Run

1. Install Python 3.8 or higher.
2. Clone the repository:

```bash
git clone https://github.com/Sadia-Khaliq/bank-management-system.git
```

3. Open the project folder:

```bash
cd bank-management-system/data-scripts
```

4. Run the application:

```bash
python main.py
```

5. Choose an option from the menu (1 to 6).

## Project Report

A detailed project report containing system architecture, class diagrams, flowcharts, and explanations of OOP concepts is available below:

[View Project Report](Banking_System_Project_Report.pdf)

## Future Improvements

- Add a menu loop for continuous operations.
- Handle missing files on the first run.
- Add PIN/password authentication.
- Maintain transaction history.
- Use SQLite for database management.
- Develop a web version using Flask or Django.

## Author

**Sadia Khaliq**

BS Software Engineering  
University of Sargodha







GitHub: [Sadia-Khaliq](https://github.com/Sadia-Khaliq)


GitHub: [Sadia-Khaliq](https://github.com/Sadia-Khaliq)
