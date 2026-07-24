from typing import List

from pydantic import BaseModel


class Meter(BaseModel):
    meterId: str
    serialNo: str
    make: str
    phaseType: str
    installStatus: str
    dtCode: str


class MeterListResponse(BaseModel):
    data: List[Meter]
    total: int
    page: int
    pageSize: int


class MeterDetail(BaseModel):
    meterId: str
    serialNo: str
    make: str
    phaseType: str
    installationStatus: str
    installationType: str
    zone: str
    circle: str
    division: str
    subdivision: str
    substation: str
    feeder: str
    dt: str


class GeoLocation(BaseModel):
    latitude: str
    longitude: str


class EnergyReading(BaseModel):
    timestamp: str
    kwh: float
    kvah: float
    voltR: int


class EnergyResponse(BaseModel):
    data: List[EnergyReading]