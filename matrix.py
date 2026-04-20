from datetime import datetime


def reduce_to_single(n):

    while n > 9:
        n = sum(int(d) for d in str(n))
    return n


def get_year_number(year):
    """Считает число года (2025 → 9)"""
    return reduce_to_single(sum(int(d) for d in str(year)))


def get_month_number(month, year):
    """Считает число месяца"""
    year_num = get_year_number(year)
    total = month + year_num
    return reduce_to_single(total)


def get_day_number(day, month, year):
    """Считает число дня"""
    date_str = f"{day:02d}{month:02d}{year}"
    total = sum(int(d) for d in date_str)
    return reduce_to_single(total)


def get_forecast(num):
    """Возвращает прогноз для числа"""
    forecasts = {
        1: {"type": "🔥 Отличный",
            "text": "Год новых начинаний. Начинай новое дело, бери лидерство, ставь амбициозные цели. Не оглядывайся на прошлое."},
        2: {"type": "💀 Сложный",
            "text": "Год пассивности. Завершай старые дела, слушай интуицию, отдыхай. Не принимай важных решений на эмоциях."},
        3: {"type": "✅ Нормальный",
            "text": "Год общения и творчества. Общайся, путешествуй, учись новому. Не рискуй деньгами."},
        4: {"type": "🔥 Отличный",
            "text": "Год стабильности и финансов. Зарабатывай, вкладывай, строй планы. Избегай хаоса."},
        5: {"type": "💀 Плохой",
            "text": "Год конфликтов. Будь осторожен на дороге, контролируй эмоции. Избегай конфликтов."},
        6: {"type": "💀 Плохой",
            "text": "Год ограничений. Плати долги, терпи, помогай старшим. Не бери новых кредитов."},
        7: {"type": "✅ Нормальный", "text": "Год сюрпризов. Будь готов ко всему, действуй быстро, доверяй интуиции."},
        8: {"type": "💀 Плохой", "text": "Год обманов. Проверяй всё, не давай денег в долг, избегай азарта."},
        9: {"type": "🔥 Отличный", "text": "Год перемен. Закрывай долги, завершай проекты, начинай новую жизнь."}
    }
    return forecasts.get(num, {"type": "❓ Неизвестно", "text": "Нет данных"})


def calculate_life_path_number(date_str):
    """Рассчитывает число жизненного пути по дате рождения"""
    cleaned = date_str.replace('.', '').replace('-', '').replace('/', '')

    if not cleaned.isdigit() or len(cleaned) != 8:
        return None, "Неверный формат. Используй ДД.ММ.ГГГГ (например, 15.07.1993)"

    day = int(cleaned[0:2])
    month = int(cleaned[2:4])
    year = int(cleaned[4:8])

    try:
        datetime(year, month, day)
    except ValueError:
        return None, "Такой даты не существует!"

    # Складываем все цифры
    total = sum(int(d) for d in cleaned)
    result = reduce_to_single(total)

    return result, None


def main():
    print("=" * 50)
    print("🔮 НУМЕРОЛОГИЧЕСКИЙ КАЛЬКУЛЯТОР С ПРОГНОЗАМИ")
    print("=" * 50)

    while True:
        print("\n" + "-" * 40)
        date_str = input("📅 Введи дату рождения (ДД.ММ.ГГГГ): ").strip()

        if date_str.lower() in ('выход', 'exit', 'quit', 'q'):
            print("👋 До свидания!")
            break

        number, error = calculate_life_path_number(date_str)

        if error:
            print(f"❌ {error}")
            continue

        # Разбираем дату для прогнозов
        cleaned = date_str.replace('.', '').replace('-', '').replace('/', '')
        day = int(cleaned[0:2])
        month = int(cleaned[2:4])
        year = int(cleaned[4:8])

        print("\n" + "=" * 50)
        print(f"🎯 ТВОЁ ЧИСЛО ЖИЗНЕННОГО ПУТИ: {number}")
        print("=" * 50)

        # Планета по числу
        planets = {1: "☀️ Солнце", 2: "🌙 Луна", 3: "🪐 Юпитер", 4: "💰 Венера",
                   5: "⚔️ Марс", 6: "⛓️ Сатурн", 7: "⚡ Уран", 8: "🌊 Нептун", 9: "🔥 Плутон"}
        print(f"Твоя планета: {planets.get(number, '❓')}")

        # Прогноз на текущий год
        year_num = get_year_number(year)
        forecast_year = get_forecast(year_num)
        print(f"\n📅 ПРОГНОЗ НА {year} ГОД:")
        print(f"   Число года: {year_num} ({forecast_year['type']})")
        print(f"   {forecast_year['text']}")

        # Прогноз на текущий месяц
        month_num = get_month_number(month, year)
        forecast_month = get_forecast(month_num)
        print(f"\n📆 ПРОГНОЗ НА ТЕКУЩИЙ МЕСЯЦ:")
        print(f"   Число месяца: {month_num} ({forecast_month['type']})")
        print(f"   {forecast_month['text']}")

        # Прогноз на сегодня
        today = datetime.now()
        today_num = get_day_number(today.day, today.month, today.year)
        forecast_today = get_forecast(today_num)
        print(f"\n📌 ПРОГНОЗ НА СЕГОДНЯ ({today.strftime('%d.%m.%Y')}):")
        print(f"   Число дня: {today_num} ({forecast_today['type']})")
        print(f"   {forecast_today['text']}")

        print("\n" + "-" * 40)
        print("Введи другую дату или напиши 'выход' для завершения.")


if __name__ == "__main__":
    main()
