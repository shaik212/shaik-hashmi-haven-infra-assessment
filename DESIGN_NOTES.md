# Design Notes

## B2 — idempotency key

State exactly what key your `cost_tag_check.py` uses to decide a plan has already been
checked/reported on. Use the word "idempotency" in your explanation.

The idempotency key is the pair **(plan file contents, resource `address`)**.

- **Plan contents:** the check stores nothing between runs, so it doesn't remember or skip plans
  it has already seen. It recomputes the result from the plan each time, and the same contents
  always give the same output and exit code.
- **Resource `address`:** within a run, findings are keyed by `address`, which Terraform keeps
  unique per resource instance. Each resource is reported at most once.

The alternative was to save a hash of each checked plan and skip it next time. I avoided that
because a lost or stale record could hide a failure or change the result on a rerun.

## B3 — MCP wrapper

Which MCP transport did you use, and why? What can your tool access, and how did you limit
that? What input does it read that you don't control, and how do you handle it?

**Transport:** stdio. The tool reads local plan files for one user, so the client can start it as a
subprocess. There is no open port and no authentication to manage. HTTP would make sense if
several people shared one server.

**Access:** the one tool, `check_plan`, only reads files. It doesn't write, run commands, or call
AWS or Terraform. Paths are resolved first (including `..` and symlinks) and must be `.json` files
under the repo root, or under `HAVEN_PLAN_ROOT` if it is set. This is a check in the code, not a
sandbox: the process still runs with the user's own permissions.

**Input I don't control:** the path and the plan's contents.

- The path is checked as above, and files over 50 MB are refused.
- The plan is parsed as JSON and never executed. Malformed plans return a short error that
  doesn't include the file's contents, because plans can contain secrets.
- Resource addresses go back to a model, and a `for_each` key could contain text written as a
  prompt injection. The tool returns only addresses, as structured data, and its description says
  to treat them as data. That lowers the risk but doesn't remove it.

## Any other decision with a non-obvious alternative

**Blank landlord accounts are denied explicitly.** The obvious access check is just
`property.landlord_account_id == actor.landlord_account_id`. But two blank IDs are equal, so bad
data on both sides would have allowed access to a screening report. I deny a blank account before
comparing, and a test covers it.

**Liveness and readiness use different endpoints.** Pointing both probes at `/ready` would also
have got the pod running. But `/ready` fails when the config can't be loaded, so a config or
permission problem would make Kubernetes keep restarting a healthy process. Liveness uses
`/healthz`, so that kind of problem only takes the pod out of the Service until it clears.

**The tag check accepts any non-blank `landlord_account_id`.** Checking the value against real
accounts would catch typos such as `la-01`, but the plan has no list of valid accounts. I kept to
the stated rule and raised the question in `ASK.md`.
