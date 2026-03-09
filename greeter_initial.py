# Función que devuelve un saludo según el idioma - Function that returns a greeting based on the language
def greet(lang):
    if lang == 'es':
        return "Hola"
    elif lang == 'fr':
        return "Bonjour"
    elif lang == "ja":
        return "こんにちは"
    elif lang == "zh":
        return "你好"
    else:
        return "Hello"

name = input("Your name: ")
lang = input("Choose language (en/es/fr/zh/ja): ")

print(greet(lang), name)



