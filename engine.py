import re

# Buat objek engine
class Engine:
    # inisialisasi Atribut Engine
    def __init__(self):
        # Array Menu (Ditambahkan key 'emoji')
        self.menu_data = {
            "kopi": {"price": 15000, "desc": "Kopi Hitam Klasik", "emoji": "☕"},
            "latte": {"price": 20000, "desc": "Espresso dengan susu steamed", "emoji": "🥛"},
            "teh": {"price": 10000, "desc": "Teh Melati Hangat", "emoji": "🍵"},
            "espresso": {"price": 18000, "desc": "Shot kopi murni pekat", "emoji": "☕"}
        }
        
        # Regex Patterns
        self.re_number = r"\b(\d+)\b"
        
        # Membuat pola regex dinamis dari keys menu
        menu_keys = "|".join(self.menu_data.keys())
        self.re_menu = rf"\b({menu_keys})\b" # Untuk mencari nama menu dalam kalimat
        self.re_split = r"[,.]|\bdan\b|\b&\b" # Untuk mencari kalimat jika terdapat . , dan &
        
        # Mendefinisikan regex yang sebelumnya dipanggil tapi belum dibuat
        self.re_cancel_all = r"\b(hapus semua|cancel semua)\b"
        self.re_reduce = r"\b(kurangi|kurang|hapus)\b"

    def _parse_single_segment(self, text):
        text = text.lower().strip()

        item_match = re.search(self.re_menu, text)
        if not item_match:
            return None
        item_key = item_match.group(1)

        qty_match = re.search(self.re_number, text)
        qty = int(qty_match.group(1)) if qty_match else 1

        # Diperbaiki: Menggunakan {} untuk dictionary dan menambahkan koma
        return {
            "item": item_key,
            "qty": qty,
            "price": self.menu_data[item_key]['price'],
            "emoji": self.menu_data[item_key]['emoji']
        }

    def detect_intent(self, text):
        text = text.lower()
        
        # Diperbaiki: Tanda kutip berlebih di tengah string dihilangkan
        if re.search(r"\b(reset|ulang|batal semua)\b", text):
            return "RESET"
        if re.search(self.re_cancel_all, text):
            return "RESET"
        if re.search(self.re_reduce, text):
            return "REDUCE_ITEM"
        if re.search(r"\b(menu|daftar apa saja|jual apa|list)\b", text):
            return "ASK_MENU"
        if re.search(r"\b(selesai|bayar|checkout|cukup)\b", text):
            return "CHECKOUT"
        if re.search(r"\b(ya|yes|oke|betul|siap|baik)\b", text):
            return "YES"
        if re.search(r"\b(tidak|enggak|batal|no|salah)\b", text):
            return "NO"
            
        return "UNKNOWN"
        
    def print_menu(self):
        # Opsional: Dibuat sedikit lebih rapi saat diprint
        print("=== DAFTAR MENU ===")
        for key, val in self.menu_data.items():
            print(f"{val['emoji']} {key.capitalize()}: Rp{val['price']} ({val['desc']})")