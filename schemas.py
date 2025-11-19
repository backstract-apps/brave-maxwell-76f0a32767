from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Venues(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    capacity: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadVenues(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    capacity: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    organizer_id: Optional[int]=None
    venue_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    status: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadEvents(BaseModel):
    organizer_id: Optional[int]=None
    venue_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    status: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Registrations(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    registration_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadRegistrations(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    registration_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRegistrations(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    registration_date: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVenues(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    capacity: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVenuesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    capacity: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRegistrationsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    registration_date: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    organizer_id: Optional[int]=None
    venue_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    status: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: Optional[int]=None
    organizer_id: Optional[int]=None
    venue_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    status: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for get_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVenuesIdQueryParams(BaseModel):
    """Query parameter validation for delete_venues_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVenuesIdQueryParams(BaseModel):
    """Query parameter validation for get_venues_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
