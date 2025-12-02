togri_parol="python123"
urinishlar=3
muvaffaqiyat=False
print("Tizimga kirish")
print("="*30)
while urinishlar>0:
    kiritilgan_parol=input(f"Parol kiriting({urinishlar}urinish qoldi):")
    if kiritilgan_parol==togri_parol:
        print("Parol to'g'ri! Tizimga xush kelibsiz")
        muvaffaqiyat=True
        break
    else:
        urinishlar-=1
        if urinishlar>0:
            print(f"Parol noto'g'ri! Yana{urinishlar} urinish qoldi")
        else:
            print("Barcha urinishlar tugadi.Hisob bloklandi!")
if not muvaffaqiyat:
    print("Iltimos,keyinroq urinib ko'ring yoki adminstratga murojaat qiling")