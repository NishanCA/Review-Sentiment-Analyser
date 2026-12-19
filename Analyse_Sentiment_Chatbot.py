import tkinter as tk
from textblob import TextBlob

def analyse_review():
    review=input_text.get("1.0",tk.END).strip()
    if review:
        blob = TextBlob(review)
        polarity  =blob.sentiment.polarity
        
        if polarity>0.4:
            result = "Positive"
        elif polarity<-0.1:
            result = "Negative"
        else:
            result = "Neutral"
            
        output_label.config(text=("Sentiment " +result), font=("Arial",14,"bold"))
    else:
        output_label.config(text="Please enter a review", font=("Arial",14,"bold"))
        

root = tk.Tk()
root.title("Review Analysis")
root.geometry("400x300")
root.configure(bg="white")

title = tk.Label(root, text = "Enter Customer Review: ", font = ("Arial", 15, "bold"))
title.pack(pady=10)

input_text = tk.Text(root, height = 5, width = 40, font=("Arial",11))
input_text.pack(pady=5)

analyze_btn = tk.Button(root, text="Analyse", command = analyse_review, bg="Green", fg="Black")
analyze_btn.pack(pady=10)

output_label = tk.Label(root, text = "", font= ("Arial", 14), bg= "white")
output_label.pack(pady=10)

root.mainloop()
