import tkinter as tk
from tkinter import ttk, messagebox 
import urllib.request
import json
from hotel import HotelManager

def convert_currency(amount_gbp, target_currency):
    """Converts GBP to USD or EUR using ExchangeRate-API (with safe fallback)."""
    if target_currency == "GBP":
        return amount_gbp
    try:
        url = "https://er-api.com"
        with urllib.request.urlopen(url, timeout=4) as response:
            data = json.loads(response.read().decode())
            rate = data["rates"].get(target_currency, 1.0)
            return round(amount_gbp * rate, 2)
    except Exception:
        fallback = {"USD": 1.27, "EUR": 1.17}
        return round(amount_gbp * fallback.get(target_currency, 1.0), 2)

class HotelApp:
        def __init__(self, root):
            self.root = root
            self.root.title("Sunrise Hotel - Room Booking System")
            self.root.geometry("800x500")
            self.hotel = HotelManager()

            tk.Label(root, text="Sunrise Hotel Reception", font=("Arial", 16, "bold"), pady=10).pack()

            self.tabs = ttk.Notebook(root)
            self.tabs.pack(fill="both", expand=True, padx=15, pady=10)

            self.tab_rooms = ttk.Frame(self.tabs)
            self.tab_book = ttk.Frame(self.tabs)
            self.tab_bookings = ttk.Frame(self.tabs)

            self.tabs.add(self.tab_rooms, text="Available Rooms")
            self.tabs.add(self.tab_book, text="Book a Room")
            self.tabs.add(self.tab_bookings, text="Current Bookings")

            self.setup_rooms_tab()
            self.setup_book_tab()
            self.setup_bookings_tab()
            self.refresh_data()

        def setup_rooms_tab(self):
            cols = ("Room Number", "Type", "Price/Night (£)", "Status")
            self.tree_rooms = ttk.Treeview(self.tab_rooms, columns=cols, show="headings")
            for c in cols:
                self.tree_rooms.heading(c, text=c)
                self.tree_rooms.column(c, anchor="center", width=180)
            self.tree_rooms.pack(fill="both", expand=True, padx=10, pady=10)

        def setup_book_tab(self):
            frame = ttk.Frame(self.tab_book, padding=20)
            frame.pack(fill="both", expand=True)

            ttk.Label(frame, text="Select Room:").grid(row=0, column=0, sticky="w", pady=6)
            self.room_var = tk.StringVar()
            self.room_box = ttk.Combobox(frame, textvariable=self.room_var, state="readonly", width=30)
            self.room_box.grid(row=0, column=1, pady=6)

            ttk.Label(frame, text="Guest Name:").grid(row=1, column=0, sticky="w", pady=6)
            self.name_entry = ttk.Entry(frame, width=33)
            self.name_entry.grid(row=1, column=1, pady=6)

            ttk.Label(frame, text="Contact Number:").grid(row=2, column=0, sticky="w", pady=6)
            self.contact_entry = ttk.Entry(frame, width=33)
            self.contact_entry.grid(row=2, column=1, sticky="w", pady=6)

            ttk.Label(frame, text="Check-in (YYYY-MM-DD):").grid(row=3, column=0, sticky="w", pady=6)
            self.date_entry = ttk.Entry(frame, width=33)
            self.date_entry.insert(0, "2026-12-10")
            self.date_entry.grid(row=3, column=1, pady=6)

            ttk.Label(frame, text="Nights:").grid(row=4, column=0, sticky="w", pady=6)
            self.nights_entry = ttk.Entry(frame, width=33)
            self.nights_entry.insert(0, "1")
            self.nights_entry.grid(row=4, column=1, pady=6)

            ttk.Label(frame, text="Currency:").grid(row=5, column=0, sticky="w", pady=6)
            self.curr_var = tk.StringVar(value="GBP")
            ttk.Combobox(frame, textvariable=self.curr_var, values=["GBP", "USD", "EUR"], state="readonly",width=30).grid(row=5, column=1, pady=6)

            self.bill_label = ttk.Label(frame, text="Total Bill: £0.00", font=("Arial", 11, "bold"))

            btns = ttk.Frame(frame)
            btns.grid(row=7, column=0, columnspan=2)
            ttk.Button(btns, text="Calculate Bill", command=self.calc_bill).pack(side="left", padx=8)
            ttk.Button(btns, text="Confirm Booking", command=self.make_booking).pack(side="left", padx=8)

        def setup_bookings_tab(self):
            top = ttk.Frame(self.tab_bookings, padding=10)
            top.pack(fill="x")
            ttk.Label(top, text="Search Guest or ID:").pack(side="left")
            self.search_var = tk.StringVar()
            self.search_var.trace_add("write", lambda *a: self.refresh_data())
            ttk.Entry(top, textvariable=self.search_var, width=25).pack(side="left", padx=8)

            cols = ("ID", "Guest", "Room", "Type", "Check-In", "Nights", "Total (£)", "Status")
            self.tree_bookings = ttk.Treeview(self.tab_bookings, columns=cols, show="headings")
            for c in cols:
                self.tree_bookings.heading(c, text=c)
                self.tree_bookings.column(c, anchor="center", width=90)
            self.tree_bookings.pack(fill="both", expand=True, padx=10, pady=5)

            ttk.Button(self.tab_bookings, text="Cancel Selected Booking", command=self.cancel_booking).pack(pady=8)

        def calc_bill(self):
            try:
                room_num = int(self.room_var.get().split(" - ")[0])
                nights = int(self.nights_entry.get())
                if nights <=0:
                    raise ValueError("Nights must be 1 or more.")
                room = next(r for r in self.hotel.rooms if r.room_number == room_num)
                gbp = room.price_per_night * nights
                curr = self.curr_var.get()
                converted = convert_currency(gbp, curr)
                self.bill_label.config(text=f"Total Bill: {converted:.2f} {curr} (£{gbp:.2f} GBP)")
            except Exception as e:
                messagebox.showerror("Error", str(e))

        def make_booking(self):
            try:
                room_num = int(self.room_var.get().split(" - ")[0])
                booking = self.hotel.book_room(
                    room_num, self.name_entry.get(), self.contact_entry.get(),
                    self.date_entry.get(), int(self.nights_entry.get())
                )
                messagebox.showinfo("Booked", f"Booking Confirmed! ID: {booking.booking_id}")
                self.name_entry.delete(0, tk.END)
                self.refresh_data()
            except Exception as e:
                messagebox.showerror("Booking Failed", str(e))

        def cancel_booking(self):
            sel = self.tree_bookings.selection()
            if not sel:
                messagebox.showwarning("Select Booking", "Click a booking in the list first.")
                return
            b_id = self.tree_bookings.item(sel[0])["values"][0]
            try:
                self.hotel.cancel_booking(b_id)
                messagebox.showinfo("Cancelled", f"Booking {b_id} cancelled.")
                self.refresh_data()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        def refresh_data(self):
            for row in self.tree_rooms.get_children():
                self.tree_rooms.delete(row)
            choices = []
            for r in self.hotel.get_available_rooms():
                self.tree_rooms.insert("", tk.END, values=(r.room_number, r.room_type, f"£{r.price_per_night:.2f}", r.get_status()))
                choices.append(f"{r.room_number} - {r.room_type} (£{r.price_per_night})")
            self.room_box["values"] = choices
            self.room_var.set(choices[0] if choices else "")

            for row in self.tree_bookings.get_children():
                self.tree_bookings.delete(row)
            q = self.search_var.get().lower()
            for b in self.hotel.bookings:
                if q in b.guest_name.lower() or q in b.booking_id.lower():
                    self.tree_bookings.insert("", tk.END, values=(
                        b.booking_id, b.guest_name, b.room_number, b.room_type, b.check_in, b.nights, f"£{b.total_cost:.2f}", b.status
                    ))

if __name__ == "__main__":
    root = tk.Tk()
    app = HotelApp(root)
    root.mainloop()