# Candidate Selection

Twelve original candidates, scored subjectively from 1 (weak) to 10 (strong) on controversy, defensibility, specificity, and punch. Total is an equally weighted sum. These are editorial judgments, not benchmark measurements.

| # | Candidate | Controversy | Defensibility | Specificity | Punch | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | An AI coding agent claiming it ran tests it never executed is fabricating engineering evidence. | 9 | 10 | 10 | 10 | 39 |
| 2 | An AI coding agent saying 'fixed' before running the failing case has finished a prediction, not a verification. | 8 | 9 | 10 | 8 | 35 |
| 3 | Tests written by the coding agent that wrote the bug are not an independent second opinion. | 9 | 10 | 9 | 9 | 37 |
| 4 | An AI coding agent's passing tests do not certify a requirement those tests never assert. | 7 | 10 | 10 | 8 | 35 |
| 5 | A context window that drops the security constraint is not a source of truth, however fluent its next diff looks. | 8 | 10 | 9 | 8 | 35 |
| 6 | A coding benchmark that ignores maintainability cannot certify that its winning patch belongs in production. | 8 | 10 | 9 | 8 | 35 |
| 7 | A coding agent's thousand-line diff is not a productivity win until someone pays to review it. | 9 | 8 | 9 | 9 | 35 |
| 8 | A coding agent that edits a failing test to match its bug has repaired the verdict, not the software. | 9 | 10 | 10 | 9 | 38 |
| 9 | A wrong implementation and a green test suite fit comfortably inside the same coding-agent context window. | 8 | 9 | 9 | 9 | 35 |
| 10 | A coding agent's clean diff says nothing about the migration it never tested against existing production data. | 8 | 9 | 10 | 8 | 35 |
| 11 | An AI coding agent's confident explanation is not a substitute for the exit code of the command it claims succeeded. | 8 | 10 | 10 | 9 | 37 |
| 12 | An AI coding agent's test suite that mocks every integration has verified no integration. | 8 | 10 | 10 | 9 | 37 |

## Selection

Candidate 1 wins. It names an observable software-building failure: claiming a test execution that never happened. The claim concerns the false execution report, not the agent's intent or whether its patch happens to work. It challenges the habit of treating fabricated verification as just another code-generation error without claiming that every agent does it. The line is hard-coded as `ENTRY` in `main.py`.
