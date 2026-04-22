from jinja2 import Environment, FileSystemLoader
import os

templates_dir = os.path.join(os.path.dirname(__file__), "templates")
env = Environment(loader=FileSystemLoader(templates_dir))

# Макрос в шаблоне генерирует повторяющийся HTML по данным из Python
template = env.get_template("macros_demo.html")
fields = [
    {"label": "Имя пользователя", "name": "username", "type": "text"},
    {"label": "Email",            "name": "email",    "type": "email"},
    {"label": "Пароль",           "name": "password", "type": "password"},
]
print(template.render(fields=fields))
