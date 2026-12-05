class Kuzatuvchi:
    def xabar_olish(self, bemor, navbat_raqami, holat):
        pass


class ShifoxonaNavbati:
    def __init__(self, bemor):
        self.bemor = bemor
        self.navbat_raqami = 0
        self.holat = "Kutilmoqda"
        self.kuzatuvchilar = []  

    def qoshish(self, kuzatuvchi):
        self.kuzatuvchilar.append(kuzatuvchi)

    # Kuzatuvchini ro'yxatdan chiqarish
    def ochirish(self, kuzatuvchi):
        if kuzatuvchi in self.kuzatuvchilar:
            self.kuzatuvchilar.remove(kuzatuvchi)

    def navbatni_ozgartirish(self, yangi_raqam, yangi_holat):
        self.navbat_raqami = yangi_raqam
        self.holat = yangi_holat
        for kuzatuvchi in self.kuzatuvchilar:
            kuzatuvchi.xabar_olish(self.bemor, self.navbat_raqami, self.holat)


class SmsKuzatuvchi(Kuzatuvchi):
    def __init__(self, telefon):
        self.telefon = telefon
        self.xabarlar = []

    def xabar_olish(self, bemor, navbat_raqami, holat):
        xabar = f"SMS ({self.telefon}): {bemor}, navbatingiz #{navbat_raqami} - {holat}"
        self.xabarlar.append(xabar)
        print(xabar)


class EmailKuzatuvchi(Kuzatuvchi):
    def __init__(self, email):
        self.email = email
        self.xabarlar = []

    def xabar_olish(self, bemor, navbat_raqami, holat):
        xabar = f"Email ({self.email}): {bemor}, navbatingiz #{navbat_raqami} - {holat}"
        self.xabarlar.append(xabar)
        print(xabar)


class IlovaKuzatuvchi(Kuzatuvchi):
    def __init__(self, ilova_id):
        self.ilova_id = ilova_id
        self.xabarlar = []

    def xabar_olish(self, bemor, navbat_raqami, holat):
        xabar = f"Ilova ({self.ilova_id}): {bemor}, navbatingiz #{navbat_raqami} - {holat}"
        self.xabarlar.append(xabar)
        print(xabar)


if __name__ == "__main__":
    navbat = ShifoxonaNavbati("Jonibek Yuldashov")

    sms = SmsKuzatuvchi("+998901234567")
    email = EmailKuzatuvchi("jony@mail.uz")
    ilova = IlovaKuzatuvchi("user_1")

    navbat.qoshish(sms)
    navbat.qoshish(email)
    navbat.qoshish(ilova)

    print("1-o'zgarish (3 ta kuzatuvchiga xabar ketadi)")
    navbat.navbatni_ozgartirish(5, "Navbatingiz yaqinlashdi")

    navbat.ochirish(email)

    print("\n 2-o'zgarish (Email o'chirilgan, 2 tasiga xabar ketadi)")
    navbat.navbatni_ozgartirish(1, "Shifokor xonasiga kiring")