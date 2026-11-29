# Set - 1 Insurance Policy Management System

## Description
An insurance company offers Motor, Health, and Travel policies. Each policy has its own premium calculation formula, but all policies follow a common reporting interface.

This project demonstrates Object-Oriented Programming (OOP) concepts using Python.

## Tasks

### 1. Enum
- Create a `PolicyStatus` enum.
- Include the following values:
  - DRAFT
  - ACTIVE
  - LAPSED
  - CANCELLED
- Use the enum in the policy model.

### 2. Abstraction and Encapsulation
- Create an abstract base class named `Policy`.
- Define an abstract method `calculate_premium()`.
- Implement three concrete subclasses:
  - `MotorPolicy`
  - `HealthPolicy`
  - `TravelPolicy`
- Protect the policy number using `@property`.
- Add validation for the policy number.

### 3. Runtime Polymorphism
- Create a list containing 8 policy objects.
- Use a single reporting loop to display each policy's premium.
- Demonstrate runtime polymorphism through the common `calculate_premium()` method.

### 4. Two-Dimensional Lists
- Represent monthly premium collections using a 2D list.
- Organize the collections by region and month.
- Calculate:
  - Total collection for each region (row totals).
  - Total collection for each month (column totals).

### 5. Open/Closed Principle
- Add a new `HomePolicy` subclass.
- Implement its own premium calculation.
- Add it without modifying the existing policy classes.
- Explain how this follows the Open/Closed Principle.

## OOP Concepts Covered
- Enum
- Abstraction
- Abstract Base Classes
- Inheritance
- Encapsulation
- Properties and Validation
- Runtime Polymorphism
- Two-Dimensional Lists
- Open/Closed Principle (OCP)

## Learning Outcome
Understand how to design an extensible insurance policy management system using abstraction, inheritance, encapsulation, and runtime polymorphism.

## Technologies Used
- Python 3
- Object-Oriented Programming


#  Set 2 -Car Rental Management System

## Description
A car-rental company provides Cars, Bikes, and Vans for rent. Each vehicle has a different daily rental rate and late-fee calculation rule.

This project demonstrates Object-Oriented Programming (OOP) concepts using Python.

## Tasks

### 1. Enum and Abstraction
- Create a `VehicleType` enum.
- Include:
  - CAR
  - BIKE
  - VAN
- Create an abstract base class named `Vehicle`.
- Define the following abstract methods:
  - `daily_rate()`
  - `late_fee(days)`

### 2. Inheritance and Encapsulation
- Implement three subclasses:
  - `Car`
  - `Bike`
  - `Van`
- Provide different daily rental rates and late-fee rules for each vehicle.
- Use double-underscore (`__`) prefixed attributes for:
  - Registration number
  - Mileage
- Use `@property` and setter methods to access and validate these attributes.

### 3. Composition (HAS-A Relationship)
- Create a `Customer` class.
- Create a `Rental` class.
- Associate a Vehicle object and a Customer object with the Rental class using composition.
- Calculate the total rental amount based on the number of rental days and applicable late fees.

### 4. Runtime Polymorphism
- Store current rental objects in a list.
- Use a single loop to calculate and display rental amounts for all vehicle types.
- Calculate and print the total rental revenue.

### 5. Single Responsibility Principle
- Refactor a God class that performs multiple responsibilities, including:
  - Rental management
  - Billing
  - Receipt printing
- Separate these responsibilities into independent classes.
- Explain how this refactoring follows the Single Responsibility Principle (SRP).

## OOP Concepts Covered
- Enum
- Abstraction
- Abstract Base Classes
- Inheritance
- Encapsulation
- Properties and Validation
- Composition (HAS-A)
- Runtime Polymorphism
- Single Responsibility Principle (SRP)

## Learning Outcome
Understand how to build a modular car-rental management system using OOP principles, composition, and separation of responsibilities.

## Technologies Used
- Python 3
- Object-Oriented Programming


# Hospital Visit and Billing Management System

## Description
A hospital provides Outpatient, Inpatient, and Emergency services. Each visit type follows a different billing formula but uses a common invoice format.

This project demonstrates Object-Oriented Programming (OOP) concepts using Python.

## Tasks

### 1. Enum and Abstraction
- Create a `VisitType` enum.
- Include:
  - OUTPATIENT
  - INPATIENT
  - EMERGENCY
- Create an abstract base class named `Visit`.
- Define an abstract method `calculate_bill()`.

### 2. Inheritance and Encapsulation
- Implement three concrete subclasses:
  - `OutPatientVisit`
  - `InPatientVisit`
  - `EmergencyVisit`
- Implement different billing rules:
  - Outpatient: Consultation fee.
  - Inpatient: Per-day charge.
  - Emergency: Additional surcharge.
- Expose the patient identifier through a read-only property.

### 3. Composition (HAS-A Relationship)
- Create separate `Patient` and `Doctor` classes.
- Associate Patient and Doctor objects with the Visit class using composition.
- Demonstrate the HAS-A relationship.

### 4. Runtime Polymorphism and Nested Lists
- Store different visit objects in a list.
- Produce a bill summary using a single polymorphic loop.
- Display patient details, doctor details, visit type, and bill amount.
- Use a nested list to represent department-wise monthly bill collections.
- Calculate and display monthly totals for each department.

### 5. Inheritance vs Composition
- Explain one example of inheritance being used incorrectly.
- Demonstrate why a Doctor should not inherit from a Patient.
- Provide a composition-based alternative.
- Explain the difference between IS-A and HAS-A relationships.

## OOP Concepts Covered
- Enum
- Abstraction
- Abstract Base Classes
- Inheritance
- Encapsulation
- Read-only Properties
- Composition (HAS-A)
- Runtime Polymorphism
- Nested Lists
- IS-A and HAS-A Relationships

## Learning Outcome
Understand how to design a hospital billing system using abstraction, inheritance, encapsulation, composition, and polymorphism while avoiding incorrect inheritance relationships.

## Technologies Used
- Python 3
- Object-Oriented Programming
