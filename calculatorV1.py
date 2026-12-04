import tkinter #graphical user interface library
# tutorial https://www.youtube.com/watch?v=28tj-IBfGH4
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

#keep track of rows and columns if want to update with more buttons in future
row_count = len(button_values) #5
column_count = len(button_values[0]) #4

colour_matte_coral = "#DA7558"
colour_bermuda_bay = "#6D9BB8"
colour_atomic = "#314755"
colour_shimmer_and_shine = "#EABF61"
colour_white = "white"
colour_black = "black"
colour_orange = "#FF9500"
colour_dark_grey = "#505050"
colour_light_grey = "#D4D4D2"

#right math symbols matte coral Hex: #DA7558
# AC % Back buttons at top bermuda bay Hex: #6D9BB8
# numbers and other buttons atomic Hex: #314755
#background shimmer and shine Hex: #EABF61
# https://www.schemecolor.com/retro-boardwalk.php

#window setup
window = tkinter.Tk() #create the window
window.title("Calculator") #header label of programme
window.resizable(False, False) #user can't resize window

frame = tkinter.Frame(window)  #frame inside the window!
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=colour_black, foreground=colour_white, anchor="e", width=column_count) #"e" is east, move text to the right

label.grid(row=0, column=0, columnspan=column_count, sticky="we") #display label, where numbers typed in on calculator go

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30), 
                                width=column_count-1, height=1, #measuered in screen units, not pixels, using the tkinter library
                                command=lambda value=value: button_clicked(value)) #lamda function - Use lambda functions when an anonymous function is required for a short period of time.
        if value in top_symbols: #foreground text colour, background button colour
            button.config(foreground=colour_black, background=colour_black)
        elif value in right_symbols:
            button.config(foreground=colour_white, background=colour_orange)
        else:
            button.config(foreground=colour_white, background=colour_orange)
        button.grid(row=row+1, column=column)
        #row+1 so row goes from 0 to 5, not including 5, at row zero is display label. +1 shifts rows down by 1


frame.pack()

#A+B, A-B, A*B, A/B - working buttons with operations
A = "0"
operator = None
B = None

def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None

def remove_zero_decimal(num): #num - float or integer
    if num % 1 == 0:
        num = int(num)
    return str(num) #remove zero decimal and convert to string

def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator #declare variables as global

    if value in right_symbols: #operator symbols and = symbol
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == "×":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif operator == "÷":
                    label["text"] = remove_zero_decimal(numA / numB)

                clear_all() #resets the operators to default 
        elif value in "+-×÷": 
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"

            operator = value 
    elif value in top_symbols: #clearing, positive, negative or % percentage
        if value == "AC":
            clear_all()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)
            
    else: #digits or . (decimal place) or sqroot symbol
        if value == ".": #stops user adding more than one decimal point
            if value not in label["text"]:
                label["text"] += value 
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value #replace 0 e.g. don't return "05", return "5"
            else:
                label["text"] += value #append digit


#centre the window in middle of screen when opening programme
window.update() #update window with the new size dimensions
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width =  window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
##
window.mainloop()
