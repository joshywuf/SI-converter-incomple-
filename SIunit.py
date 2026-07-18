while True:
    print("\nHello this is my custom made py script for SI systen converter/ type 0 to exit")
    print("Instruction: pick the number what to convert eg.. 1, if reverse just -1\n")

    print("[\033[33m1\033[0m]: \033[32mkg to g\033[0m")
    print("[\033[33m2\033[0m]: \033[32mkm to m\033[0m")
    print("[\033[33m3\033[0m]: \033[32mm to cm\033[0m")
    print("[\033[33m4\033[0m]: \033[32ml to ml\033[0m\n")

    try:
        pickVal = int(input("\033[32m> \033[0m"))
        input("\nPress Enter to try continue...")
    except ValueError:
        print("Please pick a valid number.")
        continue 

    if pickVal == 0:
        exit()
        
    elif pickVal == 1:
        while True:
            try:
                kgVal = float(input("kg:"));
                gTrueVal = 1000
                siVal = kgVal * gTrueVal;
                print(str(siVal) + "g")
                input("\nPress Enter to try again...")
                break
            except ValueError:
                print("Please try again")
    elif pickVal == 2:
        while True:
            try:
                kmVal = float(input("km:"));
                mTrueVal = 1000
                siVal = kmVal * mTrueVal;
                print(str(siVal) + "m")     
                input("\nPress Enter to try again...")     
                break
            except ValueError:
                print("Please try again")
    elif pickVal == 3:
        while True:
            try:
                mVal = float(input("m:"));
                cmTrueVal = 100
                siVal = mVal * cmTrueVal;
                print(str(siVal) + "cm")   
                input("\nPress Enter to try again...")       
                break
            except ValueError:
                print("Please try again")
    elif pickVal == 4:
        while True:
            try:
                lVal = float(input("l:"));
                mlTrueVal = 1000
                siVal = lVal * mlTrueVal;
                print(str(siVal) + "l")         
                input("\nPress Enter to try again...") 
                break
            except ValueError:
                print("Please try again")
    else:
        print("\033[1mPlease pick the instructed options\033[4m")
