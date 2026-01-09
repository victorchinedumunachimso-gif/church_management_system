from tkinter import *
from tkinter import ttk, StringVar
import openpyxl
from tkinter import filedialog, messagebox
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from tkinter import simpledialog
import pandas as pd
from tkinter import PhotoImage


window=Tk()
window.title("Church Management System")
window.geometry("1550x800+0+0")
icon = PhotoImage(file="church_icon.png")  # make sure it's PNG
window.iconphoto(True, icon)


# --- EXPORT TO EXCEL ---
def export_to_excel():
    # Ask where to save
    file_path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
    )
    if not file_path:
        return

    # Gather data from Treeview
    data = []
    headers = [window.church_table.heading(col)["text"] for col in window.church_table["columns"]]
    data.append(headers)

    for row_id in window.church_table.get_children():
        row = window.church_table.item(row_id)["values"]
        data.append(row)

    # Save to Excel
    try:
        df = pd.DataFrame(data[1:], columns=data[0])
        df.to_excel(file_path, index=False)
        messagebox.showinfo("Success", f"Data exported successfully to:\n{file_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to export data:\n{str(e)}")

# --- EXPORT TO PDF ---
def export_to_pdf():
    # Ask where to save
    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
    )
    if not file_path:
        return

    # Gather data from Treeview
    data = []
    headers = [window.church_table.heading(col)["text"] for col in window.church_table["columns"]]
    data.append(headers)

    for row_id in window.church_table.get_children():
        row = window.church_table.item(row_id)["values"]
        data.append(row)

    # Create PDF
    try:
        pdf = SimpleDocTemplate(file_path, pagesize=A4)
        table = Table(data)
        style = TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.green),
            ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
            ('ALIGN',(0,0),(-1,-1),'CENTER'),
            ('GRID',(0,0),(-1,-1),1,colors.black),
        ])
        table.setStyle(style)
        pdf.build([table])
        messagebox.showinfo("Success", f"Data exported successfully to:\n{file_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to export PDF:\n{str(e)}")


# ---------- GLOBAL THEME ----------
style = ttk.Style()
style.theme_use("clam")

# ---------- APP BACKGROUND ----------
window.configure(bg="#E8F0FE")   # Light blue background

# ---------- FONT DEFAULTS ----------
window.option_add("*Font", "arial")

# ---------- FRAME / LABELFRAME ----------
style.configure("Custom.TLabelframe",
                background="#FFFFFF",
                borderwidth=2,
                relief="solid")

style.configure("Custom.TLabelframe.Label",
                background="#FFFFFF",
                foreground="#1A73E8",
                font=("times new roman", 12,"Semi Bold"))

# ---------- LABEL STYLE ----------
style.configure("Custom.TLabel",
                background="#FFFFFF",
                foreground="#333333")

# ---------- ENTRY ----------
style.configure("TEntry",
                fieldbackground="#FFFFFF",
                padding=4)

# ---------- BUTTON ----------
style.configure("Accent.TButton",
                background="#1A73E8",
                foreground="#FFFFFF",
                padding=6,
                font=("Segoe UI", 11))

style.map("Accent.TButton",
          background=[("active", "#1558B0")])

# ---------- TREEVIEW ----------
style.configure("Treeview",
                background="#FFFFFF",
                foreground="#000000",
                rowheight=28,
                fieldbackground="#FFFFFF")

style.configure("Treeview.Heading",
                background="#1A73E8",
                foreground="#FFFFFF",
                font=("Segoe UI Semibold", 12))

style.map("Treeview.Heading",
          background=[("active", "#1558B0")])


window.style = ttk.Style()
window.style.theme_use("clam")   # try: vista, xpnative, clam, default


def select_member(event):
    selected = window.church_table.focus()
    if not selected:
        return

    data = window.church_table.item(selected, "values")

    comMember.set(data[0])
    txtTitle.delete(0, END)
    txtTitle.insert(0, data[1])

    txtAddress.delete(0, END)
    txtAddress.insert(0, data[2])

    txtDate.delete(0, END)
    txtDate.insert(0, data[4])




        

def export_data():
    choice = simpledialog.askstring(
        "Export",
        "Type EXCEL or PDF"
    )

    if choice is None:
        return

    choice = choice.lower()
    if choice == "excel":
        export_to_excel()
    elif choice == "pdf":
        export_to_pdf()
    else:
        messagebox.showerror("Invalid Choice", "Please type EXCEL or PDF")

    





def update_member():
    selected = window.church_table.focus()
    if not selected:
        messagebox.showerror("Error", "Please select a member to update")
        return

    member_type = comMember.get()
    name = txtTitle.get()
    address = txtAddress.get()
    dob = txtDate.get()
    age = ""  # optional
    mobile = txtMobile.get()

    window.church_table.item(
        selected,
        values=(member_type, name, address, age, dob, mobile)
    )

    messagebox.showinfo("Success", "Member updated successfully")




def add_member():
    member_type = comMember.get()
    full_name = txtTitle.get()
    address = txtAddress.get()
    mobile = txtMobile.get()
    dob = txtDate.get()
    marital_status = comMaritalStatus.get()
    department= comDepartment.get()
    age=txtAge.get()

    # Simple validation
    if not member_type or not full_name:
        from tkinter import messagebox
        messagebox.showerror("Error", "Member Type and First Name are required.")
        return
    
    # Calculate Age from DOB (optional), or you can leave blank or put mobile instead of age
    # For now, I'll leave Age blank or calculate dummy 0
    age = str(age)

    # Insert into the Treeview
    window.church_table.insert("", "end", values=(member_type, full_name, address, age, dob, marital_status, department, mobile))

    # Clear input fields after adding
    comMember.set('')
    txtTitle.delete(0, END)
    txtAddress.delete(0, END)
    txtMobile.delete(0, END)
    txtDate.delete(0, END)
    comMaritalStatus.delete(0, END)
    comDepartment.delete(0, END)
    txtAge.delete(0, END)



def analyze_members():
    total_members = len(window.church_table.get_children())  # total rows in table

    # Count members by type
    member_types = {}
    for row_id in window.church_table.get_children():
        row = window.church_table.item(row_id)['values']
        member_type = row[0]  # first column is Member Type
        if member_type in member_types:
            member_types[member_type] += 1
        else:
            member_types[member_type] = 1

    # Create a summary string
    summary = f"Total Members: {total_members}\n\nMembers by Type:\n"
    for m_type, count in member_types.items():
        summary += f"{m_type}: {count}\n"

    # Show the summary in a popup
    messagebox.showinfo("Member Analysis", summary)





label = Label(window, text="CHURCH MANAGEMENT SYSTEM", bg="powder blue", fg="green", relief=RIDGE, bd=20, font=("arial", 50, "bold"), padx=2, pady=6)
label.pack(side=TOP, fill=X)

frame = Frame(window, bd=12, relief=RIDGE, padx=20, bg="powder blue")
frame.place(x=0, y=130, width=1550, height=900)


DataFrameLeft=LabelFrame(frame, text="Membership Details", bg="powder blue", fg="green", relief=RIDGE, bd=20, font=("Times New Roman", 12, "bold"), padx=2, pady=6 )
DataFrameLeft.place(x=0, y=5, width=900, height=365)


lblMember=Label(DataFrameLeft, text="Member Type", font=("times new roman", 15, "bold"), padx=2, pady=6)
lblMember.grid(row=0, column=0, sticky=W)


comMember=ttk.Combobox(DataFrameLeft, font=("times new roman", 15, "bold"), width=40)
comMember["value"]=("Pastor", "Pastor Mrs", "Deacon", "Deaconess", "Dept Leader", "Dept Asst", "Children's Teacher", "Teenager's Teacher", "Child", "Teenager","Youth", "Adult")
comMember.grid(row=0, column=1)


lblName=Label(DataFrameLeft, text="Full Name", font=("times new roman", 15, "bold"), padx=2, pady=4, bg="powder blue")
lblName.grid(row=1, column=0, sticky=W)
txtTitle=Entry(DataFrameLeft, font=("times new roman", 15, "bold"), width=40)
txtTitle.grid(row=1, column=1)


lblAddress=Label(DataFrameLeft, font=("times new roman",15, "bold"), text="Address", padx=2, pady=6, bg="powder blue")
lblAddress.grid(row=2, column=0,sticky=W)
txtAddress=Entry(DataFrameLeft, font=("times new roman", 13, "bold"), width=40)
txtAddress.grid(row=2, column=1)


lblMobile=Label(DataFrameLeft, font=("times new roman", 15, "bold"), text="Mobile", padx=2, pady=6, bg="powder blue")
lblMobile.grid(row=3, column=0, sticky=W)
txtMobile=Entry(DataFrameLeft, font=("times new roman", 13, "bold"), width=40)
txtMobile.grid(row=3, column=1)

lblAge=Label(DataFrameLeft, font=("times new roman", 15, "bold"), text="Age", padx=2, pady=6, bg="powder blue")
lblAge.grid(row=4, column=0, sticky=W)
txtAge=Entry(DataFrameLeft, font=("times new roman", 13, "bold"), width=40)
txtAge.grid(row=4, column=1)


lblDate=Label(DataFrameLeft, font=("times new roman", 15, "bold"), text="Date of Birth", padx=2, pady=6, bg="powder blue")
lblDate.grid(row=5, column=0, sticky=W)
txtDate=Entry(DataFrameLeft, font=("times new roman", 13, "bold"), width=40)
txtDate.grid(row=5, column=1)


lblMaritalStatus=Label(DataFrameLeft, text="Marital Status", font=("times new roman", 15, "bold"), padx=2, pady=6)
lblMaritalStatus.grid(row=6, column=0, sticky=W)


comMaritalStatus=ttk.Combobox(DataFrameLeft, font=("times new roman", 15, "bold"), width=40)
comMaritalStatus["value"]=("Single","Married", "Divorced", "Widow", "Widower")
comMaritalStatus.grid(row=6, column=1)


lblDepartment=Label(DataFrameLeft, text="Department", font=("times new roman", 15, "bold"), padx=2, pady=6)
lblDepartment.grid(row=7, column=0, sticky=W)


comDepartment=ttk.Combobox(DataFrameLeft, font=("times new roman", 15, "bold"), width=40)
comDepartment["value"]=("Choir", "Ushering", "Sanctuary", "Tech/Media")
comDepartment.grid(row=7, column=1)

DataFrameRight=LabelFrame(frame, text="Book Details", bg="powder blue", fg="green", relief=RIDGE, bd=20, font=("Times New Roman", 12, "bold"), padx=2, pady=6 )
DataFrameRight.place(x=910, y=5, width=540, height=365)


Framebutton = Frame(window, bd=12, relief=RIDGE, padx=20, bg="powder blue")
Framebutton.place(x=0, y=530, width=1530, height=70)




add_button=Button(Framebutton, text="Add", font=("times new roman", 15, "bold"), width=23, bg="blue", fg="white", command=add_member)
add_button.grid(row=0, column=1)


analyze_button = Button(Framebutton, text="Analyze", font=("times new roman", 15, "bold"),
                        width=23, bg="blue", fg="white", command=analyze_members)
analyze_button.grid(row=0, column=2)


updatebutton=Button(Framebutton, text="Import", font=("times new roman", 15, "bold"), width=23, bg="blue", fg="white")
updatebutton.grid(row=0, column=3)


export_button=Button(Framebutton, text="Export", font=("times new roman", 15, "bold"), width=23, bg="blue", fg="white", command=export_data)
export_button.grid(row=0, column=4)

updatebutton=Button(Framebutton, text="Update", font=("times new roman", 15, "bold"), width=23, bg="blue", fg="white")
updatebutton.grid(row=0, column=5)
FrameDetails = Frame(window, bd=12, relief=RIDGE, padx=20, bg="powder blue")
FrameDetails.place(x=0, y=600, width=1530, height=195)


Table_frame=Frame(FrameDetails, bd=6, relief=RIDGE, bg="powder blue")
Table_frame.place(x=6, y=2, width=1460, height=900)


xscroll=ttk.Scrollbar(Table_frame, orient=HORIZONTAL)
yscroll=ttk.Scrollbar(Table_frame, orient=VERTICAL)
window.church_table=ttk.Treeview(Table_frame, column=("Member Type", "Name", "Address", "Age", "Date Of Birth", "Marital Status", "Department", "Mobile"), xscrollcommand=xscroll.set, yscrollcommand=yscroll.set)

xscroll.pack(side=BOTTOM, fill=X)
yscroll.pack(side=RIGHT, fill=Y)

xscroll.config(command=window.church_table.xview)
yscroll.config(command=window.church_table.yview)

window.church_table.heading("Member Type", text="Member Type")
window.church_table.heading("Name", text="Name")
window.church_table.heading("Address", text="Address")
window.church_table.heading("Age", text="Age")
window.church_table.heading("Date Of Birth", text="Date Of Birth")
window.church_table.heading("Department", text="Department")
window.church_table.heading("Marital Status",text="Marital Status")
window.church_table.heading("Mobile",text="Mobile")

window.church_table["show"]="headings"
window.church_table.pack(fill=BOTH, expand=1)

window.church_table.column("Member Type" , width=100)
window.church_table.column("Name" , width=100)
window.church_table.column("Address" , width=100)
window.church_table.column("Age" , width=100)
window.church_table.column("Date Of Birth",width=100)
window.church_table.column("Department",width=100)
window.church_table.column("Marital Status",width=100)






















window.mainloop()
