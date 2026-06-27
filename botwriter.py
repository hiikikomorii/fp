import asyncio
import sys
from aiogram import Bot

TOKEN = "" # тут ваш токен от бота
GROUP_ID = -113018

bot = Bot(token=TOKEN)
input_lock = asyncio.Lock()

async def ainput(prompt=""):
    async with input_lock:
        if prompt:
            print(prompt, end="", flush=True)
        line = await asyncio.to_thread(sys.stdin.readline)
        return line.strip()

async def console_sender():
    print("Введите текст:")
    while True:
        text = await ainput("> ")
        
        if text.lower() == "exit":
            break
            
        if text:
            try:
                await bot.send_message(GROUP_ID, text)
                print("[+] Отправлено")
            except Exception as e:
                print(f"[-] Ошибка: {e}")

async def main():
    try:
        await console_sender()
    finally:
        await bot.session.close()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass