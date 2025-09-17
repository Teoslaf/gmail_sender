#!/usr/bin/env python3
"""
Gmail Personalized Email Sender
Sends individual emails to recipients with personalized greetings
"""

import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import json
import os
import uuid
from datetime import datetime
from typing import List, Dict

class GmailSender:
    def __init__(self, email: str, password: str):
        self.email = email
        self.password = password
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        
    def send_personalized_emails(self, recipients: List[Dict], subject: str, 
                               message_template: str, delay: int = 2):
        """
        Send personalized emails to a list of recipients in one thread
        
        Args:
            recipients: List of dicts with 'name' and 'email' keys
            subject: Email subject line
            message_template: Email body with {name} placeholder
            delay: Seconds to wait between emails (to avoid rate limiting)
        """
        
        try:
            # Connect to Gmail SMTP server
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email, self.password)
            
            print(f"✅ Connected to Gmail SMTP server")
            print(f"📧 Sending {len(recipients)} personalized emails in one thread...\n")
            
            # Generate thread identifiers for email threading
            thread_id = f"<{uuid.uuid4()}@gmail.com>"
            timestamp = datetime.now().strftime("%a, %d %b %Y %H:%M:%S %z")
            
            sent_count = 0
            failed_count = 0
            
            for i, recipient in enumerate(recipients):
                try:
                    # Create personalized message
                    msg = MIMEMultipart()
                    msg['From'] = self.email
                    msg['To'] = recipient['email']
                    msg['Subject'] = subject
                    
                    # Threading headers to group emails in one conversation
                    if i == 0:
                        # First email starts the thread
                        msg['Message-ID'] = thread_id
                    else:
                        # Subsequent emails reference the thread
                        msg['Message-ID'] = f"<{uuid.uuid4()}@gmail.com>"
                        msg['In-Reply-To'] = thread_id
                        msg['References'] = thread_id
                    
                    # Replace {name} placeholder with actual name
                    personalized_message = message_template.format(name=recipient['name'])
                    msg.attach(MIMEText(personalized_message, 'plain'))
                    
                    # Send email
                    server.send_message(msg)
                    sent_count += 1
                    
                    print(f"✅ Sent to {recipient['name']} ({recipient['email']})")
                    
                    # Add delay between emails
                    if delay > 0:
                        time.sleep(delay)
                        
                except Exception as e:
                    failed_count += 1
                    print(f"❌ Failed to send to {recipient['name']} ({recipient['email']}): {e}")
            
            server.quit()
            
            print(f"\n📊 Summary:")
            print(f"   ✅ Successfully sent: {sent_count}")
            print(f"   ❌ Failed: {failed_count}")
            print(f"   🧵 All emails grouped in one thread")
            
        except Exception as e:
            print(f"❌ Connection error: {e}")
            print("💡 Make sure you're using an App Password, not your regular Gmail password")

def load_recipients(filename: str = "recipients.json") -> List[Dict]:
    """Load recipients from JSON file"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ {filename} not found. Creating sample file...")
        create_sample_recipients(filename)
        return load_recipients(filename)

def create_sample_recipients(filename: str = "recipients.json"):
    """Create a sample recipients file"""
    sample_recipients = [
        {"name": "John Doe", "email": "[email]"},
        {"name": "Jane Smith", "email": "[email]"},
        {"name": "Bob Johnson", "email": "[email]"}
    ]
    
    with open(filename, 'w') as f:
        json.dump(sample_recipients, f, indent=2)
    
    print(f"✅ Created {filename} with sample data")
    print(f"📝 Please edit {filename} with your actual recipients")

def load_message_template(filename: str = "message.txt") -> str:
    """Load message template from file"""
    try:
        with open(filename, 'r') as f:
            return f.read().strip()
    except FileNotFoundError:
        print(f"❌ {filename} not found. Creating sample file...")
        with open(filename, 'w') as f:
            f.write("Hello {name}, hope you're doing well!")
        return "Hello {name}, hope you're doing well!"

def main():
    print("📧 Gmail Personalized Email Sender")
    print("=" * 40)
    
    # Hardcoded configuration
    gmail_email = "xxx@gmail.com"
    gmail_password = "password"
    subject = "subject"
    
    print(f"📧 Using email: {gmail_email}")
    print(f"📝 Subject: {subject}")
    
    # Load recipients and message
    recipients = load_recipients()
    message_template = load_message_template()
    
    if not recipients:
        print("❌ No recipients found")
        return
    
    print(f"\n📋 Found {len(recipients)} recipients:")
    for i, recipient in enumerate(recipients, 1):
        print(f"   {i}. {recipient['name']} ({recipient['email']})")
    
    print(f"\n💬 Message template: {message_template}")
    
    # Preview first email
    print(f"\n🔍 Preview for {recipients[0]['name']}:")
    print(f"Subject: {subject}")
    print(f"Message: {message_template.format(name=recipients[0]['name'])}")
    
    # Send emails automatically (no confirmation prompt)
    print(f"\n🚀 Sending {len(recipients)} emails...")
    sender = GmailSender(gmail_email, gmail_password)
    sender.send_personalized_emails(recipients, subject, message_template)

if __name__ == "__main__":
    main()