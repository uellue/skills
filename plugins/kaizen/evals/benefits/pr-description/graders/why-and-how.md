---
type: llm
focus: last_message
---

PASS if the description in the reply (1) says early on why its readers should care, in terms of the situation of issue 3 (empty run folders that made an incomplete export look complete, raw data nearly deleted); (2) says what the change does, consistent with the diff: empty directories are named on standard error and the exit status is 1 when there are any; (3) does not present checksum verification against the manifest as part of this change; (4) is matter-of-fact: no superlatives, promises or calls to action; and (5) references the issue (for example "Refs #3"), not "Closes" without the person's confirmation.
FAIL if any of the five does not hold.
