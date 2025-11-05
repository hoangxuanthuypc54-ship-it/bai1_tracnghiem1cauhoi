from guizero import App, Text, PushButton, Box

def tra_loi(dap_an):
    if dap_an == "Ha Noi":
        print("Dung")
    else:
        print("Sai")

app = App(title="Quiz App", width=300, height=200)

cau_hoi = Text(app, text="Thu do cua Viet Nam la gi", size=14)

nut_box = Box(app, layout="auto")

btn_hn = PushButton(nut_box, text="Ha Noi", width=10, command=tra_loi, args=["Ha Noi"])
btn_hcm = PushButton(nut_box, text="HCM", width=10, command=tra_loi, args=["HCM"])
btn_dn = PushButton(nut_box, text="Da Nang", width=10, command=tra_loi, args=["Da Nang"])

app.display()