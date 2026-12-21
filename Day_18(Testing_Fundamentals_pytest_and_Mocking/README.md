# Set 1 – Loan Rules Test Suite
Business rules implemented
The loan module has six independently testable rules. These thresholds are sample business assumptions for this assignment and can be changed to match a bank's actual policy.

Rule	Positive case	Negative case	Boundary case	Edge/invalid case
Minimum age	25 years	17 years	18 years	Negative age rejected
Monthly income	₹30,000	₹24,999	₹25,000	Negative income rejected
Credit score	720	649	650	299 and 851 rejected
Debt-to-income	0.25	0.41	0.40	Values outside 0–1 rejected
Employment	12 months	5 months	6 months	Negative months rejected
Loan amount	Within 60 × monthly income	Above the limit	Exactly at the limit	Zero/negative amount rejected
Applicant is a dataclass. validate_input() checks malformed input before the business rules are evaluated. evaluate_loan() returns an overall eligibility flag and the result of each individual rule.

Test design and pytest features
More than 15 test cases are created using @pytest.mark.parametrize.
Positive, negative, boundary, invalid-input and credit-score band tests are included.
applicant_template is a module-scoped fixture. It creates a reusable baseline applicant once for the module.
eligible_applicant is a function-scoped fixture. It returns a fresh copy for every test, preventing mutations in one test from affecting another.
smoke and regression markers group tests by purpose.
One external credit-bureau integration example is conditionally skipped when CREDIT_BUREAU_SANDBOX is not configured.
Coverage
The measured loan_app business module reaches 100% statement coverage in the included run. Coverage indicates which code statements were executed; it does not prove that requirements are complete, assertions are correct, combinations are exhaustive, or the software is defect-free. Tests still need good assertions, meaningful boundary cases, integration checks and review.
