print("AUTH MAIN LOADED")
from fastapi import FastAPI,Depends,HTTPException,status
from sqlalchemy.orm import Session
from auth import model, schemas, utils
from auth.auth_database import get_db
from jose import jwt,JWTError
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer

from datetime import datetime,timedelta

# Secret key used to sign JWT tokens
SECRET_KEY = "bbGTdX4_aPeHK6nDMogyD1VGcO-yPzPNvRv_Mbui60U"

# JWT signing algorithm
ALGORITHM = "HS256"

# Access token expiration time
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    encode_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encode_jwt
app = FastAPI(title="AUTHENTICATION API")
@app.post("/register")
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

    # Check whether username already exists
    existing_user = db.query(model.User).filter(
        model.User.username == user.username
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    # Hash password
    hashed_pass = utils.hash_password(user.password)

    # Create user
    new_user = model.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_pass,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "username": new_user.username
    }
@app.post("/login")
def login(form_data:OAuth2PasswordRequestForm =Depends(),db:Session=Depends(get_db)):
    user=db.query(model.User).filter(model.User.username==form_data.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Username")
    if not utils.verify_password(form_data.password,user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Password")
    token_data={'sub':user.username,'role':user.role}
    token=create_access_token(token_data)
    return {"access_token":token,"token_type":"bearer"}

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")
def get_current_user(token:str=Depends(oauth2_scheme)):
    credential_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                       detail="could not validate credential",
                                       headers={"WWW-Authenticate":"Bearer"}
    )
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username=payload.get("sub")
        role=payload.get("role")
        if username is None or role is None:
            raise credential_exception
    except JWTError:
        raise credential_exception

    return {"username": username, "role": role}


@app.get("/protected")
def protected_route(current_user: dict = Depends(get_current_user)):
    return {
        "message": f"Hello, {current_user['username']}! You accessed a protected route"
    }
 
def require_role(allowed_roles:list[str]):
     def role_checker(current_user:dict=Depends(get_current_user)):
          user_role=current_user.get("role")
          if user_role not in allowed_roles:
               raise HTTPException(
                   status_code=status.HTTP_403_FORBIDDEN,
                   detail="Not enough permission"
                   )
          return current_user
     return role_checker
@app.get("/profile")
def profile(
    current_user: dict = Depends(
        require_role(["user", "admin", "Developer","Tester","Manager"])
    )
):
    return {
        "Message": f"Profile of {current_user['username']} ({current_user['role']})"
    }

@app.get("/dashboard")
def dashboard(
    current_user: dict = Depends(require_role(["admin", "Manager"]))
):
    return {"message": "Welcome to Dashboard"}    
    




