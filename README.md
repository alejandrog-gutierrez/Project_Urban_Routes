# 🧪 Urban Routes – End-to-End UI Test Automation

---

## Project Overview

This project focuses on validating the **core taxi booking flow** of Urban Routes, a web application for route planning and ride requests.

The automation suite simulates a complete user journey—from route setup to driver assignment—to ensure that the main business-critical workflow behaves correctly under normal conditions.

---

## 🎯 Objective

To design and implement an automated test suite using Selenium WebDriver and Python that verifies the stability and correctness of the end-to-end booking process.

---

## 🧠 Testing Strategy

The primary focus was the **happy path**, as it represents the main business-critical flow. Any failure in this sequence would prevent users from successfully completing a booking.

The test flow includes multiple dependent steps (route → service selection → phone verification → payment → extras → request), making **state transitions and data persistence** key validation points.

### Key priorities:
- End-to-end flow completion
- UI state changes after each interaction
- Data persistence across steps
- Handling dynamic elements (modals, delayed UI updates)

Negative scenarios and edge cases were not prioritized in this iteration in order to first establish a stable baseline of the main flow.

---

## 🔗 Flow Dependencies

The booking process includes several dependent interactions:

- A payment method cannot be added without prior phone verification  
- The “link” button in the payment modal activates only after the CVV field loses focus  

These dependencies required:
- Explicit waits for synchronization  
- Simulation of real user behavior (e.g., focus changes using TAB or clicks)

This reflects real-world UI behavior, where element availability depends on user interaction rather than static presence.

---

## 🚧 Out of Scope

The following scenarios were intentionally excluded:

- Invalid or malformed input data (e.g., incorrect phone or card details)  
- Payment failure scenarios  
- Network or timeout issues  
- Multi-user scenarios  
- Performance testing  

This allowed the project to stay focused on validating the stability of the main user journey.

---

## 🧪 Test Coverage

The automated tests validate the full booking workflow:

### Route Configuration
- Set pickup and destination  

### Service Selection
- Select Comfort tariff  

### User Verification
- Enter phone number  
- Handle confirmation code  

### Payment Setup
- Add credit card details  
- Validate input behavior  

### Trip Customization
- Add driver message  
- Select extras:
  - Blanket and napkins  
  - Ice cream (2 units)  

### Trip Request
- Request taxi  
- Wait for driver assignment  

---

## ⚙️ Implementation Highlights

- **Page Object Model (POM):** Separation of locators, actions, and tests for maintainability  
- **Explicit Waits:** Improved stability when handling dynamic UI elements  
- **Reusable Methods:** Encapsulated interactions for cleaner test logic  
- **Test Data Separation:** Centralized configuration in `data.py`  

---

## ⚠️ Challenges

One of the main challenges was identifying **stable locators in a dynamic UI**, where elements frequently changed state.

To address this:
- Different locator strategies were evaluated  
- Explicit waits were used to ensure element readiness  
- Priority was given to reliability over simplicity  

---

## 📈 Improvements / Future Work

- Expand coverage to negative and edge case scenarios  
- Improve locator resilience  
- Refactor wait logic into reusable utilities  
- Introduce broader test data variation  

---

## 🛠️ Tech Stack

- Python  
- Selenium WebDriver  
- Pytest  
- Git / GitHub  

---

## ▶️ How to Run
## ▶️ How to Run

##bash
git clone https://github.com/alejandrog-gutierrez/Project_Urban_Routes.git
pip install selenium
python main.py

##👤 Author

Alejandro Gutiérrez
QA Automation (Junior)
