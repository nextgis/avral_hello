import time

from avral.i18n import LStr
from avral.io import Input, IntType, Output, StringType
from avral.operation import AvralOperation


class HelloTool(AvralOperation):
    avral_name = "hello"

    avral_alias = LStr(
        en="Hello, World!",
        ru="Привет, Мир!",
    )

    avral_description = LStr(
        en="Allows to test Toolbox service. Returns a greeting string for a given name.",
        ru="Тестирование сервиса Toolbox. Возвращает строку приветствия для заданного имени.",
    )

    # Input parameters
    name: Input[StringType] = StringType(
        alias=LStr(en="Name", ru="Имя"),
        description=LStr(
            en="Please, type your name.",
            ru="Пожалуйста, укажите, как к вам обращаться.",
        ),
    )

    sleep: Input[IntType] = IntType(
        alias=LStr(en="Delayed start", ru="Отложенный запуск"),
        description=LStr(
            en="You can set a delay for the tool's run in seconds.",
            ru="Можно отложить запуск инструмента, указав задержку в секундах.",
        ),
        optional=True,
    )

    # Output parameters
    result: Output[StringType] = StringType(
        alias=LStr(en="", ru=""),
        description=LStr(en="", ru=""),
    )

    def _do_work(self):
        name_value = self.get_input("name")

        if sleep_value := self.get_input("sleep"):
            assert type(sleep_value) is int
            sleep_value = min(sleep_value, 600)
            self.logger.info("Sleeping %d seconds", sleep_value)
            time.sleep(sleep_value)

        language = self.get_language()
        hello = "Hello"
        if language == "ru":
            hello = "Привет"

        result = f"{hello}, {name_value}!"
        self.set_output("result", result)


class GoodbyeTool(AvralOperation):
    avral_name = "goodbye"

    avral_alias = LStr(
        en="Goodbye, Earthlings!",
        ru="Прощайте, земляне!",
    )

    avral_description = LStr(
        en="Returns a farewell string.",
        ru="Возвращает строку прощания.",
    )

    sleep: Input[IntType] = IntType(
        alias=LStr(en="Delayed start", ru="Отложенный запуск"),
        description=LStr(
            en="Delay departure for a given number of seconds.",
            ru="Отложить отбытиe на заданное количество секунд.",
        ),
        optional=True,
    )

    result: Output[StringType] = StringType(
        alias=LStr(en="", ru=""),
        description=LStr(en="", ru=""),
    )

    def _do_work(self):
        if sleep_value := self.get_input("sleep"):
            assert type(sleep_value) is int
            sleep_value = min(sleep_value, 600)
            self.logger.info("Waiting %d seconds", sleep_value)
            time.sleep(sleep_value)

        match self.get_language():
            case "ru":
                result = "Всего хорошего, и спасибо за рыбу! 🐬"
            case _:
                result = "So long, and thanks for all the fish! 🐬"

        self.set_output("result", result)
