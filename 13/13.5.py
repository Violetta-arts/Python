def sort_numbers_to_new_file(src_path, dst_path):
    try:
        with open(src_path, "r", encoding="utf-8") as f:
            nums = []
            for x in f.read().split():
                nums.append(int(x))
        nums.sort()

        with open(dst_path, "x", encoding="utf-8") as out:
            text_nums = []
            for n in nums:
                text_nums.append(str(n))
            out.write(" ".join(text_nums))
        return "Успішно записано у файл: " + dst_path
    except FileNotFoundError:
        return "Помилка: вхідний файл не знайдено"
    except ValueError:
        return "Помилка: некоректні дані у вхідному файлі"
    except FileExistsError:
        return "Попередження: вихідний файл уже існує, перезапис скасовано"


print("Перший запуск:", sort_numbers_to_new_file("demo/numbers.txt", "demo/sorted_nums.txt"))
print("Другий запуск:", sort_numbers_to_new_file("demo/numbers.txt", "demo/sorted_nums.txt"))
