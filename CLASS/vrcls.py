import time

import pandas as pd

from textblob import TextBlob

from colorama import init, Fore, Style

mox=pd.read_csv("imdb_top_1000.csv") #band_list.csv -> headers: band_name, fb_subscribers, mood

xom=input(Fore.LIGHTMAGENTA_EX+"what genre do waant:")

omx=float(input(Fore.CYAN+"what IMDB_Rating do you waant"))

#print(mox["Genre"])

genre_maches=mox[mox["Genre"].str.contains(xom)]

mxo=genre_maches[["Series_Title","Genre","IMDB_Rating"]]
#prints list of all movies in this genre
#iterate this list ->
xmo=[]

for i in mxo["IMDB_Rating"]:
    if i>=omx:
        xmo.append(mxo["Series_Title"])
        xmo.append(mxo["IMDB_Rating"])
        xmo.append(mxo["Genre"])
print(xmo)

