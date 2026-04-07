import colorama
from colorama import Fore, Style
from textblob import TextBlob
colorama.init()
print(f"{Fore.CYAN} 👋🎉 Welcome tp Sentient Spy! 🕵️{Style.RESET_ALL} ")

user_name = input(f"{Fore.MAGENTA} Please enter your name: {Style.RESET_ALL}").strip()
if not user_name :

    user_name = "Mystery Agent" 
conversation_history = []

print(f"\n{Fore.CYAN} Hello Agent {user_name}!")
print(f"Type a Sentence and I will anaylse your sentences with your TextBlob and show you the sentient. 🔎 ")
print(f"Type {Fore.YELLOW} 'reset' {Fore.CYAN}, {Fore.YELLOW} 'history' {Fore.CYAN} ),"
      f"{Fore} 'exit' {Fore.CYAN} to quit .{Style.RESET_ALL}\n")`

while True:
    