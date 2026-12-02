# input
menu = input("Nama Menu: ")
harga_per_porsi = int(input("Harga per Porsi: "))
jumlah_porsi = int(input("Jumlah Porsi: "))
diskon = float(input("Diskon: "))

# logic
diskon /= 100

subtotal = harga_per_porsi * jumlah_porsi
subtotal_after_disc = subtotal * (1 - diskon)
diskon *= subtotal
ppn = subtotal_after_disc * 0.11
total = subtotal_after_disc + ppn

# display output
print(f"""
=== STRUK PEMBELIAN ===
Menu      : {menu} x{jumlah_porsi}
Subtotal  : Rp {subtotal:,.0f}
Diskon    : Rp {int(diskon):,.0f}
PPN (11%) : Rp {int(ppn):,.0f}
TOTAL     : Rp {int(total):,.0f}
""")
