import sys
from auth import hash_password, verify_password
from storage import save_user, load_users

def register(username: str, password: str) -> None:
    users = load_users()
    if username in users:
        print(f"Error: usuario '{username}' ya existe.")
        sys.exit(1)
    save_user(username, hash_password(password))
    print(f"Usuario '{username}' registrado correctamente.")

def login(username: str, password: str) -> None:
    users = load_users()
    if username not in users:
        print("Error: usuario no encontrado.")
        sys.exit(1)
    if verify_password(password, users[username]):
        print(f"Bienvenido, {username}!")
    else:
        print("Error: contraseña incorrecta.")
        sys.exit(1)

if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else None
    if command == "register":
        register(sys.argv[2], sys.argv[3])
    elif command == "login":
        login(sys.argv[2], sys.argv[3])
    else:
        print("Uso: python cli.py [register|login] <usuario> <contraseña>")
