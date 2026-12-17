# Where the AI was wrong, and how it was corrected

**Full conversation:** [claude-code-session.md](claude-code-session.md)

**What the AI got wrong:** its first version of `can_access_screening_report()` ended with only this
comparison:

```python
return property_.landlord_account_id == actor.landlord_account_id
```

If both landlord account IDs were blank, `"" == ""` is true, so access to a screening report (SSN,
credit score) was **allowed**. The docstring says to fail closed when data is missing. The AI had
checked its code only against the seed data, which has no blank accounts, and reported that all
eight cases came out right.

**How it came up:** I asked what the function returns if the data is a different type, has special
characters or is blank. Working through that question, the AI found that its own code returned
`True` when both accounts were blank.

**How it was corrected:** I had it add a test for that case and an explicit check:

```python
if not property_.landlord_account_id:
    return False
```

**Proof:** before the fix the new test failed (`assert True is False`; 1 failed, 8 passed). After it,
all 9 access tests passed. The test is
`test_denied_when_landlord_account_is_blank_on_both_sides` in `tests/test_access_control.py`.
