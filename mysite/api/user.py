from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import UserProfile
from mysite.database.shema import UserProfileInputSchema, UserProfileOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

user_router = APIRouter(prefix='/users', tags=['Users CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_router.post('/',response_model=UserProfileOutSchema)
async def create_user(user: UserProfileInputSchema,db: Session = Depends(get_db)):
    user_db = UserProfile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db


@user_router.get('/',response_model=List[UserProfileOutSchema])
async def list_user(db: Session = Depends(get_db)):
     return db.query(UserProfile).all()

@user_router.get('/{user.id}/',response_model=UserProfileOutSchema)
async def detail_user(user_id: int,db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id==user_id).first()
    if not user_db:
        raise HTTPException(detail='Туура жассан жонле жаза бербей',status_code=400)

    return user_db


@user_router.put('/{user.id}/',response_model=dict)
async def update_user(user_id: int,user: UserProfileInputSchema,db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id==user_id).first()
    if not user_db:
        raise HTTPException(detail='нету такого',status_code=400)

    for user_key,value in user.dict().items():
        setattr(user_db,user_key,value)

    db.commit()
    db.refresh(user_db)
    return {'massage': 'изменино'}


@user_router.delete('/{user.id}/',response_model=dict)
async def delete_user(user_id: int,db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id==user_id).first()
    if not user_db:
        raise HTTPException(detail='нету такого',status_code=400)

    db.delete(user_db)
    db.commit()
    db.refresh(user_db)
    return {'massage':'успешно удалено'}
