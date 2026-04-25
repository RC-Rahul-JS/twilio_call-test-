from twilio.rest import Client
from dotenv import load_dotenv
import os
import time

# Load .env
load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

TO_NUMBER = os.getenv("TO_NUMBER")
FROM_NUMBER = os.getenv("FROM_NUMBER")

client = Client(account_sid, auth_token)

EXPECTED_DURATION = 2

def make_call():
    call = client.calls.create(
        to=TO_NUMBER,
        from_=FROM_NUMBER,
        twiml="""
        <Response>
            <Say language="hi-IN">
            नमस्कार, मैं सादापूर्णा ट्रेडर्स की ओर से बोल रहा हूँ।
            आपके खाते में बकाया राशि है।
            कृपया समय पर भुगतान करें। धन्यवाद।
            </Say>
        </Response>
        """
    )
    return call.sid