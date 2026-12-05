from datetime import date

class CafeCalculator:
    def __init__(self,
                 weekly_discounts: list,
                 menu: dict,
                 usual_customer_discount: float = 0):
        if (len(weekly_discounts) != 7):
            raise ValueError("Щотижневі знижки мають бути розписані на кожен день тижня")
        
        for discount in weekly_discounts:
            if (discount < 0 or discount > 1):
                raise ValueError(f"Щотижнева знижка має становити число в межах [0, 1]")
        
        if (usual_customer_discount < 0 or usual_customer_discount > 1):
                raise ValueError(f"Знижка для постійних відвідувачів має становити число в межах [0, 1]")

        for item in menu.items():
            if type(item[0]) is not str:
                raise TypeError("Назва страви у меню не рядкового типу")
            
            if (type(item[1]) is not float) and (type(item[1]) is not int):
                raise TypeError(f"Ціна страви {item[0]} у меню не типу float або int")
            
            if item[1] < 0:
                raise ValueError(f"Ціна {item[0]} має становити невід'ємне число")
        
        self.weekly_discounts = weekly_discounts
        self.menu = menu
        self.usual_customer_discount = usual_customer_discount
    
    def printReceipt(self,
                      dishes_ordered: list,
                      date: date,
                      is_usual_customer: bool = False):
        total = 0
        max_dish_length = 0

        for item in dishes_ordered:
            try:
                dish_price = self.menu[item]
                total += dish_price
            except KeyError:
                print(f"Страву з назвою {item} не знайдено")
                return

        weekly_discount = self.weekly_discounts[date.weekday()]
        
        max_row_length = 100
        print(" РАХУНОК ".center(max_row_length, "="))
        print(date.strftime("%m/%d/%Y").center(max_row_length))
        print("=" * max_row_length)
        for item in dishes_ordered:
            print(f"| {item:<{max_row_length - 19}} | {self.menu[item]:>8.2f} UAH |")
        print("=" * max_row_length)
        print(f"Без знижки: {total} UAH")
        if weekly_discount > 0:
            print(f"З урахуванням щотижневої знижки (-{weekly_discount * 100:.2f}%): {total * (1 - weekly_discount):.2f} UAH")
        if is_usual_customer and self.usual_customer_discount > 0:
            print(f"З урахуванням знижки для постійних клієнтів і щотижневої (-{(self.usual_customer_discount + weekly_discount) * 100:.2f}%): \
{total * (1 - weekly_discount - self.usual_customer_discount):.2f} UAH")
        print("=" * max_row_length)

weekly_discs = [0.1, 0.1, 0.1, 0.1, 0.2, 0.05, 0]
menu = {
    "Borshch": 120,
    "Varenyky z vyshneiu": 110,
    "Deruny zi smetanoiu": 95,
    "Holubtsi": 135,
    "Kotleta po-kyivsky": 180,
    "Syrnyky": 105,
    "Banosh z brynzoю": 140,
    "Kholodets": 115,
    "Salo z chasnykom": 85,
    "Okroshka": 90,
    "Solyanka": 130,
    "Bograch": 155,
    "Pampushky z chasnykom": 45,
    "Nalysnyky z syrom": 100,
    "Kovbasa domashnia": 160,
    "Uzvar": 40,
    "Kompot": 35,
    "Medivnyk": 95,
    "Kyivskyi tort": 125,
    "Kvas": 50
}

calc = CafeCalculator(weekly_discs, menu, 0.3)

order = list(map(lambda s: s.strip(), 
                 input("Введіть назви страв, які було замовлено (через кому): ").split(",")))
is_usual_customer = True if input("Чи є клієнт постійним? (так/ні): ") == "так" else False
calc.printReceipt(order, date.today(), is_usual_customer)