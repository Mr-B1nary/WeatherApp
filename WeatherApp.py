import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime
import json



class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App")
        self.root.geometry("600x700")
        self.root.configure(bg='#1a1a2e')
        self.root.resizable(False, False)
        
        self.setup_ui()
    
    def setup_ui(self):

        title = tk.Label(
            self.root, 
            text="Weather App", 
            font=('Tahoma', 24, 'bold'),
            bg='#1a1a2e',
            fg='white'
        )
        title.pack(pady=20)
        

        search_frame = tk.Frame(self.root, bg='#1a1a2e')
        search_frame.pack(pady=20)
        
        tk.Label(
            search_frame, 
            text="City name:", 
            font=('Tahoma', 12),
            bg='#1a1a2e',
            fg='white'
        ).pack(side=tk.LEFT, padx=10)
        
        self.city_entry = tk.Entry(
            search_frame,
            font=('Tahoma', 14),
            width=20,
            bg='#16213e',
            fg='white',
            insertbackground='white'
        )
        self.city_entry.pack(side=tk.LEFT, padx=10)
        self.city_entry.bind('<Return>', lambda e: self.get_weather())
        
        self.search_btn = tk.Button(
            search_frame,
            text="Search 🔍",
            font=('Tahoma', 12),
            bg='#e94560',
            fg='white',
            activebackground='#ff6b6b',
            command=self.get_weather
        )
        self.search_btn.pack(side=tk.RIGHT)
        

        self.info_frame = tk.Frame(self.root, bg='#16213e', relief=tk.RAISED, bd=2)
        self.info_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        

        self.city_label = tk.Label(
            self.info_frame,
            text="",
            font=('Tahoma', 20, 'bold'),
            bg='#16213e',
            fg='#e94560'
        )
        self.city_label.pack(pady=20)
        
        self.temp_label = tk.Label(
            self.info_frame,
            text="",
            font=('Tahoma', 48, 'bold'),
            bg='#16213e',
            fg='white'
        )
        self.temp_label.pack(pady=10)
        
        self.condition_label = tk.Label(
            self.info_frame,
            text="",
            font=('Tahoma', 16),
            bg='#16213e',
            fg='#a0a0a0'
        )
        self.condition_label.pack(pady=10)
        
        self.humidity_label = tk.Label(
            self.info_frame,
            text="",
            font=('Tahoma', 12),
            bg='#16213e',
            fg='white'
        )
        self.humidity_label.pack(pady=5)
        
        self.wind_label = tk.Label(
            self.info_frame,
            text="",
            font=('Tahoma', 12),
            bg='#16213e',
            fg='white'
        )
        self.wind_label.pack(pady=5)
        
        self.time_label = tk.Label(
            self.info_frame,
            text="",
            font=('Tahoma', 10),
            bg='#16213e',
            fg='#666'
        )
        self.time_label.pack(pady=20)
    
    def get_weather(self):
      
        city = self.city_entry.get().strip()
        
        if not city:
            messagebox.showwarning("ERROR", "please enter your city name")
            return
        
        try:

            url = f"https://wttr.in/{city}?format=j1"
            response = requests.get(url, timeout=100)
            
            if response.status_code == 200:
                data = response.json()
                self.display_weather(data, city)
            else:
                messagebox.showerror("ERROR","your city not found!")
                
        except requests.ConnectionError:
            messagebox.showerror("ERROR", "Connection error!")
        except Exception as e:
            messagebox.showerror("ERROR", f"ERROR: {str(e)}")
    
    def display_weather(self, data, city):

        try:
            current = data['current_condition'][0]
            
            temp = current['temp_C']
            condition = current['weatherDesc'][0]['value']
            humidity = current['humidity']
            wind = current['windspeedKmph']
            

            self.city_label.config(text=f"🏙️ {city}")
            self.temp_label.config(text=f"{temp}°C")
            self.condition_label.config(text=condition)
            self.humidity_label.config(text=f"💧 humidity: {humidity}%")
            self.wind_label.config(text=f"🌬️ wind: {wind} Kilometers per hour")
            self.time_label.config(text=f"Lsat update: {datetime.now().strftime('%H:%M:%S')}")
            

            if int(temp) < 10:
                self.temp_label.config(fg='#4ecdc4')
            elif int(temp) > 30:
                self.temp_label.config(fg='#ff6b6b')
            else:
                self.temp_label.config(fg='#ffe66d')
                
        except Exception as e:
            messagebox.showerror("ERROR", "Error processing information")

def main():
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

if __name__ == "__main__":

    main()
