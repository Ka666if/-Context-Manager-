import time


class Timer:
    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.end_time = time.perf_counter()
        elapsed = self.end_time - self.start_time
        print(f"Цикл/блок кода выполнялся {elapsed:.4f} секунд")

