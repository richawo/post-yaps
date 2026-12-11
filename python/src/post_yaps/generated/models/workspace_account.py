from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.platform_setting import PlatformSetting
  from ..models.workspace_account_defaults import WorkspaceAccountDefaults





T = TypeVar("T", bound="WorkspaceAccount")



@_attrs_define
class WorkspaceAccount:
    """ 
        Attributes:
            id (str):
            name (str):
            provider (str):
            needs_reconnect (bool):
            platform (str):
            caption_max (int | None):
            media_max (int | None):
            requires_media (bool):
            video_only (bool):
            settings (list[PlatformSetting]):
            defaults (WorkspaceAccountDefaults): Settings applied when a target omits them.
     """

    id: str
    name: str
    provider: str
    needs_reconnect: bool
    platform: str
    caption_max: int | None
    media_max: int | None
    requires_media: bool
    video_only: bool
    settings: list[PlatformSetting]
    defaults: WorkspaceAccountDefaults
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.platform_setting import PlatformSetting # noqa: PLC0415
        from ..models.workspace_account_defaults import WorkspaceAccountDefaults # noqa: PLC0415
        id = self.id

        name = self.name

        provider = self.provider

        needs_reconnect = self.needs_reconnect

        platform = self.platform

        caption_max: int | None
        caption_max = self.caption_max

        media_max: int | None
        media_max = self.media_max

        requires_media = self.requires_media

        video_only = self.video_only

        settings = []
        for settings_item_data in self.settings:
            settings_item = settings_item_data.to_dict()
            settings.append(settings_item)



        defaults = self.defaults.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "provider": provider,
            "needsReconnect": needs_reconnect,
            "platform": platform,
            "captionMax": caption_max,
            "mediaMax": media_max,
            "requiresMedia": requires_media,
            "videoOnly": video_only,
            "settings": settings,
            "defaults": defaults,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.platform_setting import PlatformSetting # noqa: PLC0415
        from ..models.workspace_account_defaults import WorkspaceAccountDefaults # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        provider = d.pop("provider")

        needs_reconnect = d.pop("needsReconnect")

        platform = d.pop("platform")

        def _parse_caption_max(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        caption_max = _parse_caption_max(d.pop("captionMax"))


        def _parse_media_max(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        media_max = _parse_media_max(d.pop("mediaMax"))


        requires_media = d.pop("requiresMedia")

        video_only = d.pop("videoOnly")

        settings = []
        _settings = d.pop("settings")
        for settings_item_data in (_settings):
            settings_item = PlatformSetting.from_dict(settings_item_data)



            settings.append(settings_item)


        defaults = WorkspaceAccountDefaults.from_dict(d.pop("defaults"))




        workspace_account = cls(
            id=id,
            name=name,
            provider=provider,
            needs_reconnect=needs_reconnect,
            platform=platform,
            caption_max=caption_max,
            media_max=media_max,
            requires_media=requires_media,
            video_only=video_only,
            settings=settings,
            defaults=defaults,
        )


        workspace_account.additional_properties = d
        return workspace_account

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
