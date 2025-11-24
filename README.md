🧮 Simple Python GUI Calculator
A robust, user-friendly desktop calculator built using Python and the Tkinter GUI toolkit. This application handles basic arithmetic operations as well as advanced functions like square roots and exponents.

✨ Features
Standard Arithmetic: Addition, subtraction, multiplication, and division.

Advanced Functions:

Calculates Square Roots (√).

Calculates Powers/Exponents (^).

Error Handling: Gracefully handles "Division by Zero" and invalid inputs without crashing.

User Interface:

Clean grid layout.

Color-coded buttons for essential actions (Green for =, Red for Clear).

Fixed window size (300x380) for a consistent experience on Windows.

🛠️ Built With
Python 3.x

Tkinter (Standard Python GUI library)

Math (Standard Python module)

🚀 How to Run
here it uses a application (e.g., an .exe file on Windows) so it can run without installing Python.
Run the following command in your terminal. This creates a single file and hides the console window.
       pyinstaller --onefile --noconsole calculator.py

📸 Screenshots
[<img width="1920" height="1119" alt="Screenshot (93)" src="https://github.com/user-attachments/assets/3dc8ef80-7ebb-4972-89b9-eedee6be1dc7" />]

[<img width="1920" height="1110" alt="Screenshot (94)" src="https://github.com/user-attachments/assets/1d50986e-647d-4cae-8dac-d27d84d211ab" />
]

📝 Code Overview
The application uses a main event loop with specific functions handling the logic:

calculate(): Parses the mathematical expression using Python's eval() method (safely handling the ^ operator conversion).

calculate_sqrt(): Uses the math library to determine square roots.

click_button(): Updates the input field dynamically.
