# ⭐ Pattern Generator & Number Analyzer

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![CLI](https://img.shields.io/badge/Interface-CLI-success)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Level](https://img.shields.io/badge/Level-Beginner-orange)

</p>

<p align="center">
A <b>menu-driven Python CLI application</b> demonstrating core programming concepts such as loops, conditionals, algorithmic thinking, and structured user interaction.
</p>

<p align="center">
The project focuses on <b>clean logic design and problem-solving using Python fundamentals</b>.
</p>

---

# 📸 Project Screenshots

## ⭐ Pattern Generator

<p align="center">
<img src="PR_2.1.png" width="500">
</p>

---

## 🔢 Number Analyzer

<p align="center">
<img src="PR_2.png" width="500">
</p>

---

# ✨ Features

## ⭐ Pattern Generator

* Accepts number of rows from user
* Generates a **right-angled star pattern**
* Demonstrates **nested loop logic**

Example output:

```
*
**
***
****
*****
```

---

## 🔢 Number Analyzer

* Accepts **start** and **end** values
* Determines **Odd / Even numbers**
* Calculates the **sum of numbers in the range**

Example output:

```
Number 1 is Odd
Number 2 is Even
Number 3 is Odd
...

Sum of all numbers from 1 to 10 is: 55
```

---

# 🧠 Program Flow (Flowchart)

```mermaid
flowchart TD

A[Start Program] --> B[Display Menu]

B --> C{User Choice}

C -->|1| D[Pattern Generator]
D --> E[Enter Rows]
E --> F[Generate Pattern]
F --> B

C -->|2| G[Number Analyzer]
G --> H[Enter Start Range]
H --> I[Enter End Range]
I --> J[Check Odd / Even]
J --> K[Calculate Sum]
K --> B

C -->|3| L[Exit Program]

L --> M[End]
```

---

# ⚙️ Algorithm Diagram

```mermaid
flowchart LR

A[Input Start Range]
A --> B[Input End Range]

B --> C[Loop through numbers]

C --> D{Number % 2 == 0}

D -->|True| E[Print Even]
D -->|False| F[Print Odd]

E --> G[Add to Sum]
F --> G

G --> H{More Numbers?}

H -->|Yes| C
H -->|No| I[Print Total Sum]
```

---

# 📂 Project Structure

```
Project_2
│
├── pr_2.py
├── PR_2.png
├── PR_2.1.png
│
└── README.md
```

---

# 🛠 Technologies Used

* 🐍 Python 3
* 💻 Command Line Interface (CLI)

---

# 🧩 Python Concepts Demonstrated

This project demonstrates the following **Python fundamentals**:

* Control Flow (`if / else`)
* Iteration (`for loops`)
* Nested loops
* User input handling
* Conditional logic
* Menu-driven program design
* Basic algorithm implementation

---

# 🚀 How to Run the Project

## 1️⃣ Clone Repository

```
git clone https://github.com/harshalvora519-code/Logic_Box.git
```

---

## 2️⃣ Navigate to Project

```
cd Project_2
```

---

## 3️⃣ Run Program

```
python pr_2.py
```

---

# 📚 What This Project Demonstrates

✔ Problem solving using Python
✔ Writing structured CLI programs
✔ Basic algorithm design
✔ User interaction through terminal input
✔ Logical pattern generation

---

# 🔮 Future Improvements

Possible enhancements:

* Add **more pattern types**
* Implement **prime number detection**
* Add **average calculation**
* Add **colored terminal output**
* Convert to **GUI using Tkinter**
* Convert to **Web app using Flask**

---

# 👨‍💻 Author

**Harshal Vora**

GitHub
https://github.com/harshalvora519-code

---

# 📄 License

Open-source project available for **learning and educational purposes**.
