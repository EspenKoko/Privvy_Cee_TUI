from __future__ import annotations

from typing import Optional

from pydantic import Field
from src.models.base import CompatBaseModel, PopulateByNameModel


class NetworkStatistic(PopulateByNameModel):
    tx_dropped: int = Field(default=0, alias="tx-dropped")
    rx_dropped: int = Field(default=0, alias="rx-dropped")
    tx_packets: int = Field(default=0, alias="tx-packets")
    rx_errs: int = Field(default=0, alias="rx-errs")
    rx_packets: int = Field(default=0, alias="rx-packets")
    tx_errs: int = Field(default=0, alias="tx-errs")
    tx_bytes: int = Field(default=0, alias="tx-bytes")
    rx_bytes: int = Field(default=0, alias="rx-bytes")


class IPAddress(PopulateByNameModel):
    ip_address: str = Field(alias="ip-address")
    prefix: int
    ip_address_type: str = Field(alias="ip-address-type")


class NetworkInterface(PopulateByNameModel):
    name: str
    hardware_address: Optional[str] = Field(default=None, alias="hardware-address")
    statistics: Optional[NetworkStatistic] = None
    ip_addresses: list[IPAddress] = Field(default_factory=list, alias="ip-addresses")


class QemuNetworkData(CompatBaseModel):
    result: list[NetworkInterface] = Field(default_factory=list)


class QemuNetworkResponse(CompatBaseModel):
    data: QemuNetworkData

