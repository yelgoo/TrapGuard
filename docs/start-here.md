# First contributions

Pick one row. Check [open issues](https://github.com/yelgoo/TrapGuard/issues) for a claim first.
For a new task, open an issue with the ID and your approach so others can coordinate.
Use the [local test guide](../CONTRIBUTING.md). Use invented examples, keep data on the device,
and include an English and German check for any user-facing update.

## Three open issues

- [#2 · Write a folder-sync scenario](https://github.com/yelgoo/TrapGuard/issues/2)
- [#3 · Explain import errors](https://github.com/yelgoo/TrapGuard/issues/3)
- [#4 · Restart a drill](https://github.com/yelgoo/TrapGuard/issues/4)

## Twelve independent tasks

| ID | Start here | Done when |
| --- | --- | --- |
| A1 | Studio editor, best-answer radios | Each radio and its corresponding answer can be identified as a group by a screen reader. Test keyboard navigation. |
| A2 | Studio editor, character budget | Show remaining characters for the situation field. Pasting and importing a prompt update the count without negative values. |
| A3 | Studio answer buttons | Set initial aria-pressed states on all three buttons. Keyboard selection marks only one, and importing a case clears the previous state. |
| A4 | Studio, team panel | Add an accessible description connecting the three number fields to the instructions. Verify the description in the accessibility tree. |
| B1 | Studio JSON validation | Reject duplicate choices after trimming, Unicode normalization and case folding. Preserve the active drill and show which letters conflict. |
| B2 | Studio file export | Show a local confirmation that a download was requested. Do not claim a save succeeded. Test a valid export after an error. |
| B3 | Studio print layout | Keep the decision label and first explanation together across page breaks. Check print preview with a long fictional scenario on A4 and Letter. |
| B4 | Studio JSON authoring | Add a portable JSON Schema under docs for third-party editors. Document valid and invalid samples, including best index 3 and an extra answer. |
| C1 | browser_test.py, file boundary | Generate a valid padded 65,536-byte JSON file in memory. Confirm it loads and one extra byte is rejected without losing the case. |
| C2 | browser_test.py, group session | Set counts, change answers twice, hide and reopen the tally and import a different case. Check hidden votes stay out of print and the new case starts empty. |
| C3 | test.py, deep links | Test direct loading of all six language and case combinations in fresh tabs, including browser back and forward. No external requests. |
| C4 | docs, group exercise | Write a short bilingual facilitator sheet for a split vote. Include a tie, a request for evidence and a second vote with invented counts. |

A small focused change is enough. No production incidents, personal details, analytics or new dependencies are needed.
