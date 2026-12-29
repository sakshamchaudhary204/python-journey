def main():
    userinput=input()
    print(convert(userinput))
def convert(a):
    return a.replace(":)","🙂").replace(":(","🙁")
main()
