from passlib.context import CryptContext
from datetime import datetime , timedelta
from jose import jwt

SECRET_KEY ="thisekeyispvt"
ALGORITHM = 'HS256'
ACCESS_TOKEN = 30

con  = CryptContext(schemes=['bcrypt'],deprecated="auto")
def hashingpassword(password : str):
    return con.hash(password)

def checkpassword(password : str , hashed_pass: str):
    return con.verify(password , hashed_pass)

def access_token(data : dict):
    tk = data.copy()
    expire = datetime.now() + timedelta(minutes= ACCESS_TOKEN)
    tk.update({"exp":expire})
    return jwt.encode(tk , SECRET_KEY , algorithm=ALGORITHM)

