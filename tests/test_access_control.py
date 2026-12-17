"""
Write tests here proving:
  1. A PropertyManager scoped to la-001 (pm-001) is DENIED access to la-002's tenant's
     screening report (rep-002).
  2. The same PropertyManager (pm-001) IS allowed access to their own account's screening
     report (rep-001).

Use the `property_managers`, `properties`, `tenants`, and `screening_reports` fixtures from
conftest.py — don't re-invent the seed data here.
"""
import pytest

from app.access_control import can_access_screening_report
from app.models import Property, PropertyManager, ScreeningReport, Tenant


def by_id(records, record_id):
    return next(r for r in records if r.id == record_id)


@pytest.mark.parametrize(
    ("manager_id", "report_id", "allowed"),
    [
        ("pm-001", "rep-001", True),
        ("pm-001", "rep-003", True),  # same account, different property
        ("pm-001", "rep-002", False),  # other landlord account
        ("pm-002", "rep-002", True),
        ("pm-002", "rep-001", False),
        ("pm-002", "rep-003", False),
    ],
)
def test_access_is_limited_to_own_landlord_account(
    manager_id, report_id, allowed, property_managers, screening_reports, properties, tenants
):
    result = can_access_screening_report(
        by_id(property_managers, manager_id),
        by_id(screening_reports, report_id),
        properties=properties,
        tenants=tenants,
    )
    assert result is allowed


def test_denied_when_tenant_not_found(property_managers, screening_reports, properties):
    result = can_access_screening_report(
        by_id(property_managers, "pm-001"),
        by_id(screening_reports, "rep-001"),
        properties=properties,
        tenants=[],
    )
    assert result is False


def test_denied_when_property_not_found(property_managers, screening_reports, tenants):
    result = can_access_screening_report(
        by_id(property_managers, "pm-001"),
        by_id(screening_reports, "rep-001"),
        properties=[],
        tenants=tenants,
    )
    assert result is False


def test_denied_when_landlord_account_is_blank_on_both_sides():
    manager = PropertyManager(id="pm-x", name="Test Manager", landlord_account_id="")
    property_ = Property(id="prop-x", landlord_account_id="", address="1 Test St")
    tenant = Tenant(id="ten-x", name="Test Tenant", property_id="prop-x")
    report = ScreeningReport(id="rep-x", tenant_id="ten-x", ssn_last4="0000", credit_score=700)

    result = can_access_screening_report(
        manager, report, properties=[property_], tenants=[tenant]
    )
    assert result is False
