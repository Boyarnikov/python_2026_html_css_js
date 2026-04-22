from jinja2 import Environment, BaseLoader

env = Environment(loader=BaseLoader())

# if / elif / else
t = env.from_string(
    "{% if score >= 90 %}Отлично"
    "{% elif score >= 60 %}Сдал"
    "{% else %}Не сдал{% endif %}"
)
print(t.render(score=75))
print(t.render(score=95))
print(t.render(score=40))

print()

# for — loop.index даёт номер итерации начиная с 1
t = env.from_string(
    "{% for lang in langs %}"
    "{{ loop.index }}. {{ lang }}\n"
    "{% endfor %}"
)
print(t.render(langs=["HTML", "CSS", "JavaScript"]))

# set — объявление переменной внутри шаблона
# Синтаксис: {% set имя_переменной = выражение %}
#
# Выражение справа от = может быть:
#   - обычным значением:      {% set title = "Привет" %}
#   - переменной из контекста: {% set x = user.age %}
#   - фильтром через |:        {% set total = items|length %}
#
# Пайп | — применяет фильтр к значению слева.
# items|length означает: взять items и применить фильтр length (вернёт число элементов).
# Это аналог len(items) в Python.
#
# Другие фильтры в выражениях:
#   {% set name = user.name|upper %}     — аналог user.name.upper()
#   {% set first = items|first %}        — первый элемент списка
#   {% set text = raw|truncate(50) %}    — обрезать строку до 50 символов

t = env.from_string(
    "{% set total = items|length %}"
    "{% set first = items|first %}"
    "Итого: {{ total }}, первый: {{ first }}"
)
print(t.render(items=["a", "b", "c"]))


# =============================================================================
# ФИЛЬТРЫ JINJA2 — полный список по типам данных
#
# Синтаксис: {{ значение|фильтр }}
#            {{ значение|фильтр(аргумент) }}
#            {{ значение|фильтр1|фильтр2 }}   — цепочка фильтров
# =============================================================================

def show(label, template_str, **ctx):
    t = env.from_string(template_str)
    print(f"  {label}: {t.render(**ctx)}")


# -- 1. СТРОКИ ----------------------------------------------------------------─
print("\n-- Строки --")

show("upper",      "{{ s|upper }}",           s="hello world")   # HELLO WORLD
show("lower",      "{{ s|lower }}",           s="HELLO WORLD")   # hello world
show("capitalize", "{{ s|capitalize }}",      s="hello world")   # Hello world
show("title",      "{{ s|title }}",           s="hello world")   # Hello World
show("trim",       "'{{ s|trim }}'",          s="  пробелы  ")   # 'пробелы'
show("replace",    "{{ s|replace('a','@') }}", s="banana")       # b@n@n@
show("truncate",   "{{ s|truncate(10) }}",    s="Длинный текст для обрезки")  # Длинный...
show("truncate(killwords=False)",
                   "{{ s|truncate(15, killwords=False) }}",
                   s="Длинный текст для обрезки")                # не режет слово
show("wordcount",  "{{ s|wordcount }}",       s="один два три")  # 3
show("striptags",  "{{ s|striptags }}",       s="<b>жирный</b> текст")  # жирный текст
show("escape/e",   "{{ s|escape }}",          s="<script>alert(1)</script>")  # &lt;script&gt;...
show("safe",       "{{ s|safe }}",            s="<b>жирный</b>")   # вставляет HTML как есть
show("reverse",    "{{ s|reverse }}",         s="Python")          # nohtyP
show("center",     "'{{ s|center(20) }}'",    s="текст")           # '       текст       '

# -- 2. ЧИСЛА ------------------------------------------------------------------
print("\n-- Числа --")

show("abs",        "{{ n|abs }}",             n=-42)      # 42
show("round",      "{{ n|round }}",           n=3.6)      # 4.0
show("round(2)",   "{{ n|round(2) }}",        n=3.14159)  # 3.14
show("round ceil", "{{ n|round(method='ceil') }}",  n=3.1)  # 4.0
show("round floor","{{ n|round(method='floor') }}", n=3.9)  # 3.0
show("int",        "{{ s|int }}",             s="42")     # 42  (строка → целое)
show("int default","{{ s|int(0) }}",          s="abc")    # 0   (не число → default)
show("float",      "{{ s|float }}",           s="3.14")   # 3.14
show("string",     "{{ n|string }}",          n=100)      # "100" (число → строка)

# -- 3. СПИСКИ ----------------------------------------------------------------─
print("\n-- Списки --")

nums  = [3, 1, 4, 1, 5, 9, 2, 6]
words = ["банан", "яблоко", "груша", "яблоко"]
users = [{"name": "Иван", "age": 30}, {"name": "Анна", "age": 25}, {"name": "Пётр", "age": 35}]

show("length",     "{{ items|length }}",          items=nums)   # 8
show("first",      "{{ items|first }}",            items=nums)   # 3
show("last",       "{{ items|last }}",             items=nums)   # 6
show("min",        "{{ items|min }}",              items=nums)   # 1
show("max",        "{{ items|max }}",              items=nums)   # 9
show("sum",        "{{ items|sum }}",              items=nums)   # 31
show("sort",       "{{ items|sort }}",             items=nums)   # [1, 1, 2, 3, 4, 5, 6, 9]
show("sort desc",  "{{ items|sort(reverse=True) }}", items=nums) # [9, 6, 5, 4, 3, 2, 1, 1]
show("reverse",    "{{ items|reverse|list }}",     items=nums)   # обратный порядок
show("unique",     "{{ items|unique|list }}",      items=words)  # без дублей
show("join",       "{{ items|join(', ') }}",       items=words)  # банан, яблоко, груша, яблоко
show("join(uniq)", "{{ items|unique|join(' / ') }}", items=words) # банан / яблоко / груша
show("random",     "{{ items|random }}",           items=nums)   # случайный элемент
show("count",      "{{ items|count }}",            items=nums)   # псевдоним length

# map — извлекает атрибут из каждого объекта (аналог [u['name'] for u in users])
show("map(attr)",  "{{ users|map(attribute='name')|join(', ') }}", users=users)
# Иван, Анна, Пётр

# sort by attribute
show("sort(attr)", "{{ users|sort(attribute='age')|map(attribute='name')|join(', ') }}", users=users)
# Анна, Иван, Пётр

# select — оставляет элементы, прошедшие тест
show("select odd", "{{ items|select('odd')|list }}", items=nums)   # нечётные: [3, 1, 1, 5, 9]
show("select >3",  "{{ items|select('greaterthan', 3)|list }}", items=nums)  # [4, 5, 9, 6]
show("reject odd", "{{ items|reject('odd')|list }}", items=nums)   # чётные: [4, 2, 6]

# selectattr — фильтрует объекты по значению атрибута
show("selectattr", "{{ users|selectattr('age', 'greaterthan', 28)|map(attribute='name')|join(', ') }}", users=users)
# Иван, Пётр

# batch — разбивает на группы по N элементов (удобно для сеток)
show("batch",      "{{ [1,2,3,4,5]|batch(2)|list }}", )   # [[1,2],[3,4],[5]]
# передаём без переменной контекста — значение прямо в шаблоне
t = env.from_string("{{ items|batch(3)|list }}")
print(f"  batch(3): {t.render(items=list(range(1, 8)))}")  # [[1,2,3],[4,5,6],[7]]

# -- 4. СЛОВАРИ ----------------------------------------------------------------
print("\n-- Словари --")

data = {"Python": 1991, "JavaScript": 1995, "Go": 2009}

show("dictsort",   "{{ d|dictsort }}",         d=data)   # сортировка по ключу
show("dictsort val","{{ d|dictsort(by='value') }}", d=data) # сортировка по значению

# items() — итерация по парам ключ/значение в шаблоне
t = env.from_string("{% for k, v in d|dictsort %}{{ k }}={{ v }} {% endfor %}")
print(f"  dictsort loop: {t.render(d=data)}")

# -- 5. УНИВЕРСАЛЬНЫЕ ----------------------------------------------------------
print("\n-- Универсальные --")

# default срабатывает только если переменная не передана (Undefined)
t = env.from_string("{{ x|default('нет данных') }}")
print(f"  default (x не передан): {t.render()}")            # нет данных
print(f"  default (x=None):       {t.render(x=None)}")      # None — не Undefined!

# boolean=True — срабатывает на любое falsy-значение (None, '', 0, [], False)
t = env.from_string("{{ x|default('пусто', boolean=True) }}")
print(f"  default bool (x=None):  {t.render(x=None)}")      # пусто
print(f"  default bool (x=''):    {t.render(x='')}")        # пусто
print(f"  default bool (x=0):     {t.render(x=0)}")         # пусто
print(f"  default bool (x='OK'):  {t.render(x='OK')}")      # OK

# tojson — сериализует значение в JSON-строку (безопасно для вставки в <script>)
show("tojson",        "{{ obj|tojson }}",  obj={"a": 1, "b": [1, 2]})
# {"a": 1, "b": [1, 2]}

show("pprint",        "{{ items|pprint }}", items=[1, 2, 3])  # форматированный вывод
show("list",          "{{ 'abc'|list }}", )                   # ['a', 'b', 'c']
t = env.from_string("{{ 'abc'|list }}")
print(f"  list from string: {t.render()}")
