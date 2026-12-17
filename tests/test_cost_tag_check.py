"""
Write tests here proving:
  1. Happy path: running the check against fixtures/plan.json flags the resources that are
     missing `landlord_account_id` and passes the rest. Work out the right result for every
     entry in the fixture from the rules in scripts/cost_tag_check.py.
  2. Idempotency: running the check twice against the same plan file produces the same
     result both times, with no duplicated output.

Use a test double / your own in-memory plan dict where you don't need a real file on disk —
you don't need to shell out to the real script for every case.
"""
import json
from pathlib import Path

import pytest

from scripts.cost_tag_check import check_plan, find_untagged

FIXTURE = Path(__file__).parent.parent / "fixtures" / "plan.json"
TAGGED = {"landlord_account_id": "la-001"}


def plan_with(after, actions=("create",), address="aws_sqs_queue.example"):
    """An in-memory plan holding one resource."""
    change = {"actions": list(actions), "after": after}
    return {"resource_changes": [{"address": address, "type": "aws_sqs_queue", "change": change}]}


def test_fixture_flags_exactly_the_untagged_resources(capsys):
    assert check_plan(str(FIXTURE)) == 1

    output = capsys.readouterr().out
    flagged = [line.removeprefix("  - ") for line in output.splitlines() if line.startswith("  - ")]
    assert flagged == [
        "aws_s3_bucket.listing_media",
        "aws_lambda_function.mls_feed_sync",
        "aws_s3_bucket.scratch",
    ]


def test_rerunning_the_same_plan_gives_the_same_result(capsys):
    first_code = check_plan(str(FIXTURE))
    first_output = capsys.readouterr().out
    second_code = check_plan(str(FIXTURE))
    second_output = capsys.readouterr().out

    assert (first_code, first_output) == (second_code, second_output)


def test_edited_copy_of_fixture(tmp_path, capsys):
    plan = json.loads(FIXTURE.read_text())
    for resource in plan["resource_changes"]:
        after = resource["change"]["after"]
        if after and "tags" in after:
            after["tags"] = TAGGED
    copy = tmp_path / "plan.json"
    copy.write_text(json.dumps(plan))
    assert check_plan(str(copy)) == 0
    capsys.readouterr()

    new_address = 'module.db["eu"].aws_db_instance.new'
    plan["resource_changes"] += plan_with({"tags": {}}, address=new_address)["resource_changes"]
    copy.write_text(json.dumps(plan))
    assert check_plan(str(copy)) == 1
    assert new_address in capsys.readouterr().out


@pytest.mark.parametrize(
    ("after", "flagged"),
    [
        ({"tags": TAGGED}, False),
        ({"tags": {"tenant_id": "ten-001"}}, True),
        ({"tags": {}}, True),
        ({"tags": None}, True),
        ({"tags": {"landlord_account_id": ""}}, True),
        ({"tags": {"landlord_account_id": "   "}}, True),
        ({"tags": {"landlord_account_id": None}}, True),
        ({"tags": {}, "tags_all": TAGGED}, False),
        ({"tags": TAGGED, "tags_all": {}}, True),  # tags_all wins when present
        ({"tags": TAGGED, "tags_all": None}, True),
        ({"bucket": "no-tags-key"}, False),  # not taggable
    ],
)
def test_effective_tags(after, flagged):
    assert bool(find_untagged(plan_with(after))) is flagged


@pytest.mark.parametrize(
    ("actions", "flagged"),
    [
        (["create"], True),
        (["update"], True),
        (["delete", "create"], True),
        (["create", "delete"], True),
        (["no-op"], False),
        (["read"], False),
        (["delete"], False),
    ],
)
def test_checked_actions(actions, flagged):
    assert bool(find_untagged(plan_with({"tags": {}}, actions=actions))) is flagged


@pytest.mark.parametrize(
    ("tags", "flagged"),
    [
        ({"landlord_account_id": "la-001", "CostCenter": "x"}, False),  # other tags are ignored
        ({"LandlordAccountId": "la-001"}, True),
        ({"landlord-account-id": "la-001"}, True),
    ],
)
def test_only_the_exact_required_tag_name_counts(tags, flagged):
    assert bool(find_untagged(plan_with({"tags": tags}))) is flagged


def test_deleted_resource_with_null_after_is_skipped():
    assert find_untagged(plan_with(None, actions=["delete"])) == []


def test_repeated_address_is_reported_once():
    plan = plan_with({"tags": {}})
    plan["resource_changes"] *= 2
    assert find_untagged(plan) == ["aws_sqs_queue.example"]
