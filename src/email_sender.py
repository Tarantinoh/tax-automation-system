import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import sys
from io import StringIO
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(env_path)

def send_email(subject, body, attachments=None):
    """Send email with attachments - CLEAN OUTPUT"""
    
    # Get credentials from .env
    sender = os.getenv("EMAIL_SENDER", "your_email@gmail.com")
    password = os.getenv("EMAIL_PASSWORD", "your_password")
    receiver = os.getenv("EMAIL_RECEIVER", "receiver@gmail.com")
    
    # Create message
    msg = MIMEMultipart()
    msg['From'] = sender
    msg['To'] = receiver
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    # Attach files
    if attachments:
        for filepath in attachments:
            filepath = str(filepath)
            if os.path.exists(filepath):
                with open(filepath, "rb") as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename={os.path.basename(filepath)}'
                    )
                    msg.attach(part)
    
    # Send - SUPPRESS ALL OUTPUT
    try:
        # Suppress SMTP debug output
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = StringIO()
        sys.stderr = StringIO()
        
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
        server.quit()
        
        # Restore output
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        
        # Only print success (no emojis)
        print("Email sent successfully to:", receiver)
        return True
        
    except Exception as e:
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        print("Error:", e)
        return False

# ====== TEST RUN ======
if __name__ == "__main__":
    subject = "Tax Automation Report - Complete"
    
    body = """
Tax Automation Report

Summary:
- 100 entries processed in 2.3 seconds
- Dashboard generated
- Full report attached

This report was generated automatically by Python automation.
"""
    
    attachments = [
        "data/output/cleaned_data.xlsx",
        "data/output/summary_report.txt",
        "data/output/tax_dashboard.png"
    ]
    
    send_email(subject, body, attachments)