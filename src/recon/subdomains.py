import requests

def subdomains(domain):

    words = open(r"C:\Users\marvel\Downloads\wordlist2-1626415171030.txt").read()
    wordlist = words.splitlines()

    for i in range(len(wordlist)):
        sub = f"http://{wordlist[i]}.{domain}"
        try:

            requests.get(sub)
        except:
            pass
        else:
            print(f"connection à {sub} réussie")
    