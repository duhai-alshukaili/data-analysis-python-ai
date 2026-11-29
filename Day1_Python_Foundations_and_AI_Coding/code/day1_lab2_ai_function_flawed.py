"""
Day 1 - Lab 1.2: Test the AI's Function -- THE AI-GENERATED (FLAWED) VERSION
Course: Data Analysis with Python and AI  |  UTAS-Ibri, October 2026

Scenario
--------
A researcher asked an AI assistant:

    "Write a Python function that takes a list of survey responses
     (strings) and returns the average as a float."

Below is a typical first answer from an AI coding assistant, pasted
verbatim, together with the AI's own demonstration. Notice that the
AI's example uses perfectly clean input -- so the demo "proves" the
function works. Your job in this lab is to test it against the kind
of input real survey exports actually contain, and to document every
case where it breaks or silently misbehaves.

DO NOT fix the function yet. First, break it. The reference version
(after the class discussion) is in: day1_lab2_ai_function_reference.py

Edge cases to try (from the lab sheet), for example:
    average_responses(["4", "5", "N/A", "3"])     -> crash?
    ......                                         -> crash?
    ......                                         -> crash?
    ......                                         -> crash?
    ......                                         -> crash?
"""


# ----------------------------------------------------------------------
# AI-GENERATED CODE (verbatim, unreviewed) -- typical assistant output
# ----------------------------------------------------------------------
def average_responses(responses):
    """Return the average of a list of survey responses."""
    total = 0
    for r in responses:
        total = total + float(r)      # assumes every response converts
    return total / len(responses)     # assumes the list is never empty


# The AI's own demonstration -- clean, happy-path input only:
if __name__ == "__main__":
    scores = ["4", "5", "3", "4", "5"]
    print("Average:", average_responses(scores))   # -> Average: 4.2
    # Looks correct! But what did the AI silently assume about the data?
