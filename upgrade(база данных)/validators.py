import re

_phone_re = re.compile(r"^\+?\d{10,15}$")
_email_re = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def v_full_name(value: str) -> str:
    value = (value or "").strip()
    if len(value) < 5 or " " not in value:
        raise ValueError("ФИО минимум 5 символов и с пробелом. Понял? (Иванов Иван).")
    return value

def v_age(value: str) -> int:
    value = (value or "").strip()
    if not value.isdigit():
        raise ValueError("броооо возраст должен быть числом.")
    age = int(value)
    if age < 14 or age > 80:
        raise ValueError("Возраст только от 14 до 80. Понятно?")
    return age

def v_group(value: str) -> str:
    value = (value or "").strip()
    if len(value) < 2:
        raise ValueError("бедний группа слишком короткая.")
    return value

def v_phone(value: str) -> str:
    value = (value or "").strip().replace(" ", "").replace("-", "")
    if not _phone_re.match(value):
        raise ValueError("Телефон: +996XXXXXXXXX (10–15 цифр).")
    return value

def v_email(value: str) -> str:
    value = (value or "").strip()
    if not _email_re.match(value):
        raise ValueError("Email должен быть похож на yajguevreev@gmail.com")
    return value

def v_city(value: str) -> str:
    value = (value or "").strip()
    if len(value) < 2:
        raise ValueError("Город коротковат.")
    return value

def v_university(value: str) -> str:
    value = (value or "").strip()
    if len(value) < 2:
        raise ValueError("Уник мега короткий.")
    return value

def v_faculty(value: str) -> str:
    value = (value or "").strip()
    if len(value) < 2:
        raise ValueError("Факультет ультра короткий.")
    return value

def v_course(value: str) -> int:
    value = (value or "").strip()
    if not value.isdigit():
        raise ValueError("Курс должен быть числом. Аыыаа понял?")
    course = int(value)
    if course < 1 or course > 6:
        raise ValueError("Курс от 1 до 6.")
    return course

def v_student_id(value: str) -> str:
    value = (value or "").strip()
    if len(value) < 4:
        raise ValueError("Студбилет/ID слишком короткий.")
    return value