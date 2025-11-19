from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_registrations(db: Session, raw_data: schemas.PostRegistrations):
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    registration_date: str = convert_to_datetime(raw_data.registration_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "event_id": event_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "registration_date": registration_date,
    }
    new_registrations = models.Registrations(**record_to_be_added)
    db.add(new_registrations)
    db.commit()
    db.refresh(new_registrations)
    registrations_inserted_record = new_registrations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_inserted_record": registrations_inserted_record},
    }
    return res


async def post_venues(db: Session, raw_data: schemas.PostVenues):
    name: str = raw_data.name
    address: str = raw_data.address
    capacity: int = raw_data.capacity
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "address": address,
        "capacity": capacity,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_venues = models.Venues(**record_to_be_added)
    db.add(new_venues)
    db.commit()
    db.refresh(new_venues)
    venues_inserted_record = new_venues.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venues_inserted_record": venues_inserted_record},
    }
    return res


async def put_venues_id(db: Session, raw_data: schemas.PutVenuesId):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    capacity: int = raw_data.capacity
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Venues)
    query = query.filter(and_(models.Venues.id == id))
    venues_edited_record = query.first()

    if venues_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "capacity": capacity,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(venues_edited_record, key, value)

        db.commit()
        db.refresh(venues_edited_record)

        venues_edited_record = (
            venues_edited_record.to_dict()
            if hasattr(venues_edited_record, "to_dict")
            else vars(venues_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venues_edited_record": venues_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_registrations(db: Session):

    query = db.query(models.Registrations)

    registrations_all = query.all()
    registrations_all = (
        [new_data.to_dict() for new_data in registrations_all]
        if registrations_all
        else registrations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_all": registrations_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_registrations_id(db: Session, id: int):

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))

    registrations_one = query.first()

    registrations_one = (
        (
            registrations_one.to_dict()
            if hasattr(registrations_one, "to_dict")
            else vars(registrations_one)
        )
        if registrations_one
        else registrations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_one": registrations_one},
    }
    return res


async def put_registrations_id(db: Session, raw_data: schemas.PutRegistrationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    registration_date: str = convert_to_datetime(raw_data.registration_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))
    registrations_edited_record = query.first()

    if registrations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "event_id": event_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "registration_date": registration_date,
        }.items():
            setattr(registrations_edited_record, key, value)

        db.commit()
        db.refresh(registrations_edited_record)

        registrations_edited_record = (
            registrations_edited_record.to_dict()
            if hasattr(registrations_edited_record, "to_dict")
            else vars(registrations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_edited_record": registrations_edited_record},
    }
    return res


async def get_events(db: Session):

    query = db.query(models.Events)

    events_all = query.all()
    events_all = (
        [new_data.to_dict() for new_data in events_all] if events_all else events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_all": events_all},
    }
    return res


async def delete_venues_id(db: Session, id: int):

    query = db.query(models.Venues)
    query = query.filter(and_(models.Venues.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        venues_deleted = record_to_delete.to_dict()
    else:
        venues_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venues_deleted": venues_deleted},
    }
    return res


async def delete_registrations_id(db: Session, id: int):

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        registrations_deleted = record_to_delete.to_dict()
    else:
        registrations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_deleted": registrations_deleted},
    }
    return res


async def get_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    events_one = query.first()

    events_one = (
        (events_one.to_dict() if hasattr(events_one, "to_dict") else vars(events_one))
        if events_one
        else events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_one": events_one},
    }
    return res


async def delete_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        events_deleted = record_to_delete.to_dict()
    else:
        events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_deleted": events_deleted},
    }
    return res


async def get_venues(db: Session):

    query = db.query(models.Venues)

    venues_all = query.all()
    venues_all = (
        [new_data.to_dict() for new_data in venues_all] if venues_all else venues_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venues_all": venues_all},
    }
    return res


async def get_venues_id(db: Session, id: int):

    query = db.query(models.Venues)
    query = query.filter(and_(models.Venues.id == id))

    venues_one = query.first()

    venues_one = (
        (venues_one.to_dict() if hasattr(venues_one, "to_dict") else vars(venues_one))
        if venues_one
        else venues_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"venues_one": venues_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_events(db: Session, raw_data: schemas.PostEvents):
    organizer_id: int = raw_data.organizer_id
    venue_id: int = raw_data.venue_id
    title: str = raw_data.title
    description: str = raw_data.description
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    status: str = raw_data.status
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "end_time": end_time,
        "venue_id": venue_id,
        "is_public": is_public,
        "created_at": created_at,
        "start_time": start_time,
        "updated_at": updated_at,
        "description": description,
        "organizer_id": organizer_id,
    }
    new_events = models.Events(**record_to_be_added)
    db.add(new_events)
    db.commit()
    db.refresh(new_events)
    events_inserted_record = new_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_inserted_record": events_inserted_record},
    }
    return res


async def put_events_id(db: Session, raw_data: schemas.PutEventsId):
    id: int = raw_data.id
    organizer_id: int = raw_data.organizer_id
    venue_id: int = raw_data.venue_id
    title: str = raw_data.title
    description: str = raw_data.description
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    status: str = raw_data.status
    is_public: int = raw_data.is_public
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))
    events_edited_record = query.first()

    if events_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "end_time": end_time,
            "venue_id": venue_id,
            "is_public": is_public,
            "created_at": created_at,
            "start_time": start_time,
            "updated_at": updated_at,
            "description": description,
            "organizer_id": organizer_id,
        }.items():
            setattr(events_edited_record, key, value)

        db.commit()
        db.refresh(events_edited_record)

        events_edited_record = (
            events_edited_record.to_dict()
            if hasattr(events_edited_record, "to_dict")
            else vars(events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_edited_record": events_edited_record},
    }
    return res
