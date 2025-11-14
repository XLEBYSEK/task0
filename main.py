import numpy as np
import os
import zipfile

def load_data(filename="data.txt"):
    try:
        data = np.loadtxt(filename)
        x = data[:, 0]
        y = data[:, 1]
        return x, y
    except Exception as e:
        print(f"Ошибка при чтении файла {filename}: {e}")
        return np.array([]), np.array([])

def calculate_ols_coefficients(x, y):

    n = len(x)
    
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_x_sq = np.sum(x**2)
    sum_xy = np.sum(x * y)
    
    denominator = n * sum_x_sq - sum_x**2
    
    if denominator == 0:
        print("Ошибка: Знаменатель равен нулю. Невозможно вычислить коэффициент 'a'.")
        return None, None
    
    a = (n * sum_xy - sum_x * sum_y) / denominator
    
    b = (sum_y - a * sum_x) / n
    
    return a, b

# Предсказание
def predict(x, a, b):

    y_hat = a * x + b
    return y_hat

# 4. result.txt
def save_coefficients(a, b, filename="result.txt"):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            # Формат: a = <значение>, точность 6 знаков
            f.write(f"a = {a:.6f}\n")
            # Формат: b = <значение>, точность 6 знаков
            f.write(f"b = {b:.6f}\n")
        print(f"Коэффициенты сохранены в {filename}")
    except Exception as e:
        print(f"Ошибка при записи в {filename}: {e}")

# predictions.txt
def save_predictions(y_hat, filename="predictions.txt"):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            for val in y_hat:
                # Каждая строка: одно число с точностью 6 знаков
                f.write(f"{val:.6f}\n")
        print(f"Предсказанные значения сохранены в {filename}")
    except Exception as e:
        print(f"Ошибка при записи в {filename}: {e}")

# 6. Архивация
def create_zip_archive(archive_name="task0.zip", files_to_zip=["result.txt", "predictions.txt"]):
    try:
        with zipfile.ZipFile(archive_name, 'w') as zipf:
            for file in files_to_zip:
                if os.path.exists(file):
                    zipf.write(file, os.path.basename(file))
                else:
                    print(f"Предупреждение: Файл {file} не найден и не будет добавлен в архив.")
        print(f"Создан архив {archive_name}, содержащий {', '.join(files_to_zip)}")
    except Exception as e:
        print(f"Ошибка при создании архива: {e}")
def main():
    results_file = "result.txt"
    predictions_file = "predictions.txt"
    archive_name = "task0.zip"
    
    # данные
    x, y = load_data("data.txt")
    
    if len(x) == 0:
        print("Не удалось загрузить данные.")
        return

    # коеффицент
    a, b = calculate_ols_coefficients(x, y)
    
    if a is None or b is None:
        return

    save_coefficients(a, b, results_file)
    
    y_hat = predict(x, a, b)
    save_predictions(y_hat, predictions_file)
    
    # Архивация
    create_zip_archive(archive_name, [results_file, predictions_file])
    
    print("\n--- Результаты ---")
    print(f"Коэффициент a: {a:.6f}")
    print(f"Коэффициент b: {b:.6f}")
    print(f"Создан архив {archive_name}.")

if __name__ == "__main__":
    main()