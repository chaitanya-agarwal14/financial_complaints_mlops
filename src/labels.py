DEFAULT_CATEGORY = "Other"

CATEGORIES = (
    "Credit Reporting",
    "Debt Collection & Disputes",
    "Payments, Billing & Fees",
    "Loans & Mortgages",
    "Account Management",
    "Fraud & Security",
    DEFAULT_CATEGORY,
)

ISSUE_MAPPING = {
    # Credit Reporting
    "Incorrect information on your report": "Credit Reporting",
    "Improper use of your report": "Credit Reporting",
    "Problem with a credit reporting company's investigation into an existing problem": "Credit Reporting",
    "Incorrect information on credit report": "Credit Reporting",
    "Unable to get your credit report or credit score": "Credit Reporting",
    "Credit reporting company's investigation": "Credit Reporting",

    # Debt Collection & Disputes
    "Attempts to collect debt not owed": "Debt Collection & Disputes",
    "Written notification about debt": "Debt Collection & Disputes",
    "False statements or representation": "Debt Collection & Disputes",
    "Communication tactics": "Debt Collection & Disputes",
    "Took or threatened to take negative or legal action": "Debt Collection & Disputes",
    "Cont'd attempts collect debt not owed": "Debt Collection & Disputes",
    "Disclosure verification of debt": "Debt Collection & Disputes",
    "Threatened to contact someone or share information improperly": "Debt Collection & Disputes",

    # Payments, Billing & Fees
    "Trouble during payment process": "Payments, Billing & Fees",
    "Problem with a purchase shown on your statement": "Payments, Billing & Fees",
    "Fees or interest": "Payments, Billing & Fees",
    "Problem when making payments": "Payments, Billing & Fees",
    "Problem with a lender or other company charging your account": "Payments, Billing & Fees",
    "Other transaction problem": "Payments, Billing & Fees",
    "Problem caused by your funds being low": "Payments, Billing & Fees",
    "Trouble using your card": "Payments, Billing & Fees",
    "Charged fees or interest you didn't expect": "Payments, Billing & Fees",
    "Money was not available when promised": "Payments, Billing & Fees",

    # Loans & Mortgages
    "Dealing with your lender or servicer": "Loans & Mortgages",
    "Struggling to pay mortgage": "Loans & Mortgages",
    "Managing the loan or lease": "Loans & Mortgages",
    "Loan servicing, payments, escrow account": "Loans & Mortgages",
    "Applying for a mortgage or refinancing an existing mortgage": "Loans & Mortgages",
    "Loan modification,collection,foreclosure": "Loans & Mortgages",
    "Closing on a mortgage": "Loans & Mortgages",
    "Dealing with my lender or servicer": "Loans & Mortgages",
    "Struggling to pay your loan": "Loans & Mortgages",
    "Struggling to repay your loan": "Loans & Mortgages",
    "Problems at the end of the loan or lease": "Loans & Mortgages",
    "Getting a loan or lease": "Loans & Mortgages",

    # Account Management
    "Managing an account": "Account Management",
    "Closing an account": "Account Management",
    "Getting a credit card": "Account Management",
    "Opening an account": "Account Management",
    "Closing your account": "Account Management",
    "Account opening, closing, or management": "Account Management",

    # Fraud & Security
    "Fraud or scam": "Fraud & Security",
    "Problem with fraud alerts or security freezes": "Fraud & Security",
    "Credit monitoring or identity theft protection services": "Fraud & Security",
}


def map_issue_to_category(issue, default=DEFAULT_CATEGORY):
    if issue is None:
        return default
    cleaned = str(issue).strip()
    if not cleaned:
        return default
    return ISSUE_MAPPING.get(cleaned, default)
