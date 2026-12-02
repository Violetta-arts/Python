class Matrix:
    """Клас матриці на базі списку списків."""

    def __init__(self, data):
        """Створює матрицю з перевіркою однакових довжин рядків."""
        if not data or not data[0]:
            raise ValueError("Матриця не може бути порожньою")
        cols = len(data[0])
        for row in data:
            if len(row) != cols:
                raise ValueError("Усі рядки повинні мати однакову довжину")
        self.data = [list(row) for row in data]
        self.rows = len(data)
        self.cols = cols

    def __getitem__(self, idx):
        """Доступ до рядка або елемента матриці за індексом."""
        return self.data[idx]

    def __add__(self, other):
        """Додає дві матриці однакового розміру."""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Несумісні розміри для додавання")
        res = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            res.append(row)
        return Matrix(res)

    def __mul__(self, other):
        """Множить матрицю на число або на іншу матрицю."""
        if isinstance(other, (int, float)):
            res = []
            for i in range(self.rows):
                row = []
                for j in range(self.cols):
                    row.append(self.data[i][j] * other)
                res.append(row)
            return Matrix(res)

        if self.cols != other.rows:
            raise ValueError("Несумісні розміри для множення матриць")
        res = []
        for i in range(self.rows):
            row = []
            for j in range(other.cols):
                s = 0
                for k in range(self.cols):
                    s = s + self.data[i][k] * other.data[k][j]
                row.append(s)
            res.append(row)
        return Matrix(res)

    def transpose(self):
        """Повертає транспоновану матрицю."""
        res = []
        for j in range(self.cols):
            row = []
            for i in range(self.rows):
                row.append(self.data[i][j])
            res.append(row)
        return Matrix(res)

    def __str__(self):
        """Виводить матрицю рівними стовпчиками."""
        lines = []
        for row in self.data:
            line = "".join(f"{x:4}" for x in row)
            lines.append(line)
        return "\n".join(lines)

    def __repr__(self):
        """Подання для відлагодження."""
        return f"Matrix({self.data})"


if __name__ == "__main__":
    m1 = Matrix([[1, 2], [3, 4]])
    m2 = Matrix([[5, 6], [7, 8]])
    print("Сума:\n" + str(m1 + m2))
    print("Добуток:\n" + str(m1 * m2))
    assert (m1 + m2)[0] == [6, 8]
    assert (m1 * m2)[0] == [19, 22]
    assert m1.transpose()[0] == [1, 3]