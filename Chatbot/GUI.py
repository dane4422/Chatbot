from tkinter import *
import pyttsx4


def botreply():
    question=questionField.get()
    textarea.insert(END,"You: "+question+ '\n\n')
    pyttsx4.speak(question)
    questionField.delete(0,END)


root =Tk()

root.geometry('600x800')
root.title("Master car lover")
root.config(bg='blue')


logoPic=PhotoImage(file='supercar.png')
logoPicLabel=Label(root,image=logoPic, bg='blue')
logoPicLabel.pack(pady=5)

centerFrame=Frame(root)
centerFrame.pack()

scrollbar=Scrollbar(centerFrame)
scrollbar.pack(side='right',fill="y")

textarea=Text(centerFrame, font=('aptos',22),height=12,yscrollcommand=scrollbar.set)
textarea.pack(side='left')
scrollbar.config(command=textarea.yview)


questionField=Entry(root,font=('Times new roman', 20, 'bold'))
questionField.pack(pady=15,fill='x')

sendButton=Button(root,text="Ask",command=botreply)
sendButton.pack()

def enter(event):
    sendButton.invoke()


root.bind('<Return>',enter)
root.mainloop()








