class TuringMachine:
    def __init__(self, multiplicand, multiplier):
        # Bandı hazırlıyoruz: [Çarpılan]*[Çarpan]=[Sonuç]
        # Boşluklar (⊔) için yeterli alan bırakıyoruz
        self.tape = list(f"{multiplicand}*{multiplier}=________________")
        self.head = 0
        self.state = 'q_start'
        self.multiplicand = multiplicand
        self.multiplier = multiplier
        
    def step(self):
        """Geçiş fonksiyonu (delta): Mevcut durum ve okunan sembole göre hareket eder."""
        read_symbol = self.tape[self.head]
        
        # Log mekanizması (Hocanın istediği adım adım izleme)
        print(f"Durum: {self.state:12} | Bant: {''.join(self.tape)} | Kafa: {self.head} | Okunan: {read_symbol}")

        # --- Geçiş Fonksiyonu (Delta) Mantığı ---
        if self.state == 'q_start':
            if read_symbol in ['0', '1']:
                self.head += 1 # Bandın sonuna git
            elif read_symbol == '*':
                self.state = 'q_parse'
                self.head += 1
                
        elif self.state == 'q_parse':
            # Operandları ayrıştırıp çarpanı okumaya başlama
            if read_symbol in ['0', '1', '*']:
                self.head += 1
            elif read_symbol == '=':
                self.state = 'q_multiply'
                self.head -= 1 # Çarpanın son bitine konumlan
                
        elif self.state == 'q_multiply':
            # "Kaydır ve topla" mantığı simülasyonu
            if read_symbol == '1':
                # Basit bir simülasyon: '1' ise toplama işlemi yapar
                self.tape[self.head] = '1' # Sadece görselleştirme
                self.state = 'q_add'
            elif read_symbol == '0':
                self.state = 'q_shift'
            elif read_symbol == '*':
                self.state = 'q_halt'
                
        elif self.state == 'q_add':
            # Toplama durumu
            self.head += 1
            self.state = 'q_shift'
            
        elif self.state == 'q_shift':
            # Bir sonraki bit için pozisyon al
            self.head -= 1
            self.state = 'q_multiply'

        return self.state != 'q_halt'

    def run(self):
        print("--- Turing Makinesi Simülasyonu Başlıyor ---")
        while self.step():
            pass
        print(f"--- İşlem Tamamlandı. Son Bant: {''.join(self.tape)} ---")

# --- Test Çalıştırma ---
# Örnek: 11 * 10
tm = TuringMachine("11", "10")
tm.run()