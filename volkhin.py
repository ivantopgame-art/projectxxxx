from datetime import datetime

# ==================== ОСНОВНЫЕ ФУНКЦИИ ====================

def reduce_to_single(n: int) -> int:
    """Редукция до одной цифры (1-9). Без мастер-чисел."""
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n


def sum_digits(s: str) -> int:
    """Сумма цифр в строке."""
    return sum(int(c) for c in s if c.isdigit())


def get_year_number(year: int = None) -> int:
    """Число года."""
    if year is None:
        year = datetime.now().year
    return reduce_to_single(sum_digits(str(year)))


def get_month_number(month: int, year: int = None) -> int:
    """Число месяца."""
    if year is None:
        year = datetime.now().year
    return reduce_to_single(month + get_year_number(year))


def get_day_number(day: int, month: int, year: int) -> int:
    """Число дня."""
    date_str = f"{day:02d}{month:02d}{year}"
    return reduce_to_single(sum_digits(date_str))


def forecast_text(num: int) -> dict:
    """Текст прогноза по числу."""
    forecasts = {
        1: {"type": "🔥 Отличный", "planet": "☀️ Солнце",
            "text": "Начинай новое дело, бери лидерство, ставь цели. Не оглядывайся на прошлое."},
        2: {"type": "💀 Сложный", "planet": "🌙 Луна",
            "text": "Завершай старые дела, слушай интуицию, отдыхай. Не принимай важных решений на эмоциях."},
        3: {"type": "✅ Нормальный", "planet": "🪐 Юпитер",
            "text": "Общайся, путешествуй, учись новому. Не рискуй деньгами."},
        4: {"type": "🔥 Отличный", "planet": "💰 Венера",
            "text": "Зарабатывай, вкладывай, строй планы. Избегай хаоса."},
        5: {"type": "💀 Плохой", "planet": "⚔️ Марс",
            "text": "Будь осторожен на дороге, контролируй эмоции. Избегай конфликтов."},
        6: {"type": "💀 Плохой", "planet": "⛓️ Сатурн",
            "text": "Плати долги, терпи, помогай старшим. Не бери новых кредитов."},
        7: {"type": "✅ Нормальный", "planet": "⚡ Уран",
            "text": "Будь готов ко всему, действуй быстро, доверяй интуиции."},
        8: {"type": "💀 Плохой", "planet": "🌊 Нептун",
            "text": "Проверяй всё, не давай денег в долг, избегай азарта."},
        9: {"type": "🔥 Отличный", "planet": "🔥 Плутон",
            "text": "Закрывай долги, завершай проекты, начинай новую жизнь."}
    }
    return forecasts.get(num, {"type": "❓ Неизвестно", "planet": "❓", "text": "Нет данных"})


# ==================== ГЕМАТРИЯ ====================

# Русский алфавит (А=36, Б=37, ... Я=68)
RUS_GEMATRIA = {chr(ord('А') + i): 36 + i for i in range(32)}
RUS_GEMATRIA.update({chr(ord('а') + i): 36 + i for i in range(32)})  # строчные
RUS_GEMATRIA['Ё'] = 42
RUS_GEMATRIA['ё'] = 42
RUS_GEMATRIA['Ъ'] = 63
RUS_GEMATRIA['ъ'] = 63
RUS_GEMATRIA['Ы'] = 64
RUS_GEMATRIA['ы'] = 64
RUS_GEMATRIA['Ь'] = 65
RUS_GEMATRIA['ь'] = 65
RUS_GEMATRIA['Э'] = 66
RUS_GEMATRIA['э'] = 66
RUS_GEMATRIA['Ю'] = 67
RUS_GEMATRIA['ю'] = 67
RUS_GEMATRIA['Я'] = 68
RUS_GEMATRIA['я'] = 68

# Английский алфавит (a=36, b=37, ... z=61)
ENG_GEMATRIA = {chr(ord('a') + i): 36 + i for i in range(26)}
ENG_GEMATRIA.update({chr(ord('A') + i): 36 + i for i in range(26)})


def gematria_sum(word: str, lang: str = 'rus') -> int:
    """Сумма гематрии слова."""
    gematria = RUS_GEMATRIA if lang == 'rus' else ENG_GEMATRIA
    total = 0
    for ch in word:
        if ch in gematria:
            total += gematria[ch]
    return total


def gematria_reduce(word: str, lang: str = 'rus') -> int:
    """Сокращённое число гематрии (1-9)."""
    return reduce_to_single(gematria_sum(word, lang))


# ==================== ПСИХОМАТРИЦА ====================

def calculate_psychomatrix(day: int, month: int, year: int) -> list:
    """Расчёт психоматрицы (квадрата Пифагора) по дате рождения."""
    # Рабочие числа
    digits = [int(d) for d in f"{day:02d}{month:02d}{year}"]
    r1 = sum(digits)
    r2 = reduce_to_single(r1)
    r3 = r1 - 2 * (day // 10 if day >= 10 else 0)
    r4 = reduce_to_single(r3)

    # Все числа для подсчёта
    all_numbers = digits + [int(d) for d in str(r1)] + [int(d) for d in str(r2)] + \
                  [int(d) for d in str(r3)] + [int(d) for d in str(r4)]

    # Подсчёт цифр 1-9
    matrix = [all_numbers.count(i) for i in range(1, 10)]
    return matrix


# ==================== ОБЪЕДИНЁННАЯ МАТРИЦА ====================

def unified_matrix(birth_date: tuple, surname: str, name: str, patronymic: str, lang: str = 'rus') -> list:
    """Объединённая матрица силы (психоматрица + гематрия ФИО)."""
    day, month, year = birth_date
    psychomatrix = calculate_psychomatrix(day, month, year)

    # Числа гематрии
    surname_num = gematria_reduce(surname, lang)
    name_num = gematria_reduce(name, lang)
    patronymic_num = gematria_reduce(patronymic, lang)

    # Добавляем +1 к соответствующим столбцам
    result = psychomatrix.copy()
    for num in [surname_num, name_num, patronymic_num]:
        if 1 <= num <= 9:
            result[num-1] += 1

    return result


# ==================== ПРОГНОЗЫ ====================

def forecast_for_date(day: int, month: int, year: int) -> dict:
    """Прогноз на конкретную дату."""
    return {
        "year": {"num": get_year_number(year), **forecast_text(get_year_number(year))},
        "month": {"num": get_month_number(month, year), **forecast_text(get_month_number(month, year))},
        "day": {"num": get_day_number(day, month, year), **forecast_text(get_day_number(day, month, year))}
    }


def forecast_today() -> dict:
    """Прогноз на сегодня."""
    today = datetime.now()
    return forecast_for_date(today.day, today.month, today.year)


# ==================== ИНТЕРФЕЙС ====================

def print_forecast(forecast: dict, title: str = ""):
    """Красивый вывод прогноза."""
    if title:
        print(f"\n📌 {title}")
    print(f"   Число: {forecast['num']} ({forecast['type']})")
    print(f"   Планета: {forecast['planet']}")
    print(f"   {forecast['text']}")


def print_matrix(matrix: list):
    """Вывод матрицы 3x3."""
    print("\n┌─────┬─────┬─────┐")
    for i in range(0, 9, 3):
        print(f"│  {matrix[i]}  │  {matrix[i+1]}  │  {matrix[i+2]}  │")
        if i < 6:
            print("├─────┼─────┼─────┤")
    print("└─────┴─────┴─────┘")


def main():
    print("=" * 60)
    print("🔮 МЕТОД ВОЛЬХИНА  — ПОЛНЫЙ РАСЧЁТ")
    print("=" * 60)

    # Ввод даты рождения3
    while True:
        birth_str = input("\n📅 Дата рождения (ДД.ММ.ГГГГ): ").strip()''
        try:
            day, month, year = map(int, birth_str.split('.'))
            datetime(year, month, day)
            break
        except:
            print("❌ Неверный формат или дата. Попробуй ещё раз.")

    # Ввод ФИО
    surname = input("📝 Фамилия: ").strip()
    name = input("📝 Имя: ").strip()
    patronymic = input("📝 Отчество: ").strip()

    # Язык
    lang = input("🌐 Язык (rus/eng): ").strip().lower() or 'rus'

    # Расчёт матрицы
    matrix = unified_matrix((day, month, year), surname, name, patronymic, lang)

    print("\n" + "=" * 60)
    print("🎯 ТВОЯ ОБЪЕДИНЁННАЯ МАТРИЦА СИЛЫ")
    print("=" * 60)
    print_matrix(matrix)

    # Расшифровка каналов
    channels = ["1. Лидерство", "2. Контакты", "3. Логика", "4. Деньги",
                "5. Интуиция", "6. Здоровье", "7. Удача", "8. Защита", "9. Ум"]
    print("\n📊 РАСШИФРОВКА КАНАЛОВ:")
    for i, (ch, val) in enumerate(zip(channels, matrix)):
        status = "🔥 сильный" if val >= 3 else "✅ средний" if val >= 1 else "💀 слабый"
        print(f"   {ch}: {val} — {status}")

    # Прогнозы
    print("\n" + "=" * 60)
    print("🔮 ПРОГНОЗЫ")
    print("=" * 60)

    today_forecast = forecast_today()
    print_forecast(today_forecast["year"], f"ГОД {datetime.now().year}")
    print_forecast(today_forecast["month"], f"МЕСЯЦ {datetime.now().month}")
    print_forecast(today_forecast["day"], f"СЕГОДНЯ ({datetime.now().strftime('%d.%m.%Y')})")

    # Дополнительный прогноз по желанию
    if input("\n📅 Сделать прогноз на другую дату? (да/нет): ").strip().lower() in ('да', 'yes', 'y'):
        while True:
            date_str = input("Введи дату (ДД.ММ.ГГГГ): ").strip()
            try:
                d, m, y = map(int, date_str.split('.'))
                datetime(y, m, d)
                break
            except:
                print("❌ Неверный формат.")
        other = forecast_for_date(d, m, y)
        print_forecast(other["year"], f"ГОД {y}")
        print_forecast(other["month"], f"МЕСЯЦ {m}")
        print_forecast(other["day"], f"ДЕНЬ {d}.{m}.{y}")

    print("\n👋 До свидания!")


if __name__ == "__main__":
    main()