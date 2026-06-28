from tkinter import *

window=Tk()
window.minsize(400,300)
window.title("Weight Indicators")
window.minsize(400,300)

def validate_floats(value):
    if value == "":

        return True
    try:
        float(value)
        return True
    except ValueError:
        print("Please enter a number")
        return False

vcmd = (window.register(validate_floats), "%P")


my_label=Label(window,text="Enter your weight (kq)",font=('Arial',20,'bold'))
my_label.configure(bg='black',fg='white')
my_label.pack()


my_entry=Entry(width=20,validate="key",validatecommand=vcmd)
my_entry.pack()

my_label2=Label(window,text="Enter your height (sm)",font=('Arial',20,'bold'))
my_label2.configure(bg='black',fg='white')
my_label2.pack()

my_entry2=Entry(width=20, validate="key",validatecommand=vcmd)
my_entry2.pack()

def weight_indicator():
    weight=float(my_entry.get())
    height=float(my_entry2.get())/100
    bmi=float(weight)/(float(height)**2)
    if bmi<18.5:
        message="You are underweight\nHealth risk:minimal"
    elif 18.5 <= bmi <= 24.9:
        message="You are normal\nHealth risk:minimal"
    elif 25 <= bmi <= 29.9:
        message="overweight\nHealth risk: increased"
    elif 30 <= bmi <= 34.9:
        message="obese\nHealth risk: high"
    elif 35 <= bmi <= 39.9:
        message="Several obese\nHealth risk: very high"
    else:
        message="You are morbidly obese\nHealth risk: Extremely high"
    my_result_label.config(text=f"BMI = {bmi:.2f}\n{message}")

my_button=Button(text='calculate',font=('Arial',15),command=weight_indicator)
my_button.pack()


my_result_label=Label(window,text="",font=('Arial',20,'bold'))
my_result_label.pack()


window.mainloop()