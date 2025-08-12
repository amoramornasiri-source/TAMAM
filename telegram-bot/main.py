import asyncio
from telethon import TelegramClient, errors
import os

phone_number = "+989115729485"
api_id = 23891573
api_hash = "4dba8ea1b9b441056aa115d1d85c572e"

client = TelegramClient('session', api_id, api_hash)

async def main():
    await client.start(phone=phone_number)
    print(f"Logged in as {phone_number}")

    target = input("لطفا لینک گروه یا یوزرنیم را وارد کنید (مثلاً https://t.me/yourgroup): ").strip()
    text_to_send = input("لطفا متن پیام را وارد کنید: ").strip()

    try:
        entity = await client.get_entity(target)

        # بررسی عضویت و جوین شدن اگر عضو نیست
        is_member = False
        try:
            async for participant in client.iter_participants(entity):
                if participant.phone and participant.phone == phone_number.lstrip('+'):
                    is_member = True
                    break
        except errors.ChatAdminRequiredError:
            # اگر اجازه مشاهده اعضا را نداشته باشد، فرض می‌کنیم عضو نیست
            is_member = False

        if not is_member:
            from telethon.tl.functions.channels import JoinChannelRequest
            print("عضو گروه نیستید، در حال جوین شدن...")
            try:
                await client(JoinChannelRequest(entity))
                print("با موفقیت به گروه پیوستید.")
            except Exception as e:
                print(f"خطا در جوین شدن به گروه: {e}")
                return
        else:
            print("شما عضو گروه هستید.")

        while True:
            try:
                await client.send_message(entity, text_to_send)
                print("پیام ارسال شد.")
            except Exception as e:
                print(f"خطا در ارسال پیام: {e}")

            await asyncio.sleep(60)

    except Exception as e:
        print(f"خطا در دریافت گروه یا ارسال پیام: {e}")

if __name__ == "__main__":
    asyncio.run(main())
