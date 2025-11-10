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
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return None
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            return None


async def get_specialties(db: Session):

    query = db.query(models.Specialties)

    specialties_all = query.all()
    specialties_all = (
        [new_data.to_dict() for new_data in specialties_all]
        if specialties_all
        else specialties_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"specialties_all": specialties_all},
    }
    return res


async def delete_specialties_id(db: Session, id: int):

    query = db.query(models.Specialties)
    query = query.filter(and_(models.Specialties.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        specialties_deleted = record_to_delete.to_dict()
    else:
        specialties_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"specialties_deleted": specialties_deleted},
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


async def get_doctors_id(db: Session, id: int):

    query = db.query(models.Doctors)
    query = query.filter(and_(models.Doctors.id == id))

    doctors_one = query.first()

    doctors_one = (
        (
            doctors_one.to_dict()
            if hasattr(doctors_one, "to_dict")
            else vars(doctors_one)
        )
        if doctors_one
        else doctors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctors_one": doctors_one},
    }
    return res


async def get_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    user_id: int = raw_data.user_id
    doctor_id: int = raw_data.doctor_id
    appointment_time: str = convert_to_datetime(raw_data.appointment_time)
    reason: str = raw_data.reason
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "reason": reason,
        "status": status,
        "user_id": user_id,
        "doctor_id": doctor_id,
        "created_at": created_at,
        "appointment_time": appointment_time,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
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


async def post_doctors(db: Session, raw_data: schemas.PostDoctors):
    specialty_id: int = raw_data.specialty_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    license_number: str = raw_data.license_number
    bio: str = raw_data.bio
    rating: float = raw_data.rating

    record_to_be_added = {
        "bio": bio,
        "rating": rating,
        "last_name": last_name,
        "first_name": first_name,
        "specialty_id": specialty_id,
        "license_number": license_number,
    }
    new_doctors = models.Doctors(**record_to_be_added)
    db.add(new_doctors)
    db.commit()
    db.refresh(new_doctors)
    doctors_inserted_record = new_doctors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctors_inserted_record": doctors_inserted_record},
    }
    return res


async def put_doctors_id(db: Session, raw_data: schemas.PutDoctorsId):
    id: int = raw_data.id
    specialty_id: int = raw_data.specialty_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    license_number: str = raw_data.license_number
    bio: str = raw_data.bio
    rating: float = raw_data.rating

    query = db.query(models.Doctors)
    query = query.filter(and_(models.Doctors.id == id))
    doctors_edited_record = query.first()

    if doctors_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "rating": rating,
            "last_name": last_name,
            "first_name": first_name,
            "specialty_id": specialty_id,
            "license_number": license_number,
        }.items():
            setattr(doctors_edited_record, key, value)

        db.commit()
        db.refresh(doctors_edited_record)

        doctors_edited_record = (
            doctors_edited_record.to_dict()
            if hasattr(doctors_edited_record, "to_dict")
            else vars(doctors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctors_edited_record": doctors_edited_record},
    }
    return res


async def delete_doctors_id(db: Session, id: int):

    query = db.query(models.Doctors)
    query = query.filter(and_(models.Doctors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        doctors_deleted = record_to_delete.to_dict()
    else:
        doctors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctors_deleted": doctors_deleted},
    }
    return res


async def post_specialties(db: Session, raw_data: schemas.PostSpecialties):
    name: str = raw_data.name
    description: str = raw_data.description

    record_to_be_added = {"name": name, "description": description}
    new_specialties = models.Specialties(**record_to_be_added)
    db.add(new_specialties)
    db.commit()
    db.refresh(new_specialties)
    specialties_inserted_record = new_specialties.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"specialties_inserted_record": specialties_inserted_record},
    }
    return res


async def get_doctors(db: Session):

    query = db.query(models.Doctors)

    doctors_all = query.all()
    doctors_all = (
        [new_data.to_dict() for new_data in doctors_all] if doctors_all else doctors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctors_all": doctors_all},
    }
    return res


async def put_specialties_id(db: Session, raw_data: schemas.PutSpecialtiesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description

    query = db.query(models.Specialties)
    query = query.filter(and_(models.Specialties.id == id))
    specialties_edited_record = query.first()

    if specialties_edited_record:
        for key, value in {"id": id, "name": name, "description": description}.items():
            setattr(specialties_edited_record, key, value)

        db.commit()
        db.refresh(specialties_edited_record)

        specialties_edited_record = (
            specialties_edited_record.to_dict()
            if hasattr(specialties_edited_record, "to_dict")
            else vars(specialties_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"specialties_edited_record": specialties_edited_record},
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


async def put_appointments_id(db: Session, raw_data: schemas.PutAppointmentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    doctor_id: int = raw_data.doctor_id
    appointment_time: str = convert_to_datetime(raw_data.appointment_time)
    reason: str = raw_data.reason
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "reason": reason,
            "status": status,
            "user_id": user_id,
            "doctor_id": doctor_id,
            "created_at": created_at,
            "appointment_time": appointment_time,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()
        db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def delete_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def get_specialties_id(db: Session, id: int):

    query = db.query(models.Specialties)
    query = query.filter(and_(models.Specialties.id == id))

    specialties_one = query.first()

    specialties_one = (
        (
            specialties_one.to_dict()
            if hasattr(specialties_one, "to_dict")
            else vars(specialties_one)
        )
        if specialties_one
        else specialties_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"specialties_one": specialties_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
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
