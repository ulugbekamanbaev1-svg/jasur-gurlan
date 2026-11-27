from sqlalchemy.ext.asyncio import AsyncSession

from app.models import StoreSettings

SETTINGS_ID = 1

DEFAULT_STORE_NAME = "Jasur Gurlan"

DEFAULT_HERO = {
    "hero_title_ru": "Стиль начинается с одежды",
    "hero_title_uz": "Uslub kiyimdan boshlanadi",
    "hero_title_uzc": "Услуб кийимдан бошланади",
    "hero_text_ru": (
        "Футболки, рубашки и одежда для всей семьи — "
        "качество и комфорт на каждый день."
    ),
    "hero_text_uz": (
        "Futbolkalar, ko'ylaklar va butun oila uchun kiyimlar — "
        "har kuni sifat va qulaylik."
    ),
    "hero_text_uzc": (
        "Футболкалар, кўйлаклар ва бутун оила учун кийимлар — "
        "ҳар куни сифат ва қулайлик."
    ),
}

OLD_STORE_NAMES = {
    "",
    "Uy Textile",
    "Farrux Shop",
    "Farrux shop",
    "Farrux shop (Hozorosp)",
}


async def get_store_settings(db: AsyncSession) -> StoreSettings:
    """Возвращает строку настроек, создавая её при первом обращении."""
    settings = await db.get(StoreSettings, SETTINGS_ID)
    changed = False

    if settings is None:
        settings = StoreSettings(id=SETTINGS_ID)
        db.add(settings)
        changed = True
    elif (settings.store_name or "").strip() in OLD_STORE_NAMES:
        settings.store_name = DEFAULT_STORE_NAME
        changed = True

    # Заполняем hero-секцию одежной тематикой, если она ещё не настроена.
    for field, value in DEFAULT_HERO.items():
        if not (getattr(settings, field) or "").strip():
            setattr(settings, field, value)
            changed = True

    if changed:
        await db.commit()
        await db.refresh(settings)

    return settings
