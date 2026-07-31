import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO

root = tk.Tk()

root.title("Weather App")
root.geometry("600x500")

icon_label = None


def format_response(weather):
    try:
        city = weather['name']
        condition = weather['weather'][0]['description']
        temp = weather['main']['temp']

        final_str = f"City: {city}\n\nCondition: {condition}\n\nTemperature: {temp} °F"

    except:
        final_str = "There was a problem retrieving that information."

    return final_str


def open_image(icon_name):
    global icon_label

    url = f"https://openweathermap.org/img/wn/{icon_name}@2x.png"

    response = requests.get(url)

    img = Image.open(BytesIO(response.content))
    img = img.resize((100, 100), Image.LANCZOS)

    photo = ImageTk.PhotoImage(img)

    if icon_label is None:
        icon_label = tk.Label(frame_two, bg="white")
        icon_label.place(x=320, y=20)

    icon_label.configure(image=photo)
    icon_label.image = photo


def get_weather(city):
    weather_key = "4fcdde1944215582db5a6aca85201d16"

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "appid": weather_key,
        "q": city,
        "units": "imperial"
    }

    response = requests.get(url, params=params)
    weather = response.json()

    if weather.get("cod") != 200:
        result["text"] = "City not found!"
        return

    result["text"] = format_response(weather)

    icon_name = weather["weather"][0]["icon"]
    open_image(icon_name)


# ---------- Background Image ----------
img = Image.open(r"D:\python\weather.png")   # Change this path if needed
img = img.resize((600, 500), Image.LANCZOS)
img_photo = ImageTk.PhotoImage(img)

bg_lbl = tk.Label(root, image=img_photo)
bg_lbl.place(x=0, y=0, width=600, height=500)

# ---------- Heading ----------
heading_title = tk.Label(
    bg_lbl,
    text="Weather Forecast",
    fg="red",
    bg="sky blue",
    font=("Times New Roman", 18, "bold")
)
heading_title.place(x=150, y=18)

# ---------- Search Frame ----------
frame_one = tk.Frame(bg_lbl, bg="#42c2f4", bd=5)
frame_one.place(x=80, y=60, width=450, height=50)

txt_box = tk.Entry(frame_one, font=("Times New Roman", 20), width=18)
txt_box.grid(row=0, column=0)

btn = tk.Button(
    frame_one,
    text="Get Weather",
    fg="green",
    font=("Times New Roman", 14, "bold"),
    command=lambda: get_weather(txt_box.get())
)
btn.grid(row=0, column=1, padx=10)

# ---------- Result Frame ----------
frame_two = tk.Frame(bg_lbl, bg="#42c2f4", bd=5)
frame_two.place(x=80, y=130, width=450, height=300)

result = tk.Label(
    frame_two,
    font=("Times New Roman", 16),
    bg="white",
    justify="left",
    anchor="nw"
)
result.place(relwidth=1, relheight=1)

root.mainloop()