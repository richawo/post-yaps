from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.workspace_account import WorkspaceAccount
  from ..models.workspace_billing import WorkspaceBilling
  from ..models.workspace_docs import WorkspaceDocs
  from ..models.workspace_key import WorkspaceKey
  from ..models.workspace_limits import WorkspaceLimits
  from ..models.workspace_policy import WorkspacePolicy
  from ..models.workspace_workspace import WorkspaceWorkspace





T = TypeVar("T", bound="Workspace")



@_attrs_define
class Workspace:
    """ 
        Attributes:
            workspace (WorkspaceWorkspace):
            key (WorkspaceKey):
            policy (WorkspacePolicy):
            channels (list[WorkspaceAccount] | str): Connected accounts with their platform rules, or a sentence explaining
                that the key lacks channels:read.
            limits (WorkspaceLimits):
            billing (WorkspaceBilling):
            workflow (list[str]):
            safety (str):
            docs (WorkspaceDocs):
     """

    workspace: WorkspaceWorkspace
    key: WorkspaceKey
    policy: WorkspacePolicy
    channels: list[WorkspaceAccount] | str
    limits: WorkspaceLimits
    billing: WorkspaceBilling
    workflow: list[str]
    safety: str
    docs: WorkspaceDocs
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.workspace_account import WorkspaceAccount # noqa: PLC0415
        from ..models.workspace_billing import WorkspaceBilling # noqa: PLC0415
        from ..models.workspace_docs import WorkspaceDocs # noqa: PLC0415
        from ..models.workspace_key import WorkspaceKey # noqa: PLC0415
        from ..models.workspace_limits import WorkspaceLimits # noqa: PLC0415
        from ..models.workspace_policy import WorkspacePolicy # noqa: PLC0415
        from ..models.workspace_workspace import WorkspaceWorkspace # noqa: PLC0415
        workspace = self.workspace.to_dict()

        key = self.key.to_dict()

        policy = self.policy.to_dict()

        channels: list[dict[str, Any]] | str
        if isinstance(self.channels, list):
            channels = []
            for channels_type_0_item_data in self.channels:
                channels_type_0_item = channels_type_0_item_data.to_dict()
                channels.append(channels_type_0_item)


        else:
            channels = self.channels

        limits = self.limits.to_dict()

        billing = self.billing.to_dict()

        workflow = self.workflow



        safety = self.safety

        docs = self.docs.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "workspace": workspace,
            "key": key,
            "policy": policy,
            "channels": channels,
            "limits": limits,
            "billing": billing,
            "workflow": workflow,
            "safety": safety,
            "docs": docs,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workspace_account import WorkspaceAccount # noqa: PLC0415
        from ..models.workspace_billing import WorkspaceBilling # noqa: PLC0415
        from ..models.workspace_docs import WorkspaceDocs # noqa: PLC0415
        from ..models.workspace_key import WorkspaceKey # noqa: PLC0415
        from ..models.workspace_limits import WorkspaceLimits # noqa: PLC0415
        from ..models.workspace_policy import WorkspacePolicy # noqa: PLC0415
        from ..models.workspace_workspace import WorkspaceWorkspace # noqa: PLC0415
        d = dict(src_dict)
        workspace = WorkspaceWorkspace.from_dict(d.pop("workspace"))




        key = WorkspaceKey.from_dict(d.pop("key"))




        policy = WorkspacePolicy.from_dict(d.pop("policy"))




        def _parse_channels(data: object) -> list[WorkspaceAccount] | str:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                channels_type_0 = []
                _channels_type_0 = data
                for channels_type_0_item_data in (_channels_type_0):
                    channels_type_0_item = WorkspaceAccount.from_dict(channels_type_0_item_data)



                    channels_type_0.append(channels_type_0_item)

                return channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WorkspaceAccount] | str, data)

        channels = _parse_channels(d.pop("channels"))


        limits = WorkspaceLimits.from_dict(d.pop("limits"))




        billing = WorkspaceBilling.from_dict(d.pop("billing"))




        workflow = cast(list[str], d.pop("workflow"))


        safety = d.pop("safety")

        docs = WorkspaceDocs.from_dict(d.pop("docs"))




        workspace = cls(
            workspace=workspace,
            key=key,
            policy=policy,
            channels=channels,
            limits=limits,
            billing=billing,
            workflow=workflow,
            safety=safety,
            docs=docs,
        )


        workspace.additional_properties = d
        return workspace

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
