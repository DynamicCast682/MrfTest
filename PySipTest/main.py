import asyncio
from PySIP.sip_account import SipAccount
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize SIP account with credentials from .env file
account = SipAccount(
    'SIP02SZUU041YB@ip.beeline.ru',
    'asyUIjh58H!',
    'ip.beeline.ru',
    connection_type="UDP",
)

@account.on_incoming_call
async def handle_incoming_call(call):
    await call.accept()
    await call.call_handler.say("We have received your call successfully")

async def main():
    # Register the SIP account
    await account.register()
    await asyncio.Event().wait()
    # # Make a call to a test number (e.g., '111')
    # call = account.make_call("+79853971011")
    # call_task = asyncio.create_task(call.start())

    # # # Run the appointment booking bot
    # # await appointment_booking_bot(call.call_handler, customer_name="John")

    # # Wait for the call to complete, then unregister
    # await call_task
    # await account.unregister()

if __name__ == "__main__":
    asyncio.run(main())