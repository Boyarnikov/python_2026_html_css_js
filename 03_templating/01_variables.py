from jinja2 import Environment, BaseLoader

env = Environment(loader=BaseLoader())

# Простая подстановка переменной
t = env.from_string("Привет, {{ name }}!")
print(t.render(name="Мир"))

# Jinja2 одинаково обращается к ключам словаря и атрибутам объекта
t = env.from_string("Язык: {{ info.lang }}, Версия: {{ info['version'] }}")
print(t.render(info={"lang": "Python", "version": "3.12"}))

# Фильтры изменяют значение перед выводом
t = env.from_string(
    "{{ name|upper }} | "
    "{{ items|length }} элементов | "
    "{{ missing|default('нет данных') }}"
)
print(t.render(name="jinja", items=[1, 2, 3], missing=None))
