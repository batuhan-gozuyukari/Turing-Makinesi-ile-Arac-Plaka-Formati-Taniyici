class TuringMachinePlateRecognizer:
    def __init__(self, plate_input):
        # Kullanıcıdan alınan plaka bilgisini banta yerleştiriyoruz
        # Bandın sonuna bitişi (uzunluğu) tam kontrol etmek için Boşluk (_) karakteri ekliyoruz
        self.plate_input = plate_input.strip()
        self.tape = list(self.plate_input + "_")
        self.head = 0
        self.state = 'q0'  # Başlangıç durumu
        self.step_count = 0
        
        # Durum geçiş fonksiyonu (Transition Function)
        self.transitions = {}
        self._build_transition_table()

    def _build_transition_table(self):
        """
        Turing Makinesi durum geçiş mantığı.
        NNLLNNN formatını (Rakam-Rakam-Harf-Harf-Rakam-Rakam-Rakam) durumlarla kontrol eder.
        """
        rakamlar = [str(i) for i in range(10)]        # '0'-'9'
        harfler = [chr(i) for i in range(65, 91)]    # 'A'-'Z' (Sadece büyük harfler)

        # q0: 1. Karakter -> Rakam olmalı
        for r in rakamlar:
            self.transitions[('q0', r)] = ('q1', 'R')

        # q1: 2. Karakter -> Rakam olmalı
        for r in rakamlar:
            self.transitions[('q1', r)] = ('q2', 'R')

        # q2: 3. Karakter -> Büyük Harf olmalı
        for h in harfler:
            self.transitions[('q2', h)] = ('q3', 'R')

        # q3: 4. Karakter -> Büyük Harf olmalı
        for h in harfler:
            self.transitions[('q3', h)] = ('q4', 'R')

        # q4: 5. Karakter -> Rakam olmalı
        for r in rakamlar:
            self.transitions[('q4', r)] = ('q5', 'R')

        # q5: 6. Karakter -> Rakam olmalı
        for r in rakamlar:
            self.transitions[('q5', r)] = ('q6', 'R')

        # q6: 7. Karakter -> Rakam olmalı
        for r in rakamlar:
            self.transitions[('q6', r)] = ('q7', 'R')

        # q7: Bitiş Kontrolü -> Bantta tam olarak 7 karakter olmalı, yani şimdi Boşluk (_) okunmalı
        self.transitions[('q7', '_')] = ('q_accept', 'R')

    def print_step(self, read_symbol, next_state, move):
        """Her adımda makinenin durumunu ve bandı yazdırır."""
        tape_str = "".join(self.tape)
        head_marker = " " * self.head + "▲"
        print(f"Adım: {self.step_count} | Durum: {self.state} -> {next_state}")
        print(f"Okunan: '{read_symbol}' | Hareket: {move}")
        print(f"Bant: {tape_str}")
        print(f"Kafa: {head_marker}")
        print("-" * 50)

    def run(self):
        """Simülasyonu başlatır ve KABUL / RED durumuna kadar çalıştırır."""
        print(f"\nGiriş Plakası: {self.plate_input}")
        print(f"Başlangıç Bandı: {''.join(self.tape)}\n" + "="*50)
        
        while self.state not in ['q_accept', 'q_reject']:
            self.step_count += 1
            current_symbol = self.tape[self.head]
            
            # Geçiş tablosunda bu durum ve okunan sembol var mı kontrol et
            lookup_key = (self.state, current_symbol)
            
            if lookup_key in self.transitions:
                next_state, move = self.transitions[lookup_key]
                self.print_step(current_symbol, next_state, move)
                
                if move == 'R':
                    self.head += 1
                elif move == 'L':
                    self.head -= 1
                    
                self.state = next_state
            else:
                # Kural dışı bir karakter gelirse (örn: küçük harf, eksik/fazla karakter)
                # Doğrudan RED durumuna geç ve dur
                self.print_step(current_symbol, 'q_reject', 'Dur')
                self.state = 'q_reject'
                break

        # Nihai Sonuç Çıktısı
        print("\n" + "="*20 + " SİMÜLASYON SONUCU " + "="*20)
        if self.state == 'q_accept':
            print(f"Sonuç: KABUL  (Plaka formatı GEÇERLİ)")
        else:
            print(f"Sonuç: RED    (Plaka formatı GEÇERSİZ)")
        print("="*59 + "\n")


# --- KULLANICI ETKİLEŞİMLİ GİRİŞ ALANI ---
if __name__ == "__main__":
    print("--- Turing Makinesi ile Araç Plaka Formatı Tanıyıcı ---")
    
    # Plakayı artık terminalde videoyu çekerken sen giriyorsun kanka
    girilen_plaka = input("Kontrol edilecek plakayı girin (Örn: 55AB123): ")
    
    tm = TuringMachinePlateRecognizer(girilen_plaka)
    tm.run()