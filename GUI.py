import tkinter as tk
from tkinter import ttk, messagebox
from scrapers.Hepsiburada_Scraper import get_hepsiburada_data
from scrapers.Amazon_Scraper import get_amazon_data
from scrapers.Trendyol_Scraper import get_trendyol_data

class GuiApp:
    def __init__(self,window):
        self.window=window
        window.geometry("1200x700")
        window.minsize(1200,700)
        window.title("Web Scraper")

        # Ürün ismi yazma kutusu
        self.searchEntry=tk.Entry(width=50, font=("Arial", 14, "bold"), justify="center")
        self.searchEntry.insert(0, "Aramak istediğiniz ürünü girin")
        self.searchEntry.place(y=0, relx=0.5, anchor="n")

        # Site seçim kısmı
        self.optionBox=ttk.Combobox(window,font=("Arial", 11, "normal"),state="readonly")
        self.optionBox['values']=["Tümü","Amazon","Hepsiburada","Trendyol"]
        self.optionBox.current(0)
        self.optionBox.place(y=2,x=100)

        # Arama butonu
        self.searchButton = tk.Button(text="Ara", font=("Arial", 11, "normal"), width=16,                                      command=self.searchButtonClicked)
        self.searchButton.place(y=2, x=910)

        # Tablo görünümü
        self.productTable=ttk.Treeview(window)
        self.productTable["columns"]=("Fiyat")

        #self.productTable.column("Ürün",width=120,minwidth=25,anchor="w")
        self.productTable.column("#0",width=500,minwidth=25,anchor="w")
        self.productTable.column("Fiyat",width=500,minwidth=25,anchor="w")

        self.productTable.heading("#0",text="Ürün",anchor="center")
        self.productTable.heading("Fiyat",text="Fiyat",anchor="center")
        self.productTable.place(relx=0.5,y=100,anchor="n")

        self.searchEntry.bind("<Button-1>",self.click)

    def click(self,*args):
        self.searchEntry.delete(0, "end")


    def searchButtonClicked(self):
        try:
            productName = self.searchEntry.get().strip()
            site = self.optionBox.get()
            if not productName or productName == "Aramak istediğiniz ürünü girin":
                raise ValueError
            # Treeview'ı temizle
            for item_id in self.productTable.get_children():
                self.productTable.delete(item_id)
            def add_site_group(site_baslik, data_list):
                parent_id = self.productTable.insert("", "end", text=site_baslik, open=True)
                for urun in data_list:
                    ad = urun.get("Ad", "")
                    fiyat = urun.get("Fiyat", "")
                    self.productTable.insert(parent_id, "end", text=ad, values=(fiyat,))
            if site == "Tümü":
                trendyol_list = get_trendyol_data(productName)
                amazon_list = get_amazon_data(productName)
                hepsiburada_list = get_hepsiburada_data(productName)
                add_site_group("Trendyol", trendyol_list)
                add_site_group("Amazon", amazon_list)
                add_site_group("Hepsiburada", hepsiburada_list)
            elif site == "Trendyol":
                add_site_group("Trendyol", get_trendyol_data(productName))
            elif site == "Amazon":
                add_site_group("Amazon", get_amazon_data(productName))
            elif site == "Hepsiburada":
                add_site_group("Hepsiburada", get_hepsiburada_data(productName))
        except ValueError:
            messagebox.showerror(title="Hata", message="Boş değer girilemez ")

