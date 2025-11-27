import requests

class MyFile:
    def __init__(self, filename, mode="read"):
        valid_modes = ["read", "write", "append", "url"]
        if mode not in valid_modes:
            raise ValueError(f"Недопустимый режим: {mode}. Допустимые: {valid_modes}")
        self.filename = filename
        self.mode = mode

    def _check_mode(self, allowed_modes, method_name):
        if self.mode not in allowed_modes:
            raise ValueError(f"Метод {method_name} не доступен в режиме '{self.mode}'")

    def read(self):
        self._check_mode(["read"], "read")
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл {self.filename} не найден")
        except UnicodeDecodeError:
            raise ValueError(f"Ошибка кодировки файла {self.filename}")
        except Exception as error:
            raise IOError(f"Ошибка при чтении файла: {error}")

    def write(self, content):
        self._check_mode(["write", "append"], "write")
        file_mode = 'w' if self.mode == "write" else 'a'
        try:
            with open(self.filename, file_mode, encoding='utf-8') as f:
                f.write(content)
        except Exception as error:
            raise IOError(f"Ошибка при записи в файл: {error}")

    def read_url(self):
        self._check_mode(["url"], "read_url")
        try:
            with requests.get(self.filename) as r:
                return r.text
        except Exception as error:
            raise ConnectionError(f"Ошибка при получении URL: {error}")

    def count_urls(self):
        self._check_mode(["url"], "count_urls")
        file_content = self.read_url()
        count = 0
        count += file_content.count('href="')
        count += file_content.count("href='")
        count += file_content.count('src="')
        count += file_content.count("src='")
        return count

    def write_url(self, output_file):
        self._check_mode(["url"], "write_url")
        try:
            content = self.read_url()
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception as error:
            raise IOError(f"Ошибка при сохранении URL в файл: {error}")