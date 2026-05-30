import customtkinter as ctk
from tkinter import Menu, filedialog, messagebox
from PIL import Image
import boto3
from botocore.exceptions import NoCredentialsError, ClientError
import os

# =====================================================
# APP CONFIGURATION
# =====================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("Rudra's Cloud Storage")
root.geometry("1600x900")

# =====================================================
# AWS CONFIGURATION
# =====================================================

try:

    session = boto3.Session()

    s3 = session.client("s3")

    response = s3.list_buckets()

    buckets = response["Buckets"]

    if not buckets:

        messagebox.showerror(
            "Bucket Error",
            "No S3 buckets found."
        )

        root.destroy()

    BUCKET_NAME = buckets[0]["Name"]

except NoCredentialsError:

    messagebox.showerror(
        "AWS Error",
        "AWS CLI credentials not found."
    )

    root.destroy()

except ClientError as e:

    messagebox.showerror(
        "AWS Error",
        str(e)
    )

    root.destroy()

# =====================================================
# FUNCTIONS
# =====================================================

def delete_file():

    try:

        file_name = search_entry.get().strip()

        if not file_name:

            messagebox.showwarning(
                "Input Required",
                "Enter a file name first."
            )

            return

        confirm = messagebox.askyesno(
            "Delete File",
            f"Are you sure you want to delete\n\n{file_name}?"
        )

        if not confirm:
            return

        s3.delete_object(
            Bucket=BUCKET_NAME,
            Key=file_name
        )

        messagebox.showinfo(
            "Deleted",
            f"{file_name} deleted successfully."
        )

        list_files()

    except Exception as e:

        messagebox.showerror(
            "Delete Error",
            str(e)
        )



def upload_file():

    try:

        file_path = filedialog.askopenfilename()

        if not file_path:
            return

        file_name = os.path.basename(file_path)

        s3.upload_file(
            file_path,
            BUCKET_NAME,
            file_name
        )

        messagebox.showinfo(
            "Upload Complete",
            f"{file_name} uploaded successfully."
        )

        list_files()

    except Exception as e:

        messagebox.showerror(
            "Upload Error",
            str(e)
        )


def download_file():

    try:

        file_name = search_entry.get().strip()

        if not file_name:

            messagebox.showwarning(
                "Input Required",
                "Enter a file name first."
            )

            return

        save_path = filedialog.asksaveasfilename(
            initialfile=file_name
        )

        if not save_path:
            return

        s3.download_file(
            BUCKET_NAME,
            file_name,
            save_path
        )

        messagebox.showinfo(
            "Download Complete",
            f"{file_name} downloaded successfully."
        )

    except Exception as e:

        messagebox.showerror(
            "Download Error",
            str(e)
        )


def list_files(search_text=""):

    try:

        file_box.configure(state="normal")

        file_box.delete("1.0", "end")

        file_box.insert(
            "end",
            f"Bucket : {BUCKET_NAME}\n"
        )

        file_box.insert(
            "end",
            "=" * 80 + "\n\n"
        )

        if search_text:

            response = s3.list_objects_v2(
                Bucket=BUCKET_NAME,
                Prefix=search_text
            )

        else:

            response = s3.list_objects_v2(
                Bucket=BUCKET_NAME
            )

        if "Contents" not in response:

            file_box.insert(
                "end",
                "No files found."
            )

            return

        for index, obj in enumerate(
            response["Contents"],
            start=1
        ):

            file_name = obj["Key"]

            file_size = round(
                obj["Size"] / 1024,
                2
            )

            file_box.insert(
                "end",
                f"{index}. {file_name}    ({file_size} KB)\n"
            )

        file_box.configure(state="disabled")

    except Exception as e:

        messagebox.showerror(
            "List Error",
            str(e)
        )


def search_files():

    search_text = search_entry.get().strip()

    list_files(search_text)


def open_manual():

    manual_window = ctk.CTkToplevel(root)

    manual_window.title(
        "User Manual"
    )

    manual_window.geometry(
        "1200x800"
    )

    manual_window.transient(root)

    manual_window.focus()

    manual_window.lift()

    title_label = ctk.CTkLabel(
        manual_window,
        text="Rudra's Cloud Storage - User Manual",
        font=("Arial", 28, "bold")
    )

    title_label.pack(
        pady=(20, 10)
    )

    manual_box = ctk.CTkTextbox(
        manual_window,
        font=("Consolas", 16),
        wrap="word"
    )

    manual_box.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    try:

        with open(
            "User_Manual.txt",
            "r",
            encoding="utf-8"
        ) as file:

            manual_content = file.read()

    except FileNotFoundError:

        manual_content = (
            "User_Manual.txt not found.\n\n"
            "Please place User_Manual.txt "
            "inside the project directory."
        )

    except Exception as e:

        manual_content = (
            f"Error loading manual:\n\n{e}"
        )

    manual_box.insert(
        "1.0",
        manual_content
    )

    manual_box.configure(
        state="disabled"
    )

    # =====================================================
    # LOAD SECTION
    # =====================================================

    

   

    # =====================================================
    # SIDEBAR BUTTONS
    # =====================================================

   

def report_bug():

    bug_window = ctk.CTkToplevel(root)

    bug_window.title("Report Bug")

    bug_window.geometry("500x400")

    title = ctk.CTkLabel(
        bug_window,
        text="Bug Report",
        font=("Arial", 28, "bold")
    )

    title.pack(pady=20)

    bug_box = ctk.CTkTextbox(
        bug_window,
        width=400,
        height=200
    )

    bug_box.pack(pady=20)

    def submit_bug():

        bug_text = bug_box.get(
            "1.0",
            "end"
        ).strip()

        if not bug_text:

            messagebox.showwarning(
                "Empty",
                "Describe the bug first."
            )

            return

        messagebox.showinfo(
            "Submitted",
            "Bug report submitted successfully."
        )

        bug_window.destroy()

    submit_btn = ctk.CTkButton(
        bug_window,
        text="Submit",
        command=submit_bug
    )

    submit_btn.pack(pady=10)

# =====================================================
# MAIN FRAME
# =====================================================

main_frame = ctk.CTkFrame(
    root,
    fg_color="#121212",
    corner_radius=0
)

main_frame.pack(
    fill="both",
    expand=True
)

# =====================================================
# NAVBAR
# =====================================================

navbar = ctk.CTkFrame(
    main_frame,
    height=120,
    fg_color="#1E1E1E",
    corner_radius=0
)

navbar.pack(fill="x")

navbar.pack_propagate(False)

# =====================================================
# LOGO
# =====================================================

logo_frame = ctk.CTkFrame(
    navbar,
    fg_color="transparent"
)

logo_frame.pack(
    side="left",
    padx=25,
    pady=20
)

try:

    logo = Image.open("logo.png")

except:

    logo = Image.new("RGB", (80, 80), "black")

logo_image = ctk.CTkImage(
    light_image=logo,
    dark_image=logo,
    size=(80, 80)
)

logo_label = ctk.CTkLabel(
    logo_frame,
    image=logo_image,
    text=""
)

logo_label.pack(
    side="left",
    padx=(0, 15)
)

title_label = ctk.CTkLabel(
    logo_frame,
    text="Rudra's\nCloud Storage",
    font=("Arial", 32, "bold"),
    justify="left"
)

title_label.pack(side="left")

# =====================================================
# BUCKET LABEL
# =====================================================

bucket_label = ctk.CTkLabel(
    navbar,
    text=f"Bucket : {BUCKET_NAME}",
    font=("Arial", 18)
)

bucket_label.pack(
    side="right",
    padx=30
)

# =====================================================
# SEARCH FRAME
# =====================================================

search_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

search_frame.pack(
    pady=35,
    anchor="w",
    padx=150
)

search_entry = ctk.CTkEntry(
    search_frame,
    width=750,
    height=55,
    placeholder_text="Search, Download or Delete S3 file..."
)

search_entry.grid(
    row=0,
    column=0,
    padx=(0, 10)
)

search_btn = ctk.CTkButton(
    search_frame,
    text="Search",
    width=160,
    height=55,
    font=("Arial", 18),
    command=search_files
)

search_btn.grid(
    row=0,
    column=1,
    padx=10
)

download_btn = ctk.CTkButton(
    search_frame,
    text="Download",
    width=160,
    height=55,
    font=("Arial", 18),
    command=download_file
)

download_btn.grid(
    row=0,
    column=2
)
delete_btn = ctk.CTkButton(
    search_frame,
    text="Delete",
    width=160,
    height=55,
    font=("Arial", 18),
    fg_color="#B22222",
    hover_color="#8B0000",
    command=delete_file
)

delete_btn.grid(
    row=0,
    column=3,
    padx=(10, 0)
)
# =====================================================
# BUTTON ROW
# =====================================================

button_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

button_frame.pack(pady=20)

buttons = [

    ("Upload", upload_file),
    ("Refresh", list_files),
    ("User Manual", open_manual),
    ("Report Bug", report_bug)

]

for index, (text, command) in enumerate(buttons):

    btn = ctk.CTkButton(
        button_frame,
        text=text,
        width=180,
        height=55,
        font=("Arial", 18),
        command=command
    )

    btn.grid(
        row=0,
        column=index,
        padx=10
    )

# =====================================================
# CONTACT MENU
# =====================================================

def open_contact_window():

    contact_window = ctk.CTkToplevel(root)

    contact_window.title(
        "Contact Information"
    )

    contact_window.geometry(
        "700x500"
    )

    contact_window.transient(root)

    contact_window.focus()

    contact_window.lift()

    title = ctk.CTkLabel(
        contact_window,
        text="Contact Us",
        font=("Arial", 30, "bold")
    )

    title.pack(
        pady=(30, 20)
    )

    info_frame = ctk.CTkFrame(
        contact_window
    )

    info_frame.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=20
    )

    email_label = ctk.CTkLabel(
        info_frame,
        text="Email:\nrudra.kjr750@gmail.com",
        font=("Arial", 20),
        justify="left"
    )

    email_label.pack(
        anchor="w",
        pady=15,
        padx=20
    )

    github_label = ctk.CTkLabel(
        info_frame,
        text="GitHub:\nhttps://github.com/rj-bit/",
        font=("Arial", 20),
        justify="left"
    )

    github_label.pack(
        anchor="w",
        pady=15,
        padx=20
    )

    website_label = ctk.CTkLabel(
        info_frame,
        text="Website:\nhttps://rudracloud.com",
        font=("Arial", 20),
        justify="left"
    )

    website_label.pack(
        anchor="w",
        pady=15,
        padx=20
    )

    close_btn = ctk.CTkButton(
        contact_window,
        text="Close",
        width=150,
        height=45,
        command=contact_window.destroy
    )

    close_btn.pack(
        pady=20
    )

contact_btn = ctk.CTkButton(
    button_frame,
    text="Contact",
    width=180,
    height=55,
    font=("Arial", 18),
    command=open_contact_window
)

contact_btn.grid(
    row=0,
    column=4,
    padx=10
)

# =====================================================
# FILE BOX
# =====================================================

file_box = ctk.CTkTextbox(
    main_frame,
    width=1300,
    height=520,
    font=("Consolas", 16),
    corner_radius=15,
    border_width=1
)

file_box.pack(
    pady=30
)

# =====================================================
# LOAD FILES
# =====================================================

list_files()

# =====================================================
# MAIN LOOP
# =====================================================

root.mainloop()