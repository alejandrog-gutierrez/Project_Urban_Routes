# Urban Routes – End-to-End UI Test Automation (Selenium, Python)

## Project Overview

This project contains automated UI tests for **Urban Routes**, a web application that allows users to plan routes and request taxi services within a city.

The goal of this project is to validate the **complete taxi booking workflow** using automated tests built with **Selenium WebDriver and Python**.

The tests simulate real user behavior and verify that key features of the platform work correctly, including route configuration, service selection, user input validation, payment setup, and trip request.

---

## Key Skills Demonstrated

- **Selenium WebDriver (Python)** – Developed automated UI tests for a web-based ride booking application.
- **End-to-End Test Automation** – Automated the full taxi request workflow including route configuration, service selection, user authentication, payment method setup, and trip request.
- **Page Object Model (POM)** – Structured test automation using a modular design pattern to improve maintainability and code readability.
- **UI Synchronization with Explicit Waits** – Implemented `WebDriverWait` and Expected Conditions to handle dynamic UI elements and improve test stability.
- **Automated Form Interaction** – Tested user input fields such as phone number verification, confirmation codes, and driver message fields.
- **Payment Workflow Testing** – Automated credit card data entry and validation during the booking process.
- **Dynamic UI Element Testing** – Automated interactions with toggles, counters, and modal components.
- **Test Data Separation** – Organized configuration and test data in a dedicated module (`data.py`) to improve test maintainability.
- **Assertions for Functional Validation** – Implemented automated validations to confirm correct system behavior during each step of the workflow.
- **Version Control with Git & GitHub** – Managed project versioning and repository structure.

---

## Tech Stack

- **Python**
- **Selenium WebDriver**
- **PyCharm**
- **Git**
- **GitHub**

---

## Test Coverage

The automated tests validate the following user workflow:

### Route Configuration
- Set pickup location
- Set destination

### Taxi Service Selection
- Select **Comfort** service

### User Authentication
- Enter phone number
- Handle confirmation code verification

### Payment Method
- Add credit card details
- Validate card input fields

### Trip Configuration
- Add message for the driver
- Add additional trip options:
  - Blanket and napkins
  - Ice cream (2 units)

### Trip Request
- Request taxi
- Wait for driver assignment

---

## Testing Concepts Demonstrated

- **UI Test Automation**
- **Page Object Model (POM)**
- **Explicit Waits for UI synchronization**
- **End-to-End Functional Testing**
- **Automated UI interactions**
- **Assertions for validation of expected behavior**

---

## Project Structure


urban-routes-selenium-tests

data.py
main.py
README.md


**data.py** – Contains test data and configuration values such as URL, phone number, and payment information.

**main.py** – Contains automated test cases and page interaction methods using Selenium.

**README.md** – Project documentation.

---

## How to Run the Tests

### 1. Clone the repository


git clone https://github.com/alejandrog-gutierrez/Project_Urban_Routes.git


### 2. Install dependencies


pip install selenium


### 3. Run the tests


python main.py


Selenium will automatically open the browser and execute the automated tests.

---

## Author

**Alejandro Gutiérrez**

QA Automation student at **TripleTen**.

This project was developed as part of the **TripleTen QA Automation training program** and demonstrates practical experience with Selenium-based UI test automation and end-to-end testing of a web application.
