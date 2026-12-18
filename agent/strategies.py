"""Strategy guidance for the agent: how to develop an algorithm for a problem.

The text returned by `strategy` is embedded into the task prompt (see `prompts.task`).
"""

# ruff: noqa: E501 - the prompts have long lines

from frontieror import Problem

# Edit this prompt to guide the agent. It is inserted into the task prompt as a value, so braces are safe to use.
STRATEGY_PROMPT = """\
1. First understand the source of the complexity of the problem. It could be:
    - finding feasible solutions are hard
    - dual bounds are weak
    - problem has too many variables or constraints
    - problem has symmetry
    - ...
2. Understand the type of the problem:
    - Continuous - LP, QP, NLP
    - Mixed-integer - MIP
    - Combinatorial
    - ...
3. Based on the above two, pick an appropriate approach. Evaluation will be based on large problems. 
At least guarantee a feasible solution and then improve as much as you can.
"""


def strategy(problem: Problem) -> str:
    """The strategy prompt for the given problem. Return different text per problem here if needed."""
    return STRATEGY_PROMPT
