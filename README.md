# Password Security Checker

## Project Overview
Password Security Checker is a beginner-friendly Python project that checks the strength of a password based on different character types. The program allows a user to enter a password securely, then analyses the password and provides feedback on its strength.
This project was created to demonstrate basic cyber security awareness, Python programming skills, and an understanding of why strong passwords are important for protecting accounts and systems.

## Features 
- It uses a secure password input by using Python's `getpass` module
- Checks for uppercase and lowercase letters
- Checks for digits
- Checks for white spacing
- Checks for special characters
- It will then give the password a strength score
- It will provide the user with feedback such as:
  - Very weak
  - Weak
  - Moderate
  - Strong
  - Very strong
- Allows the users to check multiple passwords in a single session

## Why This Project Is Relevant To Cyber Security
The reason why this project is relevant for cycber security is because passwords are one of the most common methods that are used to protect users accounts. If the users passwords are weak it can make the system more vulnerable to brute-force attacks, dictonary attacks, and unauthorised access. 
This project shows an understanding of security principles by checking if the users password includes a mixture of different character types. It also demonstrates how simple security tools can be created using python. 

## Technologies Used
- Python
- `string` module
- `getpass` module

## How The Program Works
Firstly the program will ask the user if they want to check their password. If the users chooses "y" they will be prompted to input their chosen password securely.
Once this has been done the program will then count how many of the following character types are included:

- Lowercase letters
- Uppercase letters
- Numbers
- Whitespace characters
- Special characters

A strength score will then be calculated based on the variety of the characters used in the password. The higher the score, the stronger the password.

## How To Run The Project
1. make sure than Python is installed on your computer.
2. Download this repository
3. Open project folder in a terminal or command prompt.
4. Run Python file. 
