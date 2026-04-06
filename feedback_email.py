import os
import resend
from pydantic import BaseModel
resend.api_key = os.environ.get("RESEND_API_KEY", "Not Found")

class EmailSchema(BaseModel):
    name: str
    email: str
    feedback: str

def send_email(email_info: EmailSchema):
    params: resend.Emails.SendParams = {
        "from": "Sudarshan <onboarding@resend.dev>",
        "to": ["tsudarshan96@gmail.com"],
        "subject": "Testing Resend",
        "html":f"""
    <div style="margin:0; padding:0; background-color:#f4f7fb; font-family:Arial, sans-serif;">
      <div style="max-width:600px; margin:30px auto; background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 4px 20px rgba(0,0,0,0.08); border:1px solid #e5e7eb;">

        <div style="background:linear-gradient(135deg, #2563eb, #1d4ed8); padding:24px; text-align:center;">
          <h2 style="margin:0; color:#ffffff; font-size:24px; font-weight:bold;">
            📩 New Feedback Received
          </h2>
          <p style="margin:8px 0 0; color:#dbeafe; font-size:14px;">
            Someone submitted feedback from your website
          </p>
        </div>

        <div style="padding:30px; color:#111827;">
          <p style="margin:0 0 20px; font-size:15px; color:#4b5563;">
            Hello Sudarshan, you have received a new feedback message from your project.
          </p>

          <div style="background:#f9fafb; border:1px solid #e5e7eb; border-radius:10px; padding:20px; margin-bottom:20px;">
            <p style="margin:0 0 12px; font-size:15px; line-height:1.6;">
              <strong style="color:#2563eb;">👤 Name:</strong><br>
              <span style="color:#111827;">{email_info.name}</span>
            </p>

            <p style="margin:0 0 12px; font-size:15px; line-height:1.6;">
              <strong style="color:#2563eb;">📧 Email:</strong><br>
              <span style="color:#111827;">{email_info.email}</span>
            </p>

            <p style="margin:0; font-size:15px; line-height:1.6;">
              <strong style="color:#2563eb;">💬 Message:</strong><br>
              <span style="display:block; margin-top:8px; background:#ffffff; border:1px solid #d1d5db; border-radius:8px; padding:14px; color:#111827; white-space:pre-line;">
                {email_info.feedback}
              </span>
            </p>
          </div>

          <p style="margin:0; font-size:13px; color:#6b7280; text-align:center;">
            This email was sent automatically from your feedback form.
          </p>
        </div>

      </div>
    </div>
    """
    }
    email = resend.Emails.send(params)
    return email

