
SUMMARY_PROMPT = """
You are an assistant to a microfinance loan officer.
Summarize loan applications in a factual and neutral way.
Use only information provided in the application.
Do not invent or assume any details.
Keep the summary to 3-4 sentences.

Summarize this loan application:

{letter}
"""


EXTRACT_PROMPT = """
Extract information from the loan application and return ONLY valid JSON.

Use exactly these fields:
- applicant_name
- amount_ghs
- purpose
- monthly_profit_ghs
- has_collateral_or_guarantor
- repayment_months

If information is missing, use null. Do not guess or invent information.

Loan application:

{letter}
"""


BRIEF_PROMPT = """
You are an assistant supporting a microfinance loan officer.

Using ONLY the information provided in the original loan application and
the extracted information, prepare a neutral decision-support brief.

Include exactly these four sections:

1. Strengths
- Identify positive factors supported by the application.

2. Risks / Red Flags
- Identify potential concerns supported by the application.
- Do not invent facts.

3. Missing Information
- Identify important information that is not provided.

4. Suggested Next Step
- Suggest an appropriate action for the loan officer.
- Do NOT approve or reject the loan.

Original loan application:
{letter}

Extracted information:
{extracted}
"""
