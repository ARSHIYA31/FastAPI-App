from typing import List
from fastapi import APIRouter,Depends,status, Response, HTTPException
from .. import schemas, database, models
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from ..hashing import Hash
from ..repository import user

router = APIRouter()
get_db = database.get_db

router = APIRouter(
    prefix="/user",
    tags=['Users']
)

pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post('/',response_model=schemas.ShowUser)
def create_user(request: schemas.User,db: Session = Depends(get_db)):
   return user.create(request,db)


@router.get('/{id}', response_model=schemas.ShowUser)
def get_user(id: int, db: Session = Depends(get_db)):
   return user.show(id,db)
 