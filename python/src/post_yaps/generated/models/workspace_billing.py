from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.workspace_billing_accounts import WorkspaceBillingAccounts





T = TypeVar("T", bound="WorkspaceBilling")



@_attrs_define
class WorkspaceBilling:
    """ 
        Attributes:
            product (str):
            enforced (bool):
            configured (bool):
            plan (None | str):
            status (str):
            needs_sync (bool):
            period_end (int | None):
            accounts (WorkspaceBillingAccounts):
            setup_guidance (None | str):
            manage_in_app (str):
            note (str):
     """

    product: str
    enforced: bool
    configured: bool
    plan: None | str
    status: str
    needs_sync: bool
    period_end: int | None
    accounts: WorkspaceBillingAccounts
    setup_guidance: None | str
    manage_in_app: str
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.workspace_billing_accounts import WorkspaceBillingAccounts # noqa: PLC0415
        product = self.product

        enforced = self.enforced

        configured = self.configured

        plan: None | str
        plan = self.plan

        status = self.status

        needs_sync = self.needs_sync

        period_end: int | None
        period_end = self.period_end

        accounts = self.accounts.to_dict()

        setup_guidance: None | str
        setup_guidance = self.setup_guidance

        manage_in_app = self.manage_in_app

        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "product": product,
            "enforced": enforced,
            "configured": configured,
            "plan": plan,
            "status": status,
            "needsSync": needs_sync,
            "periodEnd": period_end,
            "accounts": accounts,
            "setupGuidance": setup_guidance,
            "manageInApp": manage_in_app,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workspace_billing_accounts import WorkspaceBillingAccounts # noqa: PLC0415
        d = dict(src_dict)
        product = d.pop("product")

        enforced = d.pop("enforced")

        configured = d.pop("configured")

        def _parse_plan(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        plan = _parse_plan(d.pop("plan"))


        status = d.pop("status")

        needs_sync = d.pop("needsSync")

        def _parse_period_end(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        period_end = _parse_period_end(d.pop("periodEnd"))


        accounts = WorkspaceBillingAccounts.from_dict(d.pop("accounts"))




        def _parse_setup_guidance(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        setup_guidance = _parse_setup_guidance(d.pop("setupGuidance"))


        manage_in_app = d.pop("manageInApp")

        note = d.pop("note")

        workspace_billing = cls(
            product=product,
            enforced=enforced,
            configured=configured,
            plan=plan,
            status=status,
            needs_sync=needs_sync,
            period_end=period_end,
            accounts=accounts,
            setup_guidance=setup_guidance,
            manage_in_app=manage_in_app,
            note=note,
        )


        workspace_billing.additional_properties = d
        return workspace_billing

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
