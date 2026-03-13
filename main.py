meme_dict = {
      "CRINGE": "Garip ya da utandırıcı bir şey",
      "LOL": "Komik bir şeye verilen cevap (gülmek)",
      "ROFL": "Çok komik bir şeye verilen aşırı gülme tepkisi",
      "SHEESH": "Şaşırma veya abartılı tepki",
      "CREEPY": "Korkutucu veya ürkütücü",
      "AGGRO": "Agresifleşmek / sinirlenmek",
      "NOOB": "Acemi oyuncu",
      "PRO": "Çok iyi oyuncu",
      "OP": "Aşırı güçlü",
      "NERF": "Bir şeyi zayıflatmak (oyunda)",
      "BUFF": "Bir şeyi güçlendirmek",
      "LAG": "Oyunda gecikme olması",
      "TROLL": "İnsanları kızdırmak için yapılan yorum",
      "SPAM": "Aynı mesajı sürekli göndermek",
      "FLEX": "Hava atmak",
      "DM": "Özel mesaj",
      "LIKE": "Beğenmek",
      "AFK": "Klavye başında olmamak",
      "GG": "İyi oyun demek",
      "EZ": "Çok kolay oldu demek"
            }



word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("böyle bir kelime bulunamadı.")
