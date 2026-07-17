"""
1. The Marketplace Hierarchy
Krijo një klasë bazë me emrin BusinessListing me atributet name dhe location, si edhe me një metodë display_info().

Pastaj krijo dy klasa bijë:
ServiceListing (për shembull, për shërbime si riparime shtëpie) dhe
ProductListing (për shembull, për produkte si pajisje hardware).
Bëj override të metodës display_info() në të dyja klasat child, në mënyrë që secila të shfaqë informacion specifik sipas llojit të vet.
"""


class BusinessListing:
    def __init__(self, name, location):
        self.__name = name
        self.__location = location 

    def display_info(self):
        print(f"{self.name} {self.location}")



class ServiceListing(BusinessListing):
    
    def display_info(self):
        print(f"Sherbimi: {self.name} Lokacioni: {self.location}")

    

marketing = ServiceListing("Marketing", "Durres")
marketing.__setattr__("__name", "SEO")
marketing.__getattr__("__name")


class ProductListing(BusinessListing):
    
    def display_info(self):
        print(f"Produkti: {self.name} Lokacioni: {self.location}")

"""
Krijo një klasë InstagramLead.

Bëji atributet __email dhe __phone_number private, në mënyrë që të mos mund të aksesohen drejtpërdrejt nga jashtë klasës.

Shkruaj metoda getter dhe setter për të marrë dhe përditësuar këto vlera, duke u siguruar që metoda set_email të kontrollojë nëse string-u i ri përmban simbolin "@" përpara se ta përditësojë.

Nëse email-i nuk është i vlefshëm, shfaq një mesazh gabimi.
"""


"""
10. Sistemi i rezervimeve

Krijo një klasë Booking që përfaqëson një rezervim.
Kjo klasë duhet të mbaj atributet:
- client_name
- booking_type
- base_fee 
- payment_details

Klasa Booking duhet të ketë një metodë "calculate_fee()" që kthen koston totale të rezervimit.

Më pas krijo dy child classes:
--> StandardBooking
--> PremiumBooking

Të dyja duhet të trashëgojnë nga Booking dhe të bejn override metodën calculate_fee().
Për Encapsulation:
ruaj __payment_details si atribut privat
"""


