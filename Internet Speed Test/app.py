import speedtest_cli as st
import threading as th
import traceback
import customtkinter as GUI

GUI.set_appearance_mode("dark") # For Dark Mode
GUI.set_default_color_theme("green") # For Green Theme

app = GUI.CTk() # Create the main window
app.geometry("400x300") # Set the window size
app.title("Internet Speed Test") # Set the window title




def test_speed():
    try:
        results_label.configure(text="Connecting...", text_color="yellow")
        s = st.Speedtest(secure=True)
        
        results_label.configure(text="Finding Server...")
        s.get_servers([]) 
        s.get_best_server() 

        results_label.configure(text="Testing Download...")
        download_speed = s.download() / 1_000_000 
        
        results_label.configure(text="Testing Upload...")
        upload_speed = s.upload() / 1_000_000 
        
        ping = s.results.ping 
        
        results_label.configure(text=f"Download: {download_speed:.2f} Mbps\n"
                                     f"Upload: {upload_speed:.2f} Mbps\n"
                                     f"Ping: {ping:.2f} ms", 
                                text_color="white")
    except Exception as e:
        print(traceback.format_exc()) 
        results_label.configure(text="Connection Failed.\nTry again.", text_color="red")

# To make sure the test run doesn't get freeze on run
def run_test():
    th.Thread(target=test_speed, daemon=True).start()


title = GUI.CTkLabel(app, text="Internet Speed Test", font=("Mongolian Baiti", 20, "bold")) # Create a title label
title.pack(pady=20)
test_button = GUI.CTkButton(app, text="Start Test", command=run_test) # Create a button to start the test
test_button.pack(pady=20)
results_label = GUI.CTkLabel(app, text="Click the button to start the test", font=("Mongolian Baiti", 14)) # Create a label to show results
results_label.pack(pady=20)


app.mainloop() # Start the GUI event loop
