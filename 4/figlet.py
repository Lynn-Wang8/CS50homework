from pyfiglet import Figlet, FontNotFound
import sys
import random
try:
    if len(sys.argv)==1:
        a=input("Input: ")
        all_fonts = Figlet().getFonts()
        f=Figlet(font= random.choice(all_fonts))
        print(f.renderText(a))
    elif len(sys.argv)==3 and (sys.argv[1]=="-f"or sys.argv[1]=="--font"):
        a=input("Input: ")
        f=Figlet(font=sys.argv[2])
        print(f.renderText(a))
    else:
        sys.exit("Invalid usage")
except FontNotFound:
    sys.exit("Invalid usage")