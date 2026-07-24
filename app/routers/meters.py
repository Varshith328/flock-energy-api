from fastapi import APIRouter
from app.client import FlockClient
from app.models import (
    MeterListResponse,
    MeterDetail,
    GeoLocation,
    EnergyReading,
)

router = APIRouter(
    prefix="/api/v1",
    tags=["Meters"]
)

client = FlockClient()


@router.get(
    "/meters",
    response_model=MeterListResponse,
    summary="Get all meters"
)
def get_meters(page: int = 1, q: str = ""):
    return client.get_meters(page=page, search=q)


@router.get(
    "/meters/{meter_id}",
    response_model=MeterDetail,
    summary="Get meter details"
)
def get_meter_details(meter_id: str):
    return client.get_meter_details(meter_id)


@router.get(
    "/meters/{meter_id}/geo",
    response_model=GeoLocation,
    summary="Get meter location"
)
def get_meter_geo(meter_id: str):
    return client.get_meter_geo(meter_id)


@router.get(
    "/meters/{meter_id}/energy",
    response_model=list[EnergyReading],
    summary="Get meter energy readings"
)
def get_meter_energy(meter_id: str):
    return client.get_meter_energy(meter_id)