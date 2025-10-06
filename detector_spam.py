def detectar_spam(email):
    if email.endswith("@xyz.com"):
        print(f"O e-mail de {email} é um spam!")
    else:
        print(f"O e-maul de {email} não é um spam!")

detectar_spam("Cabecudo@gmail.com")
detectar_spam("Malvado@xyz.com")