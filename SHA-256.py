import hashlib

database_user = {}

while True:

    print("\n==============================")
    print("   SISTEM LOGIN SHA-256")
    print("==============================")
    print("1. Register")
    print("2. Login")
    print("3. Leave")

    menu = input("Pilih Menu : ")

    # REGISTER
    if menu == "1":

        print("\n===== REGISTER =====")

        username = input("Username : ")
        password = input("Password : ")

        hash_password = hashlib.sha256(password.encode()).hexdigest()

        database_user[username] = hash_password

        print("\nRegistrasi Berhasil")
        print(f"Username       : {username}")
        print(f"Hash SHA-256   : {hash_password}")

    # LOGIN
    elif menu == "2":

        print("\n===== LOGIN =====")

        username = input("Username : ")
        password = input("Password : ")

        hash_login = hashlib.sha256(password.encode()).hexdigest()

        if username in database_user:

            print("\n===== VERIFIKASI =====")
            print(f"Hash Input     : {hash_login}")
            print(f"Hash Database  : {database_user[username]}")

            if hash_login == database_user[username]:
                print("\nLogin Berhasil")
            else:
                print("\nPassword Salah")

        else:
            print("\nUsername Tidak Ditemukan")

    # LEAVE
    elif menu == "3":
        print("\nProgram Selesai")
        break

    else:
        print("\nMenu Tidak Tersedia")