import unittest
from navbat import ShifoxonaNavbati, SmsKuzatuvchi, EmailKuzatuvchi, IlovaKuzatuvchi


class TestObserver(unittest.TestCase):
    def test_1_uchala_kuzatuvchi_xabar_oladi(self):
        navbat = ShifoxonaNavbati("Jonibek")
        sms = SmsKuzatuvchi("+998901234567")
        email = EmailKuzatuvchi("jony@mail.uz")
        ilova = IlovaKuzatuvchi("jony_123")

        navbat.qoshish(sms)
        navbat.qoshish(email)
        navbat.qoshish(ilova)

        navbat.navbatni_ozgartirish(5, "navbatingiz yaqinlashdi")

        self.assertEqual(len(sms.xabarlar), 1)
        self.assertEqual(len(email.xabarlar), 1)
        self.assertEqual(len(ilova.xabarlar), 1)

    def test_2_ochirilgan_kuzatuvchi_xabar_olmaydi(self):
        navbat = ShifoxonaNavbati("Jonibek")
        sms = SmsKuzatuvchi("+998901234567")
        email = EmailKuzatuvchi("jony@mail.uz")
        ilova = IlovaKuzatuvchi("jony_123")

        navbat.qoshish(sms)
        navbat.qoshish(email)
        navbat.qoshish(ilova)

        navbat.navbatni_ozgartirish(5, "navbatingiz yaqinlashdi")
        navbat.ochirish(email)
        navbat.navbatni_ozgartirish(1, "shifokor xonasiga kiring")

        self.assertEqual(len(sms.xabarlar), 2)
        self.assertEqual(len(ilova.xabarlar), 2)
        self.assertEqual(len(email.xabarlar), 1)


if __name__ == "__main__":
    unittest.main()