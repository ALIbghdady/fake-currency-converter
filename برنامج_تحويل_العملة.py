import time
import os




ascii_mony = """
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡤⡄⠒⠊⠉⢀⣀⢨⠷⡄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⡇⠈⢹⣩⢟⣜⣐⡵⡿⢇⠀⠀⠀⠀⠀⠀
⠀⠀⡠⠖⠊⠉⠀⠀⠈⠻⢅⠀⠀⠀⠀⠀⠈⠒⠠⢀⠀⠀
⠀⡜⠁⠀⠀⠀⠀⠀⠀⠀⠀⠙⠢⣄⠀⠀⠀⠀⣀⣀⣼⠂
⢰⠃⠀⠀⠀⡀⡀⠀⠀⠀⠀⠀⠀⠈⢷⡲⡺⣩⡤⢊⠌⡇
⠸⡆⠀⠀⡞⠀⡇⠀⢰⣓⢢⣄⠀⠀⢸⣞⡞⢉⠔⡡⢊⣷
⠀⢣⠀⠀⠹⡄⡇⠀⢸⣂⡡⢖⠳⣄⢸⢋⠔⡡⢊⣰⠠⠋
⠀⠀⢣⡀⠀⠈⠁⠀⠸⣗⠾⣙⣭⡾⢿⡶⢏⠁⠀⠀⠀⠀
⠀⠀⠀⠳⡀⠀⠀⠀⠀⠻⣽⠊⣡⠞⢉⢔⠝⣑⢄⠀⠀⠀
⠀⠀⠀⢀⣹⣆⠀⠀⠀⠀⠈⠳⣤⢊⠔⡡⠊⢁⡤⠓⠄⠀
⠀⡶⡿⣋⣵⢟⣧⠀⠀⠀⠀⠀⠈⢧⡊⣀⠔⡩⠐⣀⠙⡄
⠸⡇⢹⣋⠕⡫⠘⡇⠀⣄⠀⠀⠀⠀⢻⡕⢁⠤⠊⢁⡀⡇
⠀⡇⠀⠳⣵⢊⢽⡇⠀⡏⢳⡀⠀⠀⠀⣟⣡⠴⠚⡉⠠⡇
⠀⠘⢆⡀⠈⠉⠉⠀⠀⣧⣼⡗⠀⠀⠀⣹⠐⣈⠠⠤⣰⠀
⠀⠀⠀⠙⠦⡀⠀⠀⠀⠉⠉⠀⠀⠀⢀⡯⠥⣒⣂⡱⠃⠀
⠀⠀⠀⠀⠀⠈⢧⠀⠀⠀⠀⠀⠀⢀⣞⣉⠭⠴⠋⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠘⡆⠀⡶⣶⠶⠒⠉⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""






def clear( ) :#دالة المسح
    os.system("clear")
    
coin = {
"USD" : 1.0,
"EUR" : 0.85,
"EGP" : 30.5,
"RMB" : 6.5 }



def print_coin ( ) :#دالة أخذ البيانات كاملة
    print("\n") 
    print(ascii_mony,"\n\n")
    for key in coin:
        print(f"{key}  :  {coin[key]}")
        
    coin_1= input("\nchoose a currensy to convert from : ").upper()#العملة 1
    
    def amount( ):# الكمية  و التكرار 
        amont=float(   input("Enter the amount : ")    )
        if input(f"you enterd {amont}:{coin_1}  ,confirm ? (y/n)").lower( ) != "y":
            amount( )
        return amont
 
    amont = amount( )#استدعاء دالة الكمية
    
    
    clear ( ) # المسح لإختيار التحويل لعملة ٢
    print("\n") 
    for key in coin:#عرض اسعار العملات بعد المسح
        print(f"{key}  :  {coin[key]}") 
    
    coin_2= input("\nchoose a currensy to convert to : ").upper( )#التبديل ل :   
    
    time.sleep(1)#التأخير و العرض
    print("\nAnalizing your request ...... please wait")
    time.sleep(2)
    print(f"\nchicking for {coin_2}'s best rates available ...... please wait ")
    time.sleep(2)
    print(f"\ngetting a discount price for {coin_1} ...... please wait")
    time.sleep(1)
    
    
    if coin_1 not in coin :#اذا العملة 1 خطأ
        print(f"\nthe {coin_1} is not defind.")
        time.sleep(1)
        input("\npress enter to repit agen ...... ")
        time.sleep(1)
        clear( )
        print_coin( )
        
    elif coin_2 not in coin :#اذا العملة 2 خطأ
        print(f"\nthe {coin_2} is not defind.")
        time.sleep(1)
        input("\npress enter to repit agen ...... ")
        time.sleep(1)
        clear( )
        print_coin( )
        
        
    #القيمة بعد العملية 
    prix=( coin[coin_2] / coin[coin_1] )
    
    print(f"\n \n1 {coin_1}  =  {prix} {coin_2}")
    choice = input("\nenter ( y or n ) : ").lower( )
    if choice != "y" :
        print("rapite agen .....")
        time.sleep(3)
        print_coin ( )
    
    print(f"\n \n your {coin_1}  ---->  {prix * amont}{coin_2}")
    
              
            

            
                                    
    
print_coin( )

    