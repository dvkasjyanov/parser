import platform

import nox

os_platform = platform.system()


@nox.session
def hello(session):
    """Пример команды."""
    if os_platform == "Linux":
        print("hello linux")
    elif os_platform == "Windows":
        print("hello windows")

    print("Just hello")


@nox.session
def postgres(session):
    """Запустить postgres."""

    # Директория для сохранения данных
    session.run(
        "mkdir",
        "-p",
        # "-m",
        # "777",
        "./.postgres_data",
        external=True,
    )
    # Убрать права: sudo chmod -R 777 ./.postgres_data

    # Запуск образа postgres
    session.run(
        # "sudo",
        "docker",
        "run",
        "-d",
        "-p",
        "5432:5432",
        "-e",
        "POSTGRES_PASSWORD=pgpwd",
        "-e",
        "POSTGRES_DB=tstbase",
        "-e",
        "PGDATA=/var/lib/postgresql/data/pgdata",
        "-v",
        "./.postgres_data:/var/lib/postgresql/data",
        "-v",
        "./migrations:/docker-entrypoint-initdb.d",
        "postgres:17.0",
        external=True,
    )
    print("---------")
    print("Connect to postgres")
    print("base : tstbase")
    print("POSTGRES_PASSWORD : pgpwd")


@nox.session
def nginx(session):
    """
    Заготовка для nginx
    """

    print("---------")
    print("For example: Open http://localhost:8080 in browser")

    # Директория для nginx
    session.run(
        "mkdir",
        "-p",
        "./data/.example_html",
        "./.nginx_conf",
        external=True,
    )

    # Пример создания файла
    try:
        with open("./data/.example_html/index.html", "x") as f:
            f.write(
                """<html>
    <body>
        Hello from nginx nox docker!
    </body>
</html>"""
            )
    except FileExistsError:
        print("HTML already exists.")

    # TODO:
    # Вставить сюда создания nginx.conf (.nginx_conf/nginx.conf)

    # Запуск образа
    session.run(
        # "sudo",
        "docker",
        "run",
        "-d",  # Отключить для отладки
        "-p",
        "8080:80",
        "-v",
        "./data/.example_html/:/usr/share/nginx/html:ro",
        # "-v",
        # ВСТАВИТЬ ПРОБРОС КОНФИГА nginx.conf",
        "nginx",
        external=True,
    )
