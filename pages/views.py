from datetime import date

from django.http import HttpResponse, Http404, JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

PRODUCTS = [
    {"id": 1, "name": "Ноутбук", "price": 450000, "category": "Компьютеры", "in_stock": True, "rating": 4.7, "description": "Лёгкий ноутбук для учёбы и работы."},
    {"id": 2, "name": "Смартфон", "price": 220000, "category": "Телефоны", "in_stock": True, "rating": 4.5, "description": "Экран 6,5 дюйма, камера 50 Мп."},
    {"id": 3, "name": "Наушники", "price": 35000, "category": "Аксессуары", "in_stock": False, "rating": 4.1, "description": None},
    {"id": 4, "name": "Клавиатура", "price": 18000, "category": "Аксессуары", "in_stock": True, "rating": 3.9, "description": ""},
    {"id": 5, "name": "Монитор", "price": 120000, "category": "Компьютеры", "in_stock": False, "rating": 4.6, "description": "Диагональ 27 дюймов, IPS."},
]

MOVIES = [
    {"id": 1, "title": "Интерстеллар", "year": 2014},
    {"id": 2, "title": "Начало", "year": 2010},
    {"id": 3, "title": "Матрица", "year": 1999},
    {"id": 4, "title": "Джокер", "year": 2019},
]

FILMS = [
    {"id": 1, "title": "Интерстеллар", "year": 2014, "genre": "Фантастика", "rating": 8.7, "in_cinema": True,
     "plot": "Команда исследователей ищет новый дом для человечества за пределами Земли."},
    {"id": 2, "title": "Начало", "year": 2010, "genre": "Триллер", "rating": 8.8, "in_cinema": False,
     "plot": "Вор, который крадёт секреты через сны, получает необычное задание."},
    {"id": 3, "title": "Матрица", "year": 1999, "genre": "Фантастика", "rating": 8.7, "in_cinema": False,
     "plot": None},
    {"id": 4, "title": "Джокер", "year": 2019, "genre": "Драма", "rating": 8.4, "in_cinema": True,
     "plot": "Неудачливый комик постепенно превращается в злодея."},
    {"id": 5, "title": "Зелёная миля", "year": 1999, "genre": "Драма", "rating": 8.6, "in_cinema": False,
     "plot": "Охранник тюрьмы встречает заключённого с необычным даром."},
]

MESSAGES = []  # временное хранилище, пока нет базы данных

nav_links = (
    '<p>'
    '<a href="/">Главная</a> | '
    '<a href="/products/">Каталог</a> | '
    '<a href="/about/">О нас</a> | '
    '<a href="/contacts/">Контакты</a> | '
    '<a href="/portfolio/">Портфолио</a> | '
    '<a href="/greet/">Приветствие</a> | '
    '<a href="/search/">Поиск</a>'
    '</p>'
)


def home(request):
    context = {
        "title": "Главная",
        "user_name": "Элдос",
        "today": date.today(),
        "total": len(PRODUCTS),
    }
    return render(request, "pages/home.html", context)


def about(request):
    return HttpResponse('<h1>О нас</h1><p>Мы студенты курса «Веб-программирование».</p>' + nav_links)


def contacts(request):
    return HttpResponse('<h1>Контакты</h1><p>Email: info@example.com</p>' + nav_links)


def portfolio(request):
    return HttpResponse('<h1>Портфолио</h1><p>Студент группы ИТУ 2-24</p>' + nav_links)


def product_list(request):
    return render(request, "pages/product_list.html",
                  {"title": "Каталог", "products": PRODUCTS})

def product_detail(request, product_id):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return render(request, "pages/product_detail.html",
                          {"title": p["name"], "product": p})
    raise Http404("Товар не найден")


def hello(request):
    name = request.GET.get("name", "")
    return render(request, "pages/hello.html",
                  {"title": "Приветствие", "name": name})


def greet(request):
    name = request.GET.get("name", "Гость")
    return HttpResponse(f"<h1>Привет, {name}!</h1>" + nav_links)


def search(request):
    q = request.GET.get("q", "").strip().lower()
    if not q:
        return HttpResponse("Введите запрос: /search/?q=ноут" + nav_links)
    found = [p["name"] for p in PRODUCTS if q in p["name"].lower()]
    if not found:
        return HttpResponse(f"По запросу «{q}» ничего не найдено" + nav_links)
    return HttpResponse("Найдено: " + ", ".join(found) + nav_links)


def feedback(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        message = request.POST.get("message", "").strip()
        if name and message:
            MESSAGES.append({"name": name, "message": message})
            return redirect("pages:feedback_done")
    return render(request, "pages/feedback.html")


def feedback_done(request):
    return HttpResponse(
        f"<h1>Спасибо!</h1><p>Получено сообщений: {len(MESSAGES)}</p>"
        '<a href="/feedback/">Отправить ещё</a>' + nav_links
    )


def api_products(request):
    return JsonResponse(
        {"count": len(PRODUCTS), "items": PRODUCTS},
        json_dumps_params={"ensure_ascii": False},
    )


def api_product(request, product_id):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return JsonResponse(p, json_dumps_params={"ensure_ascii": False})
    return JsonResponse({"error": "not found"}, status=404)


@require_POST
def subscribe(request):
    email = request.POST.get("email", "")
    return HttpResponse(f"Подписка оформлена: {email}" + nav_links)


def request_info(request):
    html = (
        f"<p>Метод: {request.method}</p>"
        f"<p>Путь: {request.path}</p>"
        f"<p>Параметры GET: {dict(request.GET)}</p>"
        f"<p>Браузер: {request.META.get('HTTP_USER_AGENT', '-')}</p>"
    )
    return HttpResponse(html + nav_links)


def calculate_square(request, n):
    return HttpResponse(f"Квадрат числа {n} равен {n * n}")


def movie_list(request):
    year = request.GET.get("year", "").strip()
    films = MOVIES
    if year.isdigit():
        films = [m for m in MOVIES if m["year"] == int(year)]
    items = "".join(
        f'<li><a href="/api/movies/{m["id"]}/">{m["title"]} ({m["year"]})</a></li>'
        for m in films
    )
    if not items:
        items = "<li>Фильмов за этот год нет</li>"
    return HttpResponse(
        "<h1>Фильмы</h1>"
        "<p>Фильтр по году: /movies/?year=2014</p>"
        f"<ul>{items}</ul>" + nav_links
    )


def movie_json(request, movie_id):
    for m in MOVIES:
        if m["id"] == movie_id:
            return JsonResponse(m, json_dumps_params={"ensure_ascii": False})
    return JsonResponse({"error": "not found"}, status=404)
def hello(request):
    name = request.GET.get("name", "")
    return render(request, "pages/hello.html",
                  {"title": "Приветствие", "name": name})

def film_list(request):
    return render(request, "pages/film_list.html", {"title": "Фильмы", "films": FILMS})


def film_detail(request, film_id):
    for f in FILMS:
        if f["id"] == film_id:
            return render(request, "pages/film_detail.html", {"title": f["title"], "film": f})
    raise Http404("Фильм не найден")