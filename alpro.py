nilai = int(input("masukan nilai: "))
mengulang = 3

if nilai <= 75:
    while mengulang >= 1:
        nilai = int(input("masukan nilai remidi: "))
        
        if nilai >= 75 and nilai <= 80:
            print("Lulus dengan remidi")
            break
        else:
            mengulang -= 1
            print(f"kesempatan mengulang sisa {mengulang}")
    else:
        print("Tidak lulus")
else:
    print("Lulus")