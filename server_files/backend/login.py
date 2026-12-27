from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
import sys
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent # basically find the location of serverfiles
sys.path.insert(0, str(BASE_DIR))# while running adds the full path from drive to server_files 
app = FastAPI()
from backend.db import check_user ,correct_pass

class user(BaseModel):
    username :str

class Logindata(BaseModel):
    username : str
    password : str

''' not needed cause static files would be hosted by nginx itself
@app.get("/")
def get():
    return FileResponse(BASE_DIR/"frontend/login.html")
'''

@app.post("/click")
def click(User : Logindata):
    username = User.username
    password = User.password
    print(username,password)
    if check_user(username) and correct_pass(username,password): # both at same time inorder to not reveal existing usernames
        return {"response":"logged in successfully"}
    return {"response":"incorrect username or password"}

'''
@app.get("/forgot_password")
def get():
    return FileResponse(BASE_DIR/"frontend/forgot_password.html")
'''

@app.post("/forgot_password")
def change_password(User:user):
    '''
    if check_user(User.username):
        #process to send email
        print(user.username)
        pass
    '''
    return {"response":"if email exists a recovery mail has been sent"}
