import pandas as pd
import random

data= pd.read_csv("music_data.csv", sep="\t")
print(data.columns)

user_mood= input("Enter your mood(Happy,Sad,Love,Motivated,punjabi,Haryanvi,Bollywood,Vibing,Dance):")

recommended_songs= data[data["mood"].str.lower()==user_mood.lower()]

if recommended_songs.empty:
    print("Sorry! No song found for this mood.")

else:
    print("Recommended song:")
    print("Song:",recommended_songs["song"].values[0])
    print("Artist:",recommended_songs["artist"].values[0])