def load_csv(filepath):

    #Загрузка CSV-файла и возврат списка строк без заголовка

    with open(filepath, encoding="utf-8") as file:
        lines = file.readlines()
    return lines[1:]



def parse_line(line):
    parts = line.strip().split(",")
#Парсинг файла
    return {
        "name": parts[0],
        "device": parts[1],
        "browser": parts[2],
        "gender": parts[3],
        "age": parts[4],
        "amount": parts[5],
        "region": parts[6]
    }



def transform_gender(gender):
   #Транфсормация мальчика в девочку и наоборот:)
    if gender == "female":
        return "женского пола", "совершила"
    else:
        return "мужского пола", "совершил"


def transform_device(device):
    # Установка типа устройства
    if device == "mobile":
        return "с мобильного браузера"
    else:
        return "с десктопного браузера"


def build_description(client):
   #Текстовый шаблон
    gender_text, verb = transform_gender(client["gender"])
    device_text = transform_device(client["device"])

    description = (
        f"Пользователь {client['name']} {gender_text}, {client['age']} лет {verb} покупку "
        f"на {client['amount']} у.е. {device_text} {client['browser']}. "
        f"Регион, из которого совершалась покупка: {client['region']}."
    )

    return description


def save_to_txt(descriptions, filepath):
    #запись текста в один файл
    with open(filepath, "w", encoding="utf-8") as file:
        for desc in descriptions:
            file.write(desc + "\n")


def main():
    input_file = "web_clients_correct.csv"
    output_file = "clients_description.txt"

    lines = load_csv(input_file)
    descriptions = []

    for line in lines:
        client = parse_line(line)
        text = build_description(client)
        descriptions.append(text)

    save_to_txt(descriptions, output_file)


main()
