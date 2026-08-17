from aiogram import Bot
from aiogram.filters import CommandObject
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, ReactionTypeEmoji

class GRPMODE(StatesGroup):
    working = State()

async def entergroupmode(message: Message, command: CommandObject, state: FSMContext):
    if not command.args:
        await message.answer("ты укажи сначала group id или его название, братан")
        return

    group = command.args.strip().strip('"').strip("'")

    try:
        chat = await message.bot.get_chat(group)
        group_id = chat.id
        group_title = chat.title
    except Exception:
        await message.answer("нема у меня такой группы баран ты тупой")
        return

    await state.set_state(GRPMODE.working)
    await state.update_data(group_id=group_id, group_title=group_title)

    await message.answer(f"подключен grpmode к группе: {group_title}")
    await message.answer("теперь ВСЕ сообщения будут передаваться в группу\n")
    await message.answer("не флиртуй со мной, иначе это все перекину\n")
    await message.answer("выход -> /exit_grpmode\n")

async def exitgroupmode(message: Message, state: FSMContext):
    data = await state.get_data()
    title = data.get("group_title", "группы")
    await state.clear()
    await message.answer(f"grpmode отключён от {title}")

async def forward_any(message: Message, state: FSMContext):
    data = await state.get_data()
    group_id = data["group_id"]
    await message.copy_to(group_id)