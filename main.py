import asyncio,os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from button import menu
from button import Kurslar
load_dotenv()


TOKEN =os.getenv("BOT_TOKEN")
Admin_Id=  8141531713

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Assalomu aleykum {message.from_user.full_name }",reply_markup=menu)

    # Command handler
@dp.message(Command("admin"))
async def command_admin_handler(message: Message) -> None:
    if Admin_Id==message.from_user.id:
         await message.answer("Admin panelga xush kelibsiz", reply_markup=admin_kb)
    else:
        await message.ansver("Menda bunday komanda yoq")


@dp.message(F.text=="🏫  Darslik haqida")
async def  info (msg:Message):
    await  msg.answer("""iT Live, [08.01.2026 10:32]
Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish -IT sohasida xizmatlarini yetkazib berish dan iborat. 
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yaqindan tanishtiradi. 
Shinam o‘quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")

@dp.message(F.text=="📚  matematika")
async def info_courses(message: Message) -> None:
    await message.answer("bizning kurslar",reply_markup=Kurslar)

@dp.message(F.text=="🔙Orqaga")
async def back  (msg:Message):
    await  msg .answer("Asosiy menyu",reply_markup=menu)

@dp.message(F.text == "🎈  fiskultura")
async def send_location (msg: Message):
    await  msg.answer("Bizning fiskultura")
    await  msg.answer_location( 40.49740685320598, 68.76730580787807)







# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
