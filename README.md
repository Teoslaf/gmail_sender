# Gmail Personalized Email Sender

A Python script that sends personalized emails through Gmail, sending them individually (not BCC) with custom names.

## Features

- ✅ Sends emails one by one (not BCC)
- ✅ Personalizes each email with recipient's name
- ✅ Easy-to-edit JSON recipient list
- ✅ Built-in rate limiting to avoid Gmail limits
- ✅ Error handling and progress tracking
- ✅ Uses Gmail App Passwords for security

## Setup

### 1. Enable Gmail App Password

1. Go to your Google Account settings
2. Enable 2-Factor Authentication if not already enabled
3. Go to Security → App passwords
4. Generate a new app password for "Mail"
5. Save this password (you'll need it to run the script)

### 2. Edit Recipients

Edit `recipients.json` with your actual recipients:

```json
[
  {
    "name": "John Doe",
    "email": "john.doe@example.com"
  },
  {
    "name": "Jane Smith",
    "email": "jane.smith@example.com"
  }
]
```

## Usage

Run the script:

```bash
python3 gmail_sender.py
```

The script will prompt you for:

- Your Gmail address
- Your Gmail App Password
- Email subject
- Email message (use `{name}` for personalization)

Example message: `Hello {name}, hope you're having a great day!`

## Security Notes

- Never use your regular Gmail password - only use App Passwords
- Keep your App Password secure and don't share it
- The script includes a 2-second delay between emails to respect Gmail's rate limits

## Troubleshooting

**"Authentication failed"**: Make sure you're using an App Password, not your regular password

**"Connection refused"**: Check your internet connection and Gmail settings

**Rate limiting**: The script includes delays, but if you're sending many emails, consider increasing the delay
