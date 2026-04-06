from fastapi import FastAPI, HTTPException
from model import modelRes
from cors import setup_cors
from subjects import subjects
from feedback_email import EmailSchema, send_email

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
    
# email api
# this api send an email to myself to reciving the feedback in my email inbox 
@app.post("/feedback", status_code=201)
def sendemail(email_info: EmailSchema):
    try: 
        send_email(email_info)
        return {"message": "Email send successfully "}
    except: 
        raise HTTPException(status_code=500, detail={"message": "Internal Server Error..."})