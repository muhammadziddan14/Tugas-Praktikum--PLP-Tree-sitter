# Deklarasi variabel numerik awal
price: float = 15000.0
qty: int = 2
discount: int = 2500

# Operasi aritmatika valid (presedensi * sebelum - dan promosi int / int -> float)
subtotal: float = price * qty - discount
avg_per_item: float = discount / qty

# Skenario error tipe numerik & fungsi
bad_ratio: int = discount / qty
bad_qty: int = 2.5

func calculate_tax(tax_rate: float) -> float {
    return "0.1"
}

calculate_tax("0.1")
label: str = "Total: " + subtotal