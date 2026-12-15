# Android security assessment | ICT 6109

**Scope.** This is a defensive summary of Group Assignment 01, Ethical Hacking, IICT, BUET. It covers the DIVA training application in a controlled Android emulator. The report also discusses traffic protection. No third-party app artifacts, credentials, screenshots, student identifiers or raw logs are included.

**Contribution.** Saima demonstrated the logging issue and contributed to the assessment report. Storage and input handling are presented as group coursework. The repository makes no claim that she developed DIVA or published a security tool.

| Evidence in the original report | Concern | Recommended change | Acceptance criterion for a later retest |
|---|---|---|---|
| Tasks 5–6, logging | User input was visible in diagnostic output. | Keep sensitive fields out of diagnostics. Log event codes rather than payloads. | A synthetic marker is absent from release logs for success and failure paths. |
| Task 7, storage | The group reviewed handling of locally stored data. | Minimize retention and restrict access to necessary data. | Unneeded values are absent after sign-out and only documented state persists. |
| Task 8, input | The group reviewed input validation. | Enforce bounds and type checks at the data boundary. | Invalid values are rejected consistently and valid input still works. |

The acceptance criteria are proposed checks. Remediation and retesting have not been established. The original coursework remains separate from this portfolio summary.

## Why this matters

Transport protection alone cannot prevent data from appearing in a local log. A review therefore needs to consider data entry, processing, storage and diagnostics separately. A developer can remove a sensitive value from logging without losing useful operational information such as event type and outcome.
