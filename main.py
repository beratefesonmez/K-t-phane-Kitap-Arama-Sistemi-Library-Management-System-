from typing import List

class Kitap:
    """Kitap bilgilerini tutan sinif."""
    def __init__(self, name: str, author: str, year: int):
        self.name = name        # Kitabın adı
        self.author = author    # Kitabın yazarı
        self.year = year        # Yayın yılı

    def __str__(self):
        """Kitap bilgilerini formatli bir şekilde döndürür."""
        return f"Kitap Adi: {self.name}, Yazar: {self.author}, Yayin Yili: {self.year}"

class Library:
    """Kütüphane işlemlerini yöneten sinif."""
    def __init__(self):
        # Kitaplar listesi veri yapısı
        self.books: List[Kitap] = []

    def add_book(self, book: Kitap):
        """Yeni bir kitap nesnesini listeye ekler."""
        self.books.append(book)
        print(f"\n'{book.name}' başariyla eklendi.")

    def remove_book(self, book_name: str):
        """İsme göre kitabi bulur ve siler."""
        found = False
        for book in self.books:
            if book.name.lower() == book_name.lower():
                self.books.remove(book)
                print(f"\n'{book_name}' başariyla silindi.")
                found = True
                break
        if not found:
            print(f"\n'{book_name}' isimli kitap bulunamadi.")

    def search_by_name(self, book_name: str):
        """Lineer arama ile isme göre arama yapar."""
        results = [book for book in self.books if book_name.lower() in book.name.lower()]
        self._display_results(results)

    def search_by_author(self, author_name: str):
        """Lineer arama ile yazara göre arama yapar."""
        results = [book for book in self.books if author_name.lower() in book.author.lower()]
        self._display_results(results)

    def list_books(self):
        """Tüm kitaplari listeler."""
        if not self.books:
            print("\nKütüphane şu an boş.")
        else:
            print("\n--- Kütüphanedeki Tüm Kitaplar ---")
            for book in self.books:
                print(book)

    def _display_results(self, results: List[Kitap]):
        """Arama sonuçlarini göstermek için yardimci metot."""
        if results:
            print("\n--- Arama Sonuçları ---")
            for book in results:
                print(book)
        else:
            print("\nEşleşen bir kayit bulunamadı.")

def main():
    """Konsol menüsü ve kullanici etkileşimi."""
    library = Library()

    while True:
        print("\nKütüphane Kitap Arama Sistemi")
        print("1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. Kitap Ara (İsme Göre)")
        print("4. Kitap Ara (Yazara Göre)")
        print("5. Tüm Kitaplari Listele")
        print("6. Çikiş")

        choice = input("\nSeçiminizi yapin (1-6): ").strip()

        if choice == '1':
            name = input("Kitap Adi: ").strip()
            if not name:
                print("Kitap adi boş olamaz.")
                continue
            author = input("Yazar: ").strip()
            if not author:
                print("Yazar adi boş olamaz.")
                continue
            year_input = input("Yayin Yili: ").strip()
            try:
                year = int(year_input)
                if year <= 0:
                    raise ValueError
                new_book = Kitap(name, author, year)
                library.add_book(new_book)
            except ValueError:
                print("Geçersiz yayin yili. Pozitif bir tam sayi girin.")

        elif choice == '2':
            name_to_delete = input("Silmek istediğiniz kitabin tam adini girin: ").strip()
            if not name_to_delete:
                print("Kitap adi boş olamaz.")
                continue
            library.remove_book(name_to_delete)

        elif choice == '3':
            search_name = input("Aramak istediğiniz kitabin adini girin: ").strip()
            if not search_name:
                print("Arama terimi boş olamaz.")
                continue
            library.search_by_name(search_name)

        elif choice == '4':
            search_author = input("Aramak istediğiniz yazarin adini girin: ").strip()
            if not search_author:
                print("Arama terimi boş olamaz.")
                continue
            library.search_by_author(search_author)

        elif choice == '5':
            library.list_books()

        elif choice == '6':
            print("Uygulamadan çikiliyor... İyi günler!")
            break

        else:
            print("Geçersiz seçim! Lütfen 1-6 arasinda bir değer girin.")

if __name__ == "__main__":
    main()