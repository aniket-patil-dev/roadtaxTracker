#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import platform
from app.gui.colors import Colors
from app.gui.view_autocomplete import Combobox_Autocomplete
from app.gui.view_multi_listbox import Multicolumn_Listbox
from app.controller import (add_new, update_checks, delete_item, sort_all, show_within, sort_show_vehicle)
import ctypes
from pathlib import Path

from app.models.model import Vehicle

BASE_PATH = Path(__file__).resolve().parents[3]
# print(BASE_PATH)
buttons_dir = BASE_PATH / "assets" / "buttons"

# print(delete_img)

bg_colour = Colors.get_background_color()
btn_colour = Colors.get_button_color()
bg_alt = Colors.get_alternative_background_color()

root = tk.Tk()
root.title("RoadTax Renewal Tracker")
root.configure(background=bg_colour)
# To make the application non-resizable and to grey out the maximize button
root.resizable(False, False)

# Makes the application have a cleaner look, less blurriness with scaling.
if platform.system() == "Windows":
    ctypes.windll.shcore.SetProcessDpiAwareness(1)

vehicle = ""
expiry = ""
informed = tk.BooleanVar()
inspected = tk.BooleanVar()
renewed = tk.BooleanVar()


def on_select(data):
    # to implement multiple selection
    global vehicle
    global expiry
    global new_vehicle_license
    global new_vehicle_expiry
    new_vehicle_expiry.delete(0, tk.END)
    new_vehicle_expiry.insert(tk.END, data[2])
    new_vehicle_license.set_value(data[1])
    vehicle = data[1]
    expiry = data[2]
    informed.set(data[3])
    inspected.set(data[4])
    renewed.set(data[5])

    return vehicle, informed, inspected, renewed


title_frame = tk.Frame(root)
title_frame.configure(background=bg_colour)
title_frame.grid(row=0, column=0)

edit_frame_title = tk.Label(root, text="Manage Entries", background=bg_colour, pady=5)

edit_frame = tk.LabelFrame(root, text="Manage Entries", borderwidth=1,
                           labelanchor='n', labelwidget=edit_frame_title, font=("Myriad Pro Bold", 10))
edit_frame.configure(background=bg_colour)
edit_frame.grid(row=2, column=0, padx=40, pady=25)


roadtax_tab = ttk.Notebook(root)

body_frame = tk.Frame(roadtax_tab)
body_frame.configure(background=bg_colour)
body_frame.grid()

roadtax_tab.add(body_frame, text="Roadtax")
roadtax_tab.enable_traversal()
roadtax_tab.grid(row=1, column=0, sticky=tk.S)

title = tk.Label(title_frame, font=("Courier", 28),
                 text="Road-Tax Renewal Tracker", bg=bg_colour)

label = tk.Label(body_frame, text="day(s)", bg=bg_colour)

column_header = ["Vehicle ID", "Vehicle Number", "Expiry Date", "Informed", "Inspected", "Renewed"]

mc = Multicolumn_Listbox(body_frame,
                         column_header,
                         command=on_select,
                         stripped_rows=("white", bg_colour),
                         select_mode="extended",  # browse
                         cell_anchor="center", height=20)

scrollbar = tk.Scrollbar(body_frame)
scrollbar.config(command=mc.interior.yview, activebackground=btn_colour)
scrollbar.grid(row=1, column=7, sticky=tk.N+tk.S)

mc.interior.config(yscrollcommand=scrollbar.set)
mc.interior.grid(row=1, column=0, columnspan=6, sticky=tk.N+tk.S+tk.E+tk.W)

entry = tk.Entry(body_frame)
entry.insert(0, "30")
entry.focus_set()

mc.table_data = show_within(entry.get(), "")

chkbox1 = tk.Checkbutton(body_frame,
                         text="Informed",
                         variable=informed,
                         bg=bg_colour)
chkbox2 = tk.Checkbutton(body_frame,
                         text="Inspected",
                         variable=inspected,
                         bg=bg_colour)
chkbox3 = tk.Checkbutton(body_frame,
                         text="Renewed",
                         variable=renewed,
                         bg=bg_colour)


def callback():
    """
    update database with boolean values.
    currently partially managed by model.py
    """
    update = None

    try:
        updated_vehicle = []
        for val in mc.selected_rows:
            update = update_checks(val[0], val[1], val[2], val[3], val[4])
            updated_vehicle.append(update)

        if update is not None:
            messagebox.showinfo(
                "Update", f"Some data has been updated : {updated_vehicle}")
            mc.table_data = show_within(entry.get())
    except ValueError:
        messagebox.showerror(
            "Invalid input", "The value you entered in incorrect. It must be a number")
        update.config(state=tk.NORMAL)
        pass


def refresh(event):
    """
    Dynamically update table as user type in the query
        :param event:
            KeyRelease event binded to Entry widget
    """
    mc.table_data = show_within(entry.get())


add_veh_label = tk.Label(edit_frame, text='Vehicle' + '\n' + 'number', bg=bg_colour)
sorted_list = list(sort_show_vehicle())
new_vehicle_license = Combobox_Autocomplete(edit_frame, list_of_items=sorted_list)
add_exp_label = tk.Label(edit_frame, text='Expiry Date' + '\n' + '(dd/mm/yyyy)', bg=bg_colour)
new_vehicle_expiry = tk.Entry(edit_frame)


def delete_button_func():
    """
    delete item from database
    """

    result = None
    delete_vehicle = []
    for val in mc.selected_rows:
        result = delete_item(val[0])
        delete_vehicle.append(result)

    if result is not None:
        tk.messagebox.showinfo(
            "Deleted item", f"An item has been successfully deleted : {delete_vehicle}")
        mc.table_data = show_within(entry.get())



delete_button = tk.Button(edit_frame,
                          command=delete_button_func,
                          text="Delete",
                          background=btn_colour,
                          disabledforeground="DeepSkyBlue4", borderwidth=0, highlightbackground=bg_alt)
# make sure to add "/" not "\"
delete_img = tk.PhotoImage(file=str(buttons_dir / "button_delete.gif"))
delete_button.config(image=delete_img)


def quit_edit():
    '''
    Used to add new vehicle or update an existing record
    '''
    new_vehicle_license1 = add_new(
        vehicle_no = new_vehicle_license.get(), expiry_date = new_vehicle_expiry.get())
    if type(new_vehicle_license1) == Vehicle:
        tk.messagebox.showinfo("Adding new vehicle", new_vehicle_license1.vehicle_no)
        #mc.table_data = show_within(entry.get())

    refresh_table()

# column_header = ["Vehicle ID", "Vehicle Number", "Expiry Date", "Informed", "Inspected", "Renewed"]


def refresh_table():
    new_data = sort_all()
    # tree = ttk.Treeview(root, columns=column_header)
    # tree.heading("Vehicle ID", text="Vehicle ID")
    # tree.heading("Vehicle Number", text="Vehicle Number")
    # tree.heading("Expiry Date", text="Expiry Date")
    # tree.heading("Informed", text="Informed")
    # tree.heading("Inspected", text="Inspected")
    # tree.heading("Renewed", text="Renewed")
    # tree.pack()


    # mc.table_data(new_data)
    mc.table_data = show_within(entry.get(), "")

add_button = tk.Button(edit_frame,
                       command=quit_edit,
                       text="Add / Edit",
                       background=btn_colour,
                       disabledforeground="DeepSkyBlue4", borderwidth=0, highlightbackground=bg_alt)
add_img = tk.PhotoImage(file=str(buttons_dir / "button_add-edit.gif"))
add_button.config(image=add_img)

update = tk.Button(body_frame,
                   text="Update!",
                   background=btn_colour,
                   command=callback, disabledforeground="DeepSkyBlue4", borderwidth=0, highlightbackground=bg_colour)
update_img = tk.PhotoImage(file=str(buttons_dir / "button_update.gif"))
update.config(image=update_img)


entry.bind("<KeyRelease>", refresh)

title.grid(row=0, column=0, columnspan=6, padx=20, pady=20)

entry.grid(row=0, column=0, pady=10, padx=10, sticky=tk.E)
label.grid(row=0, column=1, pady=10, padx=10, sticky=tk.W)
chkbox1.grid(row=0, column=2, pady=10, padx=10, sticky=tk.W+tk.E)
chkbox2.grid(row=0, column=3, pady=10, padx=10, sticky=tk.W+tk.E)
chkbox3.grid(row=0, column=4, pady=10, padx=10, sticky=tk.W+tk.E)
update.grid(row=0, column=5, pady=10, padx=10)


add_veh_label.grid(row=2, column=1, pady=5, padx=3)
new_vehicle_license.grid(row=2, column=2, pady=5, padx=5)
add_exp_label.grid(row=2, column=3, pady=5, padx=3)
new_vehicle_expiry.grid(row=2, column=4, pady=5, padx=5)
delete_button.grid(row=3, column=5, pady=0, padx=5)
add_button.grid(row=2, column=5, pady=0, padx=5, sticky=tk.E)

"""Configure window to launch in the middle of the screen"""
root.update_idletasks()
h = root.winfo_reqheight()  # width for the Tk root
w = root.winfo_reqwidth()  # height for the Tk root

# get screen width and height
ws = root.winfo_screenwidth()  # width of the screen
hs = root.winfo_screenheight()  # height of the screen

# print(w, h, ws, hs)

# calculate x and y coordinates for the Tk root window
x = (ws/2) - (w/2)
y = (hs/2) - (h/2)

# set the dimensions of the screen
# and where it is placed
root.geometry('%dx%d+%d+%d' % (w, h, x, y))

def get_root():
    return root

def run():
    debug_root = get_root()
    debug_root.mainloop()

# if __name__=="__main__":
#    debug_root = get_root()
#    root.mainloop()
