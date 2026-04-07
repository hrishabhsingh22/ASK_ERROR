def error_prompt(error):

    return f"""
You are a senior software engineer.

Analyze this programming error and provide:

Meaning:
(Simple explanation)

Possible Causes:
(List causes)

Fix:
(Step by step solution)

Prevention:
(How to avoid)

Error:
{error}
"""