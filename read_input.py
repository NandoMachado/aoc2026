class Read_input:
    def __init__(self):
        self.input_path = "./inputs"
        self.input = []

    def _read_file_to_arr(self, day):
        input_file = str(day) + ".txt"
        file_input = "/".join([self.input_path, input_file])
        with open(file_input) as f:
            self.input = [line.strip() for line in f.readlines()]
        if input in [None, []]:
            print(f"No input file in {input}")

        return self.input


def read_file(day: int):
    return Read_input()._read_file_to_arr(day)


if __name__ == "__main__":
    input = read_file(1)
    print(input)
