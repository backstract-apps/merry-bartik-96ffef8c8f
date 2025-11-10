from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Specialties(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None


class ReadSpecialties(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Doctors(BaseModel):
    specialty_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    license_number: Optional[str]=None
    bio: Optional[str]=None
    rating: Optional[float]=None


class ReadDoctors(BaseModel):
    specialty_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    license_number: Optional[str]=None
    bio: Optional[str]=None
    rating: Optional[float]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    user_id: Optional[int]=None
    doctor_id: Optional[int]=None
    appointment_time: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAppointments(BaseModel):
    user_id: Optional[int]=None
    doctor_id: Optional[int]=None
    appointment_time: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAppointments(BaseModel):
    user_id: Optional[int]=None
    doctor_id: Optional[int]=None
    appointment_time: Optional[str]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDoctors(BaseModel):
    specialty_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    license_number: Optional[str]=None
    bio: Optional[str]=None
    rating: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDoctorsId(BaseModel):
    id: Optional[int]=None
    specialty_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    license_number: Optional[str]=None
    bio: Optional[str]=None
    rating: Optional[Any]=None

    class Config:
        from_attributes = True



class PostSpecialties(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutSpecialtiesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    doctor_id: Optional[int]=None
    appointment_time: Optional[str]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

