import json

import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import os

# ==========================================
# 1. COLORS
# ==========================================

BG = "#EEF0F7"
WHITE = "#FAFAFC"
NAVY = "#10234D"
TEXT = "#10213D"
BLUE = "#C8D8EF"
LIGHT_BLUE = "#EDF2F9"
BORDER = "#C7D7ED"
GRAY = "#52637D"

# ==========================================
# 2. WINDOW SETTINGS
# ==========================================

ctk.set_appearance_mode("light")

root = ctk.CTk()
root.title("Forsati - Profile & Documents")
root.geometry("1550x900")
root.minsize(1100, 750)
root.configure(fg_color=BG)

# ==========================================
# 3. GRADIENT BACKGROUND
# ==========================================

gradient_canvas = tk.Canvas(
    root,
    highlightthickness=0,
    bd=0
)

gradient_canvas.place(
    x=0,
    y=0,
    relwidth=1,
    relheight=1
)


def draw_gradient(event=None):

    gradient_canvas.delete("gradient")

    width = gradient_canvas.winfo_width()
    height = gradient_canvas.winfo_height()

    if width <= 1 or height <= 1:
        return

    pink = (232, 211, 230)
    blue = (229, 239, 250)
    bottom = (243, 246, 250)

    columns = 50
    rows = 35

    for i in range(columns):

        x_ratio = i / (columns - 1)

        for j in range(rows):

            y_ratio = j / (rows - 1)

            color = []

            for k in range(3):

                top_color = (
                    pink[k] * (1 - x_ratio)
                    + blue[k] * x_ratio
                )

                final_color = (
                    top_color * (1 - y_ratio * 0.65)
                    + bottom[k] * (y_ratio * 0.65)
                )

                color.append(int(final_color))

            hex_color = "#{:02x}{:02x}{:02x}".format(
                *color
            )

            x1 = i * width / columns
            y1 = j * height / rows
            x2 = (i + 1) * width / columns + 1
            y2 = (j + 1) * height / rows + 1

            gradient_canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=hex_color,
                outline=hex_color,
                tags="gradient"
            )


gradient_canvas.bind("<Configure>", draw_gradient)

# ==========================================
# 4. NAVIGATION BAR
# ==========================================

nav = ctk.CTkFrame(
    root,
    height=70,
    fg_color=WHITE,
    corner_radius=0
)

nav.pack(fill="x")
nav.pack_propagate(False)

nav.grid_columnconfigure(1, weight=1)

logo = ctk.CTkLabel(
    nav,
    text="🎓  Forsati",
    font=("Arial", 21, "bold"),
    text_color=NAVY
)

logo.grid(
    row=0,
    column=0,
    padx=(35, 10),
    pady=15
)

subtitle_logo = ctk.CTkLabel(
    nav,
    text="Scholarship Decision Support",
    font=("Arial", 11, "bold"),
    text_color=GRAY
)

subtitle_logo.grid(
    row=0,
    column=1,
    sticky="w"
)

menu = ctk.CTkFrame(
    nav,
    fg_color=LIGHT_BLUE,
    corner_radius=12
)

menu.grid(
    row=0,
    column=2,
    padx=15,
    pady=12
)

for item in [
    "Matching Hub",
    "Donor Portal",
    "Reports & Matrix",
    "Profile & Docs"
]:

    selected = item == "Profile & Docs"

    btn = ctk.CTkButton(
        menu,
        text=item,
        width=120,
        height=38,
        fg_color=NAVY if selected else "transparent",
        text_color="white" if selected else TEXT,
        hover_color="#D8E1F0",
        corner_radius=9,
        font=("Arial", 12, "bold")
    )

    btn.pack(
        side="left",
        padx=3,
        pady=4
    )

profile = ctk.CTkLabel(
    nav,
    text="●  Sara Ahmed Mahmoud\n     Student • Computer Science",
    font=("Arial", 11, "bold"),
    text_color=TEXT
)

profile.grid(
    row=0,
    column=3,
    padx=15
)

switch = ctk.CTkButton(
    nav,
    text="⚙ Switch Role",
    width=115,
    height=38,
    fg_color=WHITE,
    border_width=1,
    border_color=BORDER,
    text_color=NAVY
)

switch.grid(
    row=0,
    column=4,
    padx=5
)

logout = ctk.CTkButton(
    nav,
    text="Sign Out",
    width=95,
    height=38,
    fg_color=LIGHT_BLUE,
    text_color=NAVY,
    hover_color=BORDER
)

logout.grid(
    row=0,
    column=5,
    padx=(5, 30)
)

# ==========================================
# 5. MAIN CONTENT
# ==========================================

content = ctk.CTkFrame(
    root,
    fg_color="transparent"
)

content.pack(
    fill="both",
    expand=True,
    padx=55,
    pady=30
)

# ==========================================
# 6. PAGE TITLE
# ==========================================

heading = ctk.CTkLabel(
    content,
    text="Profile & Documents",
    font=("Arial", 27, "bold"),
    text_color=TEXT
)

heading.pack(anchor="w")

description = ctk.CTkLabel(
    content,
    text="Update your academic credentials, target major, and financial need to refresh scholarship matches.",
    font=("Arial", 14),
    text_color=GRAY
)

description.pack(
    anchor="w",
    pady=(5, 22)
)

line = ctk.CTkFrame(
    content,
    height=1,
    fg_color=BORDER
)

line.pack(
    fill="x",
    pady=(0, 25)
)

# ==========================================
# 7. TWO MAIN CARDS
# ==========================================

cards = ctk.CTkFrame(
    content,
    fg_color="transparent"
)

cards.pack(fill="x")

cards.grid_columnconfigure(0, weight=3)
cards.grid_columnconfigure(1, weight=2)

# ==========================================
# 8. ACADEMIC CARD
# ==========================================

academic = ctk.CTkFrame(
    cards,
    fg_color=WHITE,
    corner_radius=18,
    border_width=1,
    border_color=BORDER
)

academic.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 18)
)

academic.grid_columnconfigure(0, weight=1)
academic.grid_columnconfigure(1, weight=1)

academic_title = ctk.CTkLabel(
    academic,
    text="Academic & Eligibility Criteria",
    font=("Arial", 16, "bold"),
    text_color=TEXT
)

academic_title.grid(
    row=0,
    column=0,
    columnspan=2,
    sticky="w",
    padx=26,
    pady=(25, 20)
)

# ==========================================
# 9. FULL NAME
# ==========================================

name_label = ctk.CTkLabel(
    academic,
    text="Full Name",
    font=("Arial", 13, "bold"),
    text_color=TEXT
)

name_label.grid(
    row=1,
    column=0,
    sticky="w",
    padx=26
)

name_entry = ctk.CTkEntry(
    academic,
    height=39,
    corner_radius=13,
    fg_color=LIGHT_BLUE,
    border_color=BORDER,
    text_color=TEXT,
    font=("Arial", 13)
)

name_entry.grid(
    row=2,
    column=0,
    sticky="ew",
    padx=26,
    pady=(7, 15)
)

name_entry.insert(0, "Sara Ahmed Mahmoud")

# ==========================================
# 10. TARGET MAJOR
# ==========================================

major_label = ctk.CTkLabel(
    academic,
    text="Target Major",
    font=("Arial", 13, "bold"),
    text_color=TEXT
)

major_label.grid(
    row=1,
    column=1,
    sticky="w",
    padx=10
)

major = ctk.CTkComboBox(
    academic,
    values=[
        "Computer Science & AI",
        "Engineering",
        "Medicine",
        "Business",
        "Information Technology"
    ],
    height=39,
    corner_radius=13,
    fg_color=LIGHT_BLUE,
    border_color=BORDER,
    button_color=LIGHT_BLUE,
    text_color=TEXT,
    dropdown_fg_color=WHITE,
    font=("Arial", 13)
)

major.grid(
    row=2,
    column=1,
    sticky="ew",
    padx=(10, 26),
    pady=(7, 15)
)

major.set("Computer Science & AI")

# ==========================================
# 11. GPA SLIDER
# ==========================================

gpa_row = ctk.CTkFrame(
    academic,
    fg_color="transparent"
)

gpa_row.grid(
    row=3,
    column=0,
    sticky="ew",
    padx=26,
    pady=(5, 0)
)

gpa_row.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    gpa_row,
    text="Cumulative GPA",
    font=("Arial", 13, "bold"),
    text_color=TEXT
).grid(
    row=0,
    column=0,
    sticky="w"
)

gpa_value = ctk.CTkLabel(
    gpa_row,
    text="3.55 / 4.0",
    font=("Arial", 13, "bold"),
    text_color=TEXT
)

gpa_value.grid(
    row=0,
    column=1,
    sticky="e"
)


def update_gpa(value):

    number = float(value)

    gpa_value.configure(
        text=f"{number:.2f} / 4.0"
    )


gpa_slider = ctk.CTkSlider(
    academic,
    from_=0,
    to=4,
    number_of_steps=400,
    height=16,
    progress_color=NAVY,
    button_color=NAVY,
    button_hover_color="#344E85",
    fg_color=BORDER,
    command=update_gpa
)

gpa_slider.grid(
    row=4,
    column=0,
    sticky="ew",
    padx=26,
    pady=(10, 20)
)

gpa_slider.set(3.55)
update_gpa(3.55)

# ==========================================
# 12. IELTS SLIDER
# ==========================================

ielts_row = ctk.CTkFrame(
    academic,
    fg_color="transparent"
)

ielts_row.grid(
    row=3,
    column=1,
    sticky="ew",
    padx=(10, 26),
    pady=(5, 0)
)

ielts_row.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    ielts_row,
    text="English Score (IELTS)",
    font=("Arial", 13, "bold"),
    text_color=TEXT
).grid(
    row=0,
    column=0,
    sticky="w"
)

ielts_value = ctk.CTkLabel(
    ielts_row,
    text="7.0 (TOEFL ~95)",
    font=("Arial", 13, "bold"),
    text_color=TEXT
)

ielts_value.grid(
    row=0,
    column=1,
    sticky="e"
)


def update_ielts(value):

    number = float(value)

    ielts_value.configure(
        text=f"{number:.1f}"
    )


ielts_slider = ctk.CTkSlider(
    academic,
    from_=0,
    to=9,
    number_of_steps=90,
    height=16,
    progress_color=NAVY,
    button_color=NAVY,
    button_hover_color="#344E85",
    fg_color=BORDER,
    command=update_ielts
)

ielts_slider.grid(
    row=4,
    column=1,
    sticky="ew",
    padx=(10, 26),
    pady=(10, 20)
)

ielts_slider.set(7)
update_ielts(7)

# ==========================================
# 13. VOLUNTEERING SLIDER
# ==========================================

volunteer_row = ctk.CTkFrame(
    academic,
    fg_color="transparent"
)

volunteer_row.grid(
    row=5,
    column=0,
    sticky="ew",
    padx=26
)

volunteer_row.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    volunteer_row,
    text="Community & Volunteering",
    font=("Arial", 13, "bold"),
    text_color=TEXT
).grid(
    row=0,
    column=0,
    sticky="w"
)

volunteer_value = ctk.CTkLabel(
    volunteer_row,
    text="85 hrs",
    font=("Arial", 13, "bold"),
    text_color=TEXT
)

volunteer_value.grid(
    row=0,
    column=1,
    sticky="e"
)


def update_volunteer(value):

    volunteer_value.configure(
        text=f"{int(float(value))} hrs"
    )


volunteer_slider = ctk.CTkSlider(
    academic,
    from_=0,
    to=200,
    number_of_steps=200,
    height=16,
    progress_color=NAVY,
    button_color=NAVY,
    fg_color=BORDER,
    command=update_volunteer
)

volunteer_slider.grid(
    row=6,
    column=0,
    sticky="ew",
    padx=26,
    pady=(10, 20)
)

volunteer_slider.set(85)
update_volunteer(85)

# ==========================================
# 14. FINANCIAL NEED
# ==========================================

ctk.CTkLabel(
    academic,
    text="Financial Need Level",
    font=("Arial", 13, "bold"),
    text_color=TEXT
).grid(
    row=5,
    column=1,
    sticky="w",
    padx=(10, 26)
)

financial = ctk.CTkSegmentedButton(
    academic,
    values=["High", "Medium", "Self-Funded"],
    selected_color=NAVY,
    selected_hover_color="#263E72",
    unselected_color=LIGHT_BLUE,
    unselected_hover_color=BORDER,
    text_color=TEXT,
    height=39,
    corner_radius=12
)

financial.grid(
    row=6,
    column=1,
    sticky="ew",
    padx=(10, 26),
    pady=(10, 20)
)

financial.set("High")

# ==========================================
# 15. RESET FUNCTION
# ==========================================

def reset_values():

    name_entry.delete(0, "end")

    major.set("Computer Science & AI")

    gpa_slider.set(3.55)
    update_gpa(3.55)

    ielts_slider.set(7)
    update_ielts(7)

    volunteer_slider.set(85)
    update_volunteer(85)

    financial.set("High")


# ==========================================
# 16. SAVE FUNCTION
# ==========================================

def save_data():

    data = {
        "name": name_entry.get(),
        "major": major.get(),
        "gpa": gpa_slider.get(),
        "ielts": ielts_slider.get(),
        "volunteering": volunteer_slider.get(),
        "financial_need": financial.get()
    }

    if not data["name"].strip():

        messagebox.showerror(
            "Error",
            "Please enter your full name"
        )
        return

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "profile_data.json"
    )

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)

    messagebox.showinfo(
        "Success",
        "Profile saved successfully!"
    )


# ==========================================
# 17. BUTTONS
# ==========================================

buttons = ctk.CTkFrame(
    academic,
    fg_color="transparent"
)

buttons.grid(
    row=7,
    column=0,
    columnspan=2,
    sticky="ew",
    padx=26,
    pady=(12, 25)
)

reset_btn = ctk.CTkButton(
    buttons,
    text="Reset Default Values",
    width=170,
    height=38,
    fg_color="transparent",
    hover_color=LIGHT_BLUE,
    text_color=NAVY,
    font=("Arial", 13),
    command=reset_values
)

reset_btn.pack(side="left")

save_btn = ctk.CTkButton(
    buttons,
    text="Save & Return to Hub",
    width=180,
    height=38,
    corner_radius=12,
    fg_color=NAVY,
    hover_color="#263E72",
    text_color="white",
    font=("Arial", 13, "bold"),
    command=save_data
)

save_btn.pack(side="right")

# ==========================================
# 18. DOCUMENTS CARD
# ==========================================

documents = ctk.CTkFrame(
    cards,
    fg_color=WHITE,
    corner_radius=18,
    border_width=1,
    border_color=BORDER
)

documents.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(18, 0)
)

doc_title = ctk.CTkLabel(
    documents,
    text="Supporting Documents",
    font=("Arial", 16, "bold"),
    text_color=TEXT
)

doc_title.pack(
    anchor="w",
    padx=25,
    pady=(25, 20)
)

# ==========================================
# 19. UPLOAD AREA
# ==========================================

upload_area = ctk.CTkFrame(
    documents,
    height=110,
    fg_color=LIGHT_BLUE,
    border_width=1,
    border_color="#91AED6",
    corner_radius=14
)

upload_area.pack(
    fill="x",
    padx=25,
    pady=(0, 18)
)

upload_area.pack_propagate(False)

upload_text = ctk.CTkLabel(
    upload_area,
    text="☁\nUpload certificate or transcript\nPDF or image file",
    font=("Arial", 13, "bold"),
    text_color=NAVY,
    justify="center"
)

upload_text.pack(expand=True)

# ==========================================
# 20. DOCUMENT LIST
# ==========================================

document_list = ctk.CTkFrame(
    documents,
    fg_color="transparent"
)

document_list.pack(
    fill="both",
    expand=True,
    padx=25
)


def add_document(name, status="Uploaded"):

    row = ctk.CTkFrame(
        document_list,
        height=44,
        fg_color=LIGHT_BLUE,
        corner_radius=12,
        border_width=1,
        border_color=BORDER
    )

    row.pack(
        fill="x",
        pady=5
    )

    row.pack_propagate(False)

    ctk.CTkLabel(
        row,
        text=name,
        font=("Arial", 12, "bold"),
        text_color=TEXT
    ).pack(
        side="left",
        padx=12
    )

    ctk.CTkLabel(
        row,
        text=status,
        font=("Arial", 11, "bold"),
        text_color=NAVY
    ).pack(
        side="right",
        padx=12
    )


add_document("Official_Transcript.pdf", "Verified")
add_document("IELTS_Report_7.0.pdf", "Valid")
add_document("Volunteering_Log_85h.pdf", "Complete")

# ==========================================
# 21. UPLOAD FUNCTION
# ==========================================

def upload_file():

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("PDF Files", "*.pdf"),
            ("Image Files", "*.png *.jpg *.jpeg")
        ]
    )

    if file_path:

        file_name = os.path.basename(file_path)

        add_document(file_name)


upload_btn = ctk.CTkButton(
    documents,
    text="☁ Upload Certificate or Transcript",
    height=45,
    fg_color=NAVY,
    hover_color="#263E72",
    command=upload_file
)

upload_btn.pack(
    fill="x",
    padx=25,
    pady=20
)

# ==========================================
# 22. RUN APPLICATION
# ==========================================

root.mainloop()