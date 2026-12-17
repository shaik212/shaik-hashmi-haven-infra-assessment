"""
B2, part 2 — implement the cost-tagging check.

Read fixtures/plan.json for the shape of a `terraform show -json` plan: a `resource_changes`
list, where each entry has a `type`, an `address`, and `change.after`.

Implement check_plan() so it:
  - Looks at every resource whose `change.actions` includes "create" or "update". A replace
    shows up as ["delete", "create"], so it counts. Skip everything else: "no-op", "read" and
    a pure "delete".
  - Only checks resources that can carry tags. An entry is taggable when `change.after` has a
    `tags` key (its value may be null or {}). An entry with no `tags` key, such as a lifecycle
    configuration, is not taggable and must not be flagged.
  - Reads a resource's effective tags from `tags_all` when that key is present, and from `tags`
    otherwise (provider default_tags only show up in `tags_all`).
  - Fails (returns a non-zero exit code) if the effective tags are missing `landlord_account_id`
    or it is blank. That tag identifies the real billing unit, per README.md's domain model —
    not whatever tag the resource happens to already carry.
  - Is idempotent: running this twice against the same plan file produces the same result,
    with no duplicate output and no flipped pass/fail.
  - Prints which specific resource address(es) are missing the tag.

Run manually: python scripts/cost_tag_check.py fixtures/plan.json
"""
import json
import sys


REQUIRED_TAG = "landlord_account_id"
CHECKED_ACTIONS = {"create", "update"}


def find_untagged(plan: dict) -> list[str]:
    """Return the address of each checked resource missing REQUIRED_TAG, once each, in plan order."""
    missing = {}  # keyed by address, so a resource is never reported twice
    for resource in plan.get("resource_changes") or []:
        change = resource["change"]
        if CHECKED_ACTIONS.isdisjoint(change["actions"]):
            continue

        after = change.get("after") or {}
        if "tags" not in after:
            continue

        tags = (after["tags_all"] if "tags_all" in after else after["tags"]) or {}
        value = tags.get(REQUIRED_TAG)
        if value is None or not str(value).strip():
            missing[resource["address"]] = True
    return list(missing)


def check_plan(plan_path: str) -> int:
    """
    Returns an exit code: 0 if every taggable resource being created/changed has a non-blank
    `landlord_account_id`, non-zero otherwise.
    """
    with open(plan_path, encoding="utf-8") as f:
        plan = json.load(f)

    missing = find_untagged(plan)
    if not missing:
        print(f"OK: every checked resource has a {REQUIRED_TAG} tag")
        return 0

    print(f"FAIL: {len(missing)} resource(s) missing a {REQUIRED_TAG} tag:")
    for address in missing:
        print(f"  - {address}")
    return 1


if __name__ == "__main__":
    sys.exit(check_plan(sys.argv[1]))
