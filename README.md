# Получение списка праздников через Holiday API / Retrieving a list of holidays via the Holiday API / 通过Holiday API获取节假日列表

Скрипт на Python, который подключается к стороннему API и выводит красивый список праздников на заданный год и страну. / A Python script that connects to a third‑party API and outputs a nice list of holidays for a given year and country. / 一个用Python编写的脚本，它连接到第三方API，并以美观的列表形式显示指定年份和国家的节假日。

## Как установить? / How to download? / 如何安装？

1. Убедитесь, что у вас установлен Python 3. / Make sure you have Python 3 installed. / 请确保您已安装 Python 3。
2. Установите необходимые зависимости. Для этого в терминале выполните команду: / Install the necessary dependencies. To do this, run the following command in the terminal: / 安装所需的依赖项。 为此，请在终端中执行以下命令：
    ```bash
    pip install -r requirements.txt
(Если файла requirements.txt нет, установите вручную: pip install requests python dotenv / If the requirements.txt file is missing, install it manually: pip install requests python dotenv / 如果要求。txt文件丢失，手动安装：pip install requests python dotenv)
3. Для работы скрипта необходим ключ доступа. Зарегестрируйтесь на сайте Calendarific и получите бесплатный API-ключ в личном кабинете. / The script requires an access key. Register on the Calendarific website and get a free API key in your personal account. / 脚本需要访问密钥才能运行。 请在Calendarific网站注册，并在个人中心获取免费的API密钥。
4. Создайте в корневой папке проекта файл с названием .env и запишите туда ваш ключ в следующем формате: / Create a file named .env in the project’s root folder and write your key there in the following format: / 在项目的根文件夹中创建一个名称为的文件。按以下格式设置并在那里写入您的密钥:
    ```bash
    HOLIDAY_API_KEY=ваш_полученный_ключ_здесь

## Как запустить проект? / How to launch? / 怎么启动？

Запустите основной файл скрипта через терминал: / Run the main script file via the terminal: / 通过终端运行主脚本文件：
    ```bash
    python main.py

Скрипт сделает запрос к API и выведет в консоль список праздников с датами и описанием. / The script will make a request to the API and output a list of holidays with dates and descriptions to the console. / 脚本将向API发送请求，并在控制台中输出一个包含节日日期和说明的列表。

Например: / For example: / 例如：
    ```bash
    Дата: 21 декабря
    Название праздника: December Solstice
    Описание: Substitute Holiday for New Year Holiday is a substitute holiday in Russia


## Цель проекта / The goal of the project / 项目目标

Код написан в образовательных целях. Проект демонстрирует навыки работы с HTTP-запросами (библиотека requests), обработкой JSON-данных, а также безопасным хранением секретных ключей с помощью переменных окружения (python-dotenv). / The code was written for educational purposes. The project demonstrates skills in working with HTTP requests (the requests library), processing JSON data, and securely storing secret keys using environment variables (python-dotenv). / 该代码仅用于教学目的。  该项目展示了处理 HTTP 请求（requests 库）、处理 JSON 数据以及通过环境变量（python-dotenv）安全存储密钥的技能。
