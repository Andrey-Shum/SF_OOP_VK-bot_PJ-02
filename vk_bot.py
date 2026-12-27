import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from vk_api.utils import get_random_id

from config import GROUP_ID, TOKEN


class VKBot:
    def __init__(self):
        if not TOKEN:
            raise ValueError(
                "Токен VK не найден. Добавьте VK_TOKEN в файл .env."
            )

        self.vk_session = vk_api.VkApi(token=TOKEN)
        self.long_poll = VkBotLongPoll(
            self.vk_session,
            GROUP_ID
        )
        self.api = self.vk_session.get_api()

    def send_message(self, peer_id, message):
        self.api.messages.send(
            peer_id=peer_id,
            message=message,
            random_id=get_random_id()
        )

    def listen(self):
        print("VK-бот запущен. Ожидание сообщений...")

        for event in self.long_poll.listen():
            if event.type == VkBotEventType.MESSAGE_NEW:
                message = event.obj.message
                peer_id = message["peer_id"]
                text = message["text"]

                print(f"Получено сообщение: {text}")

                self.send_message(
                    peer_id,
                    "Бот получил ваше сообщение."
                )
