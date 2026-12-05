class NaqshsizNavbat:
    def __init__(self, bemor, sms_bor=True, email_bor=True, ilova_bor=True):
        self.bemor = bemor
        self.sms_bor = sms_bor
        self.email_bor = email_bor
        self.ilova_bor = ilova_bor

    def navbatni_ozgartirish(self, yangi_raqam, yangi_holat):
        if self.sms_bor:
            print(f"SMS: {self.bemor}, navbat #{yangi_raqam} - {yangi_holat}")
        if self.email_bor:
            print(f"Email: {self.bemor}, navbat #{yangi_raqam} - {yangi_holat}")
        if self.ilova_bor:
            print(f"Ilova: {self.bemor}, navbat #{yangi_raqam} - {yangi_holat}")


if __name__ == "__main__":
    navbat = NaqshsizNavbat("Jonibek")
    navbat.navbatni_ozgartirish(5, "navbatingiz yaqinlashdi")

    navbat.email_bor = False
    navbat.navbatni_ozgartirish(1, "shifokor xonasiga kiring")