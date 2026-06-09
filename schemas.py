from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CodingChallenges(BaseModel):
    title: Optional[str]=None
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCodingChallenges(BaseModel):
    title: Optional[str]=None
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LegacyUsers(BaseModel):
    email: str
    password: str
    role: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadLegacyUsers(BaseModel):
    email: str
    password: str
    role: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MockInterviewSessions(BaseModel):
    user_id: int
    session_type: Optional[str]=None
    overall_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadMockInterviewSessions(BaseModel):
    user_id: int
    session_type: Optional[str]=None
    overall_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Questions(BaseModel):
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    question_text: Optional[str]=None
    answer_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadQuestions(BaseModel):
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    question_text: Optional[str]=None
    answer_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProgress(BaseModel):
    user_id: int
    domain: Optional[str]=None
    mastery_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserProgress(BaseModel):
    user_id: int
    domain: Optional[str]=None
    mastery_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProgress(BaseModel):
    user_id: Union[int, float] = Field(...)
    domain: Optional[str]=None
    mastery_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProgressId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    domain: Optional[str]=None
    mastery_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLegacyUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLegacyUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostQuestions(BaseModel):
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    question_text: Optional[str]=None
    answer_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCodingChallenges(BaseModel):
    title: Optional[str]=None
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCodingChallengesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: Optional[str]=None
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMockInterviewSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    session_type: Optional[str]=None
    overall_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutQuestionsId(BaseModel):
    id: str = Field(..., max_length=100)
    domain: Optional[str]=None
    difficulty: Optional[str]=None
    question_text: Optional[str]=None
    answer_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMockInterviewSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    session_type: Optional[str]=None
    overall_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProgressIdQueryParams(BaseModel):
    """Query parameter validation for get_user_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLegacyUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_legacy_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLegacyUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_legacy_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetQuestionsIdQueryParams(BaseModel):
    """Query parameter validation for get_questions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCodingChallengesIdQueryParams(BaseModel):
    """Query parameter validation for get_coding_challenges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCodingChallengesIdQueryParams(BaseModel):
    """Query parameter validation for delete_coding_challenges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProgressIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMockInterviewSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_mock_interview_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQuestionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_questions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMockInterviewSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_mock_interview_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
