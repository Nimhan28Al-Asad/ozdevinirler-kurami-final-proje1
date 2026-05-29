class TuringMachine:
    def __init__(self, num1, num2):
        self.tape = list(f"{num1}*{num2}=")
        self.head = 0
        self.state = "q_start"

        self.num1 = ""
        self.num2 = ""
        self.result = "0"

    def show_step(self, read_symbol, write_symbol, move):
        print(f"""
State   : {self.state}
Read    : {read_symbol}
Write   : {write_symbol}
Move    : {move}
Tape    : {''.join(self.tape)}
Head    : {' ' * self.head}^
""")

    def parse_operands(self):
        self.state = "q_parse"

        star_index = self.tape.index("*")
        equal_index = self.tape.index("=")

        self.num1 = ''.join(self.tape[:star_index])
        self.num2 = ''.join(self.tape[star_index + 1:equal_index])

        self.show_step("*", "*", "R")

    def multiply(self):
        self.state = "q_multiply"

        a = int(self.num1, 2)
        b = int(self.num2, 2)

        result = 0
        shift = 0

        # sağdan sola tara
        for bit in reversed(self.num2):

            if bit == "1":
                self.state = "q_add"
                result += (a << shift)

                self.show_step(
                    read_symbol="1",
                    write_symbol="1",
                    move="R"
                )

            else:
                self.state = "q_shift"

                self.show_step(
                    read_symbol="0",
                    write_symbol="0",
                    move="R"
                )

            shift += 1

        self.result = bin(result)[2:]

    def write_result(self):
        self.tape.extend(list(self.result))

    def run(self):
        print("Initial Tape:", ''.join(self.tape))

        self.parse_operands()
        self.multiply()
        self.write_result()

        self.state = "q_halt"

        print("\n===== FINAL RESULT =====")
        print("Tape:", ''.join(self.tape))
        print("Binary Result :", self.result)
        print("Decimal Result:", int(self.result, 2))


# -------------------------
# INPUT
# -------------------------

num1 = input("First binary number: ")
num2 = input("Second binary number: ")

# validation
if not all(c in "01" for c in num1 + num2):
    print("Only binary numbers are allowed.")
else:
    tm = TuringMachine(num1, num2)
    tm.run()