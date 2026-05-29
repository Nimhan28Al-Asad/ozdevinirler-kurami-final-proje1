class PlakaTuringMakinesi:
    def __init__(self, plaka):
        # Bandın sonuna '_' sembolünü (boşluk) ekledik
        self.tape = list(plaka) + ['_']
        self.head = 0
        self.state = "q0"

    def is_digit(self, char):
        return char.isdigit()

    def is_letter(self, char):
        return char.isalpha()

    def run(self):
        print(f"Bant: {''.join(self.tape)}")
        
        while True:
            # Bandın sonuna geldiysek sembol '_' olur
            current_symbol = self.tape[self.head]
            
            print(f"Durum {self.state}, okunan: {current_symbol}")

            # Geçiş Mantığı (Delta Fonksiyonu)
            if self.state == "q0": # 1. Rakam
                if self.is_digit(current_symbol): self.state = "q1"
                else: self.reject()
            elif self.state == "q1": # 2. Rakam
                if self.is_digit(current_symbol): self.state = "q2"
                else: self.reject()
            elif self.state == "q2": # 1. Harf
                if self.is_letter(current_symbol): self.state = "q3"
                else: self.reject()
            elif self.state == "q3": # 2. Harf
                if self.is_letter(current_symbol): self.state = "q4"
                else: self.reject()
            elif self.state == "q4": # 1. Rakam (5. karakter)
                if self.is_digit(current_symbol): self.state = "q5"
                else: self.reject()
            elif self.state == "q5": # 2. Rakam (6. karakter)
                if self.is_digit(current_symbol): self.state = "q6"
                else: self.reject()
            elif self.state == "q6": # 3. Rakam (7. karakter)
                if self.is_digit(current_symbol): self.state = "q7"
                else: self.reject()
            elif self.state == "q7": # Kabul kontrolü
                # Eğer 7 karakterden sonra gelen '_' ise KABUL
                if current_symbol == '_': self.accept()
                else: self.reject()
            
            self.head += 1

    def accept(self):
        print("Sonuç: KABUL")
        exit()

    def reject(self):
        print("Sonuç: RED")
        exit()

# Kullanıcı girişi
girdi = input("Plaka bilgisini giriniz ")
tm = PlakaTuringMakinesi(girdi)
tm.run()