import random
import time
#kullanmak isteddiğimiz methodları çağırdık

class Kumanda():
    def __init__(self,tv_durum="Kapalı",tv_ses=0,kanal_listesi=["Trt"],kanal="Trt"):
        self.tv_durum=tv_durum
        self.tv_ses=tv_ses
        self.kanal_listesi=kanal_listesi
        self.kanal=kanal

    def tv_ac(self):
        if (self.tv_durum=="Açık"):
            print("Televizyon Zaten Açık...")

        else:
            print("Televizyon Açıkılıyor")
            self.tv_durum="Açık"

    def tv_kapat(self):
        if (self.tv_durum=="Kapalı"):
            print("Televizyon Zaten Kapalı...")

        else:
            print("Televizyon Kapanıyor...")
            self.tv_durum="Kapalı"

    def ses_ayarları(self):

        while(True):
            cevap=input("Sesi azalt:'<'\n Sesi Artır:'>'\n Çıkış:çıkış")

            if(cevap=="<"):
                if(self.tv_durum !=0):
                    self.tv_ses-=1
                    print("ses:",self.tv_ses)

            elif(cevap==">"):
                if (self.tv_durum!=31):
                    self.tv_ses+=1
                    print("Ses:",self.tv_ses)

            else:
                print("Ses güncellendi:",self.tv_ses)
                break

        def kanal_ekle(self,kanal_ismi):

            print("Kanal ekleniyor...")
            time.sleep(2)

            self.kanal_listesi.append(kanal_ismi)

            print("Kanal Eklandi......")


        def rastgele_kanal(self):
            rastgele=random.randint(0,len(self.kanal_listesi)-1)

            self.kanal=self.kanal_listesi[rastgele]
            print("Şu anki kanal:",self.kanal)
        
        def __len__(self):
            return len(self.kanal_listesi)
        def __str__(self):
            return "Tv Durumu: {}\n"