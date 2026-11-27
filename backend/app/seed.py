from sqlalchemy import func, select

from app.database import AsyncSessionLocal
from app.models import Category, Product, ProductColor, ProductVariant

CATEGORIES = [
    ("mens-clothing", "Мужская одежда", "Erkaklar kiyimi", "Эркаклар кийими", 1),
    ("womens-clothing", "Женская одежда", "Ayollar kiyimi", "Аёллар кийими", 2),
    ("kids-clothing", "Детская одежда", "Bolalar kiyimi", "Болалар кийими", 3),
    ("accessories", "Аксессуары", "Aksessuarlar", "Аксессуарлар", 4),
]

COTTON = ("100% хлопок", "100% paxta", "100% пахта")
COTTON_ELASTANE = (
    "Хлопок 95% / эластан 5%",
    "Paxta 95% / elastan 5%",
    "Пахта 95% / эластан 5%",
)
DENIM = ("Деним", "Denim", "Деним")
JERSEY = ("Трикотаж", "Trikotaj", "Трикотаж")
POLYESTER = ("Полиэстер", "Poliester", "Полиэстер")

PRODUCTS = [
    {
        "slug": "tshirt-basic",
        "category": "mens-clothing",
        "names": ("Футболка «Базовая»", "«Basic» futbolka", "«Басик» футболка"),
        "descriptions": (
            "Классическая футболка из мягкого хлопка. Прямой крой, аккуратные швы и комфорт на каждый день.",
            "Yumshoq paxtadan tayyorlangan klassik futbolka. To'g'ri bichim, toza tikuv va har kuni qulaylik.",
            "Юмшоқ пахтадан тайёрланган классик футболка. Тўғри бичим, тоза тикув ва ҳар куни қулайлик.",
        ),
        "materials": COTTON,
        "image": "/static/products/tshirt-basic.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": True,
        "variants": [
            ("S", None, None, 89000),
            ("M", None, None, 89000),
            ("L", None, None, 99000),
            ("XL", None, None, 99000),
            ("XXL", None, None, 109000),
        ],
        "colors": [
            ("Белый", "Oq", "Оқ", "#f6f2e9"),
            ("Чёрный", "Qora", "Қора", "#2f2f2f"),
            ("Серый", "Kulrang", "Кулранг", "#a8a69f"),
        ],
    },
    {
        "slug": "shirt-classic",
        "category": "mens-clothing",
        "names": ("Рубашка «Классик»", "«Klassik» ko'ylak", "«Классик» кўйлак"),
        "descriptions": (
            "Строгая рубашка из плотного хлопка. Подходит для офиса и повседневных образов.",
            "Zich paxtadan tayyorlangan jiddiy ko'ylak. Ofis va kundalik uslub uchun mos.",
            "Зич пахтадан тайёрланган жиддий кўйлак. Офис ва кундалик услуб учун мос.",
        ),
        "materials": COTTON,
        "image": "/static/products/shirt-classic.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": True,
        "variants": [
            ("S", None, None, 189000),
            ("M", None, None, 189000),
            ("L", None, None, 199000),
            ("XL", None, None, 209000),
            ("XXL", None, None, 219000),
        ],
        "colors": [
            ("Белый", "Oq", "Оқ", "#f6f2e9"),
            ("Голубой", "Moviy", "Мовий", "#a9c0cf"),
            ("Синий", "Ko'k", "Кўк", "#4b6a8f"),
        ],
    },
    {
        "slug": "hoodie-urban",
        "category": "mens-clothing",
        "names": ("Худи «Урбан»", "«Urban» xudi", "«Урбан» худи"),
        "descriptions": (
            "Тёплое худи с капюшоном и мягкой подкладкой. Свободный крой для города и прогулок.",
            "Qalpoqli va yumshoq astarli issiq xudi. Shahar va sayr uchun erkin bichim.",
            "Қалпоқли ва юмшоқ астарли иссиқ худи. Шаҳар ва сайр учун эркин бичим.",
        ),
        "materials": COTTON_ELASTANE,
        "image": "/static/products/hoodie-urban.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": False,
        "variants": [
            ("S", None, None, 249000),
            ("M", None, None, 249000),
            ("L", None, None, 269000),
            ("XL", None, None, 279000),
            ("XXL", None, None, 289000),
        ],
        "colors": [
            ("Графитовый", "Grafit", "Графит", "#4a4a45"),
            ("Бежевый", "Bej", "Беж", "#d9c7ad"),
            ("Зелёный", "Yashil", "Яшил", "#8a9a86"),
        ],
    },
    {
        "slug": "womens-tshirt-minimal",
        "category": "womens-clothing",
        "names": (
            "Футболка женская «Минимал»",
            "«Minimal» ayollar futbolkasi",
            "«Минимал» аёллар футболкаси",
        ),
        "descriptions": (
            "Женская футболка с мягкой посадкой по фигуре. Приятный хлопок и лаконичный дизайн.",
            "Ayol qomatiga yumshoq moslashadigan futbolka. Yoqimli paxta va sodda dizayn.",
            "Аёл қоматига юмшоқ мослашадиган футболка. Ёқимли пахта ва содда дизайн.",
        ),
        "materials": COTTON_ELASTANE,
        "image": "/static/products/tshirt-basic.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": True,
        "variants": [
            ("S", None, None, 99000),
            ("M", None, None, 99000),
            ("L", None, None, 109000),
            ("XL", None, None, 109000),
            ("XXL", None, None, 119000),
        ],
        "colors": [
            ("Белый", "Oq", "Оқ", "#f6f2e9"),
            ("Пудровый", "Pudra", "Пудра", "#e5c9c2"),
            ("Изумрудный", "Zumrad", "Зумрад", "#5f7d6d"),
        ],
    },
    {
        "slug": "womens-shirt-oversize",
        "category": "womens-clothing",
        "names": (
            "Рубашка женская «Оверсайз»",
            "«Oversize» ayollar ko'ylagi",
            "«Оверсайз» аёллар кўйлаги",
        ),
        "descriptions": (
            "Свободная рубашка оверсайз из хлопка. Носите навыпуск или с поясом — выглядит стильно в любом образе.",
            "Paxtadan tayyorlangan erkin oversize ko'ylak. Tashqaridan yoki belbog' bilan kiying — har qanday uslubda chiroyli.",
            "Пахтадан тайёрланган эркин оверсайз кўйлак. Ташқаридан ёки белбоғ билан кийинг — ҳар қандай услубда чиройли.",
        ),
        "materials": COTTON,
        "image": "/static/products/shirt-classic.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": False,
        "variants": [
            ("S", None, None, 199000),
            ("M", None, None, 199000),
            ("L", None, None, 209000),
            ("XL", None, None, 219000),
            ("XXL", None, None, 229000),
        ],
        "colors": [
            ("Белый", "Oq", "Оқ", "#f6f2e9"),
            ("Голубой", "Moviy", "Мовий", "#a9c0cf"),
            ("Пудровый", "Pudra", "Пудра", "#e5c9c2"),
        ],
    },
    {
        "slug": "womens-dress-summer",
        "category": "womens-clothing",
        "names": ("Платье «Лето»", "«Yoz» ko'ylagi", "«Ёз» кўйлаги"),
        "descriptions": (
            "Лёгкое летнее платье свободного кроя. Дышащий материал и удобная длина на каждый день.",
            "Yengil yozgi erkin bichimli ko'ylak. Havo o'tkazuvchi mato va har kuni uchun qulay uzunlik.",
            "Енгил ёзги эркин бичимли кўйлак. Ҳаво ўтказувчи мато ва ҳар куни учун қулай узунлик.",
        ),
        "materials": JERSEY,
        "image": "/static/products/dress-summer.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": True,
        "variants": [
            ("S", None, None, 289000),
            ("M", None, None, 289000),
            ("L", None, None, 309000),
            ("XL", None, None, 319000),
            ("XXL", None, None, 329000),
        ],
        "colors": [
            ("Терракотовый", "Terrakota", "Терракота", "#b97862"),
            ("Бежевый", "Bej", "Беж", "#d9c7ad"),
            ("Изумрудный", "Zumrad", "Зумрад", "#5f7d6d"),
        ],
    },
    {
        "slug": "kids-tshirt-fun",
        "category": "kids-clothing",
        "names": (
            "Футболка детская «Весёлая»",
            "«Quvnoq» bolalar futbolkasi",
            "«Қувноқ» болалар футболкаси",
        ),
        "descriptions": (
            "Мягкая детская футболка из хлопка. Не стесняет движения и легко стирается.",
            "Paxtadan tayyorlangan yumshoq bolalar futbolkasi. Harakatni cheklamaydi va oson yuviladi.",
            "Пахтадан тайёрланган юмшоқ болалар футболкаси. Ҳаракатни чекламайди ва осон ювилади.",
        ),
        "materials": COTTON,
        "image": "/static/products/kids-set.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": True,
        "variants": [
            ("S (2–3 года)", None, None, 79000),
            ("M (4–5 лет)", None, None, 89000),
            ("L (6–7 лет)", None, None, 99000),
            ("XL (8–9 лет)", None, None, 109000),
        ],
        "colors": [
            ("Голубой", "Moviy", "Мовий", "#a9c0cf"),
            ("Жёлтый", "Sariq", "Сариқ", "#e8c76a"),
            ("Розовый", "Pushti", "Пушти", "#e5b7b0"),
        ],
    },
    {
        "slug": "kids-set-sport",
        "category": "kids-clothing",
        "names": (
            "Комплект детский «Спорт»",
            "«Sport» bolalar to'plami",
            "«Спорт» болалар тўплами",
        ),
        "descriptions": (
            "Детский спортивный комплект из футболки и шорт. Удобен для садика, школы и активных игр.",
            "Futbolka va shortidan iborat bolalar sport to'plami. Bog'cha, maktab va faol o'yinlar uchun qulay.",
            "Футболка ва шортидан иборат болалар спорт тўплами. Боғча, мактаб ва фаол ўйинлар учун қулай.",
        ),
        "materials": COTTON_ELASTANE,
        "image": "/static/products/kids-set.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": False,
        "variants": [
            ("S (2–3 года)", None, None, 159000),
            ("M (4–5 лет)", None, None, 169000),
            ("L (6–7 лет)", None, None, 179000),
            ("XL (8–9 лет)", None, None, 189000),
        ],
        "colors": [
            ("Серый", "Kulrang", "Кулранг", "#a8a69f"),
            ("Зелёный", "Yashil", "Яшил", "#8a9a86"),
            ("Синий", "Ko'k", "Кўк", "#7d93a8"),
        ],
    },
    {
        "slug": "cap-classic",
        "category": "accessories",
        "names": ("Кепка «Классик»", "«Klassik» kepka", "«Классик» кепка"),
        "descriptions": (
            "Универсальная кепка с регулируемым ремешком. Подходит к повседневным образам.",
            "Sozlanadigan tasmali universal kepka. Kundalik uslublarga mos keladi.",
            "Созланадиган тасмали универсал кепка. Кундалик услубларга мос келади.",
        ),
        "materials": COTTON,
        "image": "/static/products/accessory-cap.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": False,
        "variants": [("One size", None, None, 79000)],
        "colors": [
            ("Чёрный", "Qora", "Қора", "#2f2f2f"),
            ("Бежевый", "Bej", "Беж", "#d9c7ad"),
            ("Синий", "Ko'k", "Кўк", "#4b6a8f"),
        ],
    },
    {
        "slug": "bag-tote-city",
        "category": "accessories",
        "names": (
            "Сумка-шоппер «Город»",
            "«Shahar» shoper sumkasi",
            "«Шаҳар» шоппер сумкаси",
        ),
        "descriptions": (
            "Практичная сумка-шоппер из плотного материала. Вмещает покупки, ноутбук и всё нужное на день.",
            "Zich matodan tayyorlangan amaliy shoper sumka. Xaridlar, noutbuk va kun uchun kerakli narsalarni sig'diradi.",
            "Зич матодан тайёрланган амалий шоппер сумка. Харидлар, ноутбук ва кун учун керакли нарсаларни сиғдиради.",
        ),
        "materials": DENIM,
        "image": "/static/products/accessory-bag.svg",
        "pricing": "piece",
        "price_per_m2": None,
        "custom": False,
        "featured": False,
        "variants": [("One size", None, None, 129000)],
        "colors": [
            ("Бежевый", "Bej", "Беж", "#d9c7ad"),
            ("Графитовый", "Grafit", "Графит", "#4a4a45"),
        ],
    },
]


async def seed_data():
    async with AsyncSessionLocal() as session:
        existing = await session.scalar(
            select(func.count()).select_from(Category)
        )

        if existing:
            return

        categories = {}

        for slug, name_ru, name_uz, name_uzc, sort_order in CATEGORIES:
            category = Category(
                slug=slug,
                name_ru=name_ru,
                name_uz=name_uz,
                name_uzc=name_uzc,
                sort_order=sort_order,
            )
            session.add(category)
            categories[slug] = category

        await session.flush()

        for item in PRODUCTS:
            product = Product(
                category_id=categories[item["category"]].id,
                slug=item["slug"],
                name_ru=item["names"][0],
                name_uz=item["names"][1],
                name_uzc=item["names"][2],
                description_ru=item["descriptions"][0],
                description_uz=item["descriptions"][1],
                description_uzc=item["descriptions"][2],
                material_ru=item["materials"][0],
                material_uz=item["materials"][1],
                material_uzc=item["materials"][2],
                image_url=item["image"],
                pricing_type=item["pricing"],
                price_per_m2=item["price_per_m2"],
                custom_size_allowed=item["custom"],
                is_featured=item["featured"],
            )

            for index, (label, width, height, price) in enumerate(item["variants"]):
                product.variants.append(
                    ProductVariant(
                        label=label,
                        width_cm=width,
                        height_cm=height,
                        price=price,
                        sort_order=index,
                    )
                )

            for index, (name_ru, name_uz, name_uzc, hex_value) in enumerate(
                item["colors"]
            ):
                product.colors.append(
                    ProductColor(
                        name_ru=name_ru,
                        name_uz=name_uz,
                        name_uzc=name_uzc,
                        hex=hex_value,
                        sort_order=index,
                    )
                )

            session.add(product)

        await session.commit()
        print(f"Seeded {len(PRODUCTS)} products", flush=True)
