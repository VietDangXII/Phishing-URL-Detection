import tkinter as tk
from tkinter import messagebox
import numpy as np
import warnings
import pickle
from feature import FeatureExtraction

warnings.filterwarnings('ignore')

# Load trained model
file = open("pickle\log-model.pkl", "rb")
log = pickle.load(file)
file.close()

def check_url():
    url_to_check = url_entry.get()
    obj = FeatureExtraction(url_to_check)
    x = np.array(obj.getFeaturesList()).reshape(1, 30)
    y_pred = log.predict(x)[0]
    
    if y_pred == 1:
        messagebox.showinfo("Result", "URL is Safe")
        result_label.config(text="URL is Safe", fg="green")
    else:
        messagebox.showwarning("Result", "URL is Phishing")
        result_label.config(text="URL is Phishing", fg="red")

# Create Tkinter window
window = tk.Tk()
window.title("URL Checker")

# Create input entry and button
url_label = tk.Label(window, text="Enter URL: ")
url_label.grid(row=0, column=0, padx=5, pady=5)

url_entry = tk.Entry(window, width=40)
url_entry.grid(row=0, column=1, padx=5, pady=5)

check_button = tk.Button(window, text="Check URL", command=check_url)
check_button.grid(row=1, column=0, columnspan=2, padx=5, pady=5)

# Label to display result
result_label = tk.Label(window, text="", fg="black")
result_label.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

window.mainloop()
