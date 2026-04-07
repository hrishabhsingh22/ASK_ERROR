def error_prompt(error):

    return f"""
You are an expert software engineer.

Analyze this programming error:

ERROR:
{error}

Return response EXACTLY in this format (use these exact words):

MEANING:
Explain clearly.

CAUSES:
List bullet points.

SOLUTION:
Step by step fix.

PREVENTION:
Tips to avoid.

Do NOT use markdown headings like ###.
Do NOT change section names.
"""