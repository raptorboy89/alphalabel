import tkinter as tk
from tkinter import filedialog, messagebox
import socket

def generate_zpl(data):
    zpl = "^XA\n"
    for i, line in enumerate(data.strip().split('\n')):
        zpl += f"^FO50,{50 + i * 30}^A0N,25,25^FD{line}^FS\n"
    zpl += "^XZ"
    return zpl

def send_to_printer(printer_ip, printer_port, zpl_code):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(5)
            s.connect((printer_ip, printer_port))
            s.sendall(zpl_code.encode('utf-8'))
            print("Successfully sent ZPL to printer.")
    except socket.timeout:
        raise Exception("Connection to printer timed out.")
    except socket.error as e:
        raise Exception(f"Socket error: {e}")

class Application(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.master.title("Alphalabel")
        self.filepath = None
        self.pack()
        self.create_widgets()

    def create_widgets(self):
        printer_frame = tk.Frame(self)
        printer_frame.pack(pady=10)

        self.ip_label = tk.Label(printer_frame, text="Printer IP:")
        self.ip_label.pack(side="left")
        self.ip_entry = tk.Entry(printer_frame)
        self.ip_entry.insert(0, "192.168.1.100")
        self.ip_entry.pack(side="left", padx=5)

        self.port_label = tk.Label(printer_frame, text="Port:")
        self.port_label.pack(side="left")
        self.port_entry = tk.Entry(printer_frame, width=10)
        self.port_entry.insert(0, "9100")
        self.port_entry.pack(side="left", padx=5)

        file_frame = tk.Frame(self)
        file_frame.pack(pady=5)

        self.select_file_button = tk.Button(file_frame, text="Select .dat file", command=self.select_file)
        self.select_file_button.pack(side="left", padx=10)

        self.selected_file_label = tk.Label(file_frame, text="No file selected")
        self.selected_file_label.pack(side="left")

        action_frame = tk.Frame(self)
        action_frame.pack(pady=10)

        self.print_button = tk.Button(action_frame, text="Print Label", command=self.print_label, state="disabled")
        self.print_button.pack(side="left", padx=10)

        self.quit = tk.Button(action_frame, text="QUIT", fg="red", command=self.master.destroy)
        self.quit.pack(side="left", padx=10)

    def select_file(self):
        self.filepath = filedialog.askopenfilename(
            filetypes=[("DAT files", "*.dat"), ("All files", "*.*")]
        )
        if self.filepath:
            self.selected_file_label.config(text=self.filepath.split('/')[-1])
            self.print_button.config(state="normal")
        else:
            self.selected_file_label.config(text="No file selected")
            self.print_button.config(state="disabled")

    def print_label(self):
        if not self.filepath:
            messagebox.showerror("Error", "No file selected!")
            return

        try:
            with open(self.filepath, 'r') as f:
                file_content = f.read()

            zpl_code = generate_zpl(file_content)

            printer_ip = self.ip_entry.get()
            printer_port = int(self.port_entry.get())

            send_to_printer(printer_ip, printer_port, zpl_code)
            messagebox.showinfo("Success", "Label sent to printer.")

        except FileNotFoundError:
            messagebox.showerror("Error", f"File not found: {self.filepath}")
        except ValueError:
            messagebox.showerror("Error", "Port must be a number.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")

def main():
    root = tk.Tk()
    app = Application(master=root)
    app.mainloop()

if __name__ == '__main__':
    main()
