from aiogram.filters import Command
from aiogram.types import Message

def register_handlers(dp):
    @dp.message(Command("start"))
    async def start_handler(message: Message):
        await message.answer("Привет! Это Day 2. Напиши /help, чтобы увидеть команды.")

    @dp.message(Command("help"))
    async def help_handler(message: Message):
        await message.answer("Команды: /help, /about. Отправь текст — я повторю.")

    @dp.message(Command("about"))
    async def about_handler(message: Message):
        await message.answer("RPG Day 2 — структура и команды. Автор: ты.")

    @dp.message()
    async def echo_handler(message: Message) -> None:
        try:
            await message.send_copy(chat_id=message.chat.id)
        except TypeError:
            await message.answer("Хорошая попытка!")
