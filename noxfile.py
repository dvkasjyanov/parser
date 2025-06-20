import nox


@nox.session
def hello(session):
    print("Just hello")


@nox.session
def postgres(session):

    # Директория для сохранения данных
    session.run(
        "mkdir",
        "-p",
        "-m",
        "777",
        "./.postgres_data",
    )

    # Запуск образа postgres
    session.run(
        "sudo",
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
