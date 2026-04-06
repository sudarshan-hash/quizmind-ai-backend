from fastapi import FastAPI, HTTPException
from model import modelRes
from cors import setup_cors
from subjects import subjects

app = FastAPI()
setup_cors(app)

@app.get("/")
def home():
    return {"message": "Wlecome Baby...."}

@app.get("/model/{subject}", status_code=200 )
def model(subject: str):
    subject = subject.upper()
    if( subject in subjects ):
        res = modelRes(subject)
        return {"Message": "Mcq genert Success","Mcqs":res.choices[0].message.content}
    else:
        raise HTTPException(status_code=404, detail={"message": "Please Enter Valid Subject"})