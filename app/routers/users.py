from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from app.core.database import get_session
from app.models.user import User, UserCreate, UserPublic, UserUpdate, UserPasswordUpdate
from app.core.security import get_password_hash, verify_password
from app.core.deps import get_current_user

router = APIRouter()

@router.post("/register", status_code=201)
def register_user(user_in: UserCreate, session: Session = Depends(get_session)):
    """
    Creates a new user with Username, Email and Password.
    """
    
    query_user = select(User).where(User.username == user_in.username)
    if session.exec(query_user).first():
        raise HTTPException(status_code=400, detail="This username is already in use.")

    query_email = select(User).where(User.email == user_in.email)
    if session.exec(query_email).first():
        raise HTTPException(status_code=400, detail="This email is already registered.")

    hashed_password = get_password_hash(user_in.password)
    
    user_db = User(
        username=user_in.username,
        email=user_in.email,
        is_active=user_in.is_active,
        password=hashed_password
    )

    session.add(user_db)
    session.commit()
    session.refresh(user_db)
    
    return user_db
    
@router.get("/users/me", response_model=UserPublic)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.patch("/users/me", response_model=UserPublic)
def update_users_me(
    user_update: UserUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    if user_update.username:
        existing_user = session.exec(select(User).where(User.username == user_update.username)).first()
        if existing_user and existing_user.id != current_user.id:
            raise HTTPException(status_code=400, detail="This username is already in use.")
        current_user.username = user_update.username

    if user_update.email:
        existing_email = session.exec(select(User).where(User.email == user_update.email)).first()
        if existing_email and existing_email.id != current_user.id:
            raise HTTPException(status_code=400, detail="This email is already registered.")
        current_user.email = user_update.email

    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    
    return current_user
    
@router.post("/user/me/password")
def update_password_me(
    password_update: UserPasswordUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):

    if not verify_password(password_update.current_password, current_user.password):
        raise HTTPException(status_code=400, detail="Current password is incorrect.")

    if password_update.current_password == password_update.new_password:
        raise HTTPException(status_code=400, detail="New password must be different from current password.")

    current_user.password = get_password_hash(password_update.new_password)

    session.add(current_user)
    session.commit()
    
    return {"message": "Password updated successfully."}

@router.delete("/users/me", status_code=status.HTTP_200_OK)
def delete_users_me(
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    session.delete(current_user)
    session.commit()
    
    return {"message": "User deleted successfully."}

    