"""Тексты и ссылки бота согласно ТЗ."""

WELCOME_TEXT = (
    "Здравствуйте! Это бот-помощник Министерства социальной политики "
    "Калининградской области.\n\n"
    "Готов оказать Вам помощь по ряду вопросов.\n\n"
    "Нажимая «Начать», вы принимаете Политику конфиденциальности."
)

INFO_SERVICES_TEXT = (
    "Для поиска информации о государственных услугах и мерах социальной "
    "поддержки Вы можете воспользоваться следующими ресурсами:"
)

APPEAL_TEXT = (
    "Направить обращение в Министерство социальной политики "
    "Калининградской области Вы можете:\n\n"
    "1. По почтовому адресу: 236016, г. Калининград, ул. Клиническая, д. 3.\n"
    "2. Через электронную приемную, доступную по ссылке ниже.\n"
    "3. С использованием Платформы обратной связи (ПОС).\n"
    "4. Через официальные страницы Министерства в социальных сетях.\n\n"
    "Для получения дополнительной информации о порядке организации личного "
    "приема в Министерстве можно обратиться по телефонам: "
    "8 (4012) 599-662, 8 (4012) 599-611."
)

QUALITY_TEXT = (
    "У Вас есть возможность принять участие в опросах и оценить качество "
    "предоставленных государственных услуг или мер социальной поддержки, "
    "рассмотрения обращений и запросов, доступность информации о деятельности "
    "Министерства социальной политики Калининградской области. "
    "Ваше мнение важно для нас!"
)

SURVEY_TEXT = "Выберите опрос:"

URLS = {
    "social": "https://social.gov39.ru/",
    "posobie": "https://posobie.gov39.ru/",
    "trud": "https://39trud.ru/",
    "e_services": (
        "https://social.gov39.ru/activities/predostavlenie-gosudarstvennykh-uslug-"
        "v-elektronnom-vide/spisok-uslug-ministerstva-predostavlyaemykh-v-elektronnom-vide/"
    ),
    "internet_reception": (
        "https://social.gov39.ru/obrashcheniya-grazhdan/informatsiya/internet-priemnaya/"
    ),
    "pos": "https://pos.gosuslugi.ru/landing/",
    "vk": "http://vk.com/id508104129",
    "ok": "https://ok.ru/profile/572095320952",
    "quality_services": (
        "https://social.gov39.ru/obrashcheniya-grazhdan/otsenit-kachestvo-uslug/"
        "otsenit-kachestvo-predostavlyaemykh-uslug/"
    ),
    "quality_measures": (
        "https://social.gov39.ru/obrashcheniya-grazhdan/otsenit-kachestvo-uslug/"
        "otsenit-kachestvo-predostavleniya-mer-sotsialnoy-podderzhki/"
    ),
    "quality_appeals": (
        "https://social.gov39.ru/obrashcheniya-grazhdan/otsenit-kachestvo-uslug/"
        "otsenit-kachestvo-rassmotreniya-obrashcheniy-i-zaprosov/"
    ),
    "quality_info": (
        "https://social.gov39.ru/obrashcheniya-grazhdan/otsenit-kachestvo-uslug/"
        "otsenit-kachestvo-sostav-i-dostupnost-informatsii-o-deyatelnosti-"
        "ministerstva-sotsialnoy-politiki-ka/"
    ),
    "survey_accessibility": (
        "https://social.gov39.ru/obratnaya-svyaz-oprosy/oprosy/"
        "anketa-issledovanie-dostupnosti-dlya-invalidov-i-inykh-malomobilnykh-grupp-"
        "naseleniya-obektov-i-uslu/"
    ),
    "survey_rehab": "https://social.gov39.ru/oprosy/reabil-abil/",
}

MENU_ITEMS = [
    ("info_services", "Информация о госуслугах и мерах поддержки"),
    ("e_services", "Услуги в электронном виде"),
    ("appeal", "Подать обращение"),
    ("quality", "Оценить качество услуг/сервисов"),
    ("survey", "Принять участие в опросе"),
    ("cspn", "Территориальные отделы ОГКУ «ЦСПН»"),
    ("employment", "Территориальные подразделения ЦЗН"),
    ("family", "Территориальные отделения ГБУСО «ЦСПСД»"),
]
