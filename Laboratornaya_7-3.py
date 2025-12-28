import os

def textFile(filename):
    text_extensions = {'.txt', '.py', '.csv', '.json', '.xml', '.html', '.docx', '.doc'}
    _, ext = os.path.splitext(filename)
    return ext.lower() in text_extensions

def search_by_name(directory, query):
    found = []
    query_lower = query.lower()
    try:
        for root, _, files in os.walk(directory):
            for file in files:
                if query_lower in file.lower():
                    found.append(os.path.join(root, file))
    except Exception as e:
        print(f"Ошибка при доступе к директории: {e}")
    return found

def search_by_content(directory, query):
    found = []
    query_lower = query.lower()
    try:
        for root, _, files in os.walk(directory):
            for file in files:
                if not textFile(file):
                    continue
                filepath = os.path.join(root, file)
                try:
                    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                        for line in f:
                            if query_lower in line.lower():
                                found.append(filepath)
                                break
                except (OSError, IOError):
                    continue
    except Exception as e:
        print(f"Ошибка при доступе к директории: {e}")
    return found

def main():
    directory = input("Введите путь к директории для поиска: ").strip()
    if not os.path.isdir(directory):
        print("Ошибка: указанная директория не существует.")
        return

    query = input("Введите строку для поиска: ").strip()
    if not query:
        print("Строка поиска не может быть пустой.")
        return

    print("\nВыберите:")
    print("1 — По названию файлов")
    print("2 — По содержимому файлов")

    choice = input("Ваш выбор: ").strip()

    if choice == "1":
        results = search_by_name(directory, query)
        print(f"\nНайдено по названию: {len(results)} файлов")
    elif choice == "2":
        results = search_by_content(directory, query)
        print(f"\nНайдено по содержимому: {len(results)} файлов")
    else:
        print("Неверный выбор.")
        return

    if results:
        for path in results:
            print(path)
    else:
        print("Ничего не найдено.")

if __name__ == "__main__":
    main()