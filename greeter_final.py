# Diccionario de saludos - Dictionary of greetings
greetings = {
    "en": "Hello",
    "es": "Hola",
    "fr": "Bonjour",
    "ja": "こんにちは",
    "zh": "你好"
}
print("Welcome!")
name = input("Your name: ")
lang = input("Choose language (en/es/fr/zh/ja): ")

# Usamos get para devolver "Hello" si el idioma no está en el diccionario - We use get to return "Hello" if the language is not in the dictionary
print(greetings.get(lang, "Hello"), name)