from tkinter import *

dict_morse = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.', '0': '-----', ' ': '/', '?': '..--..',
    '!': '-.-.--', '.': '.-.-.-', ',': '--..--'
}
reverse_morse = {v: k for k, v in dict_morse.items()}

def to_morse():
    text = entry.get().upper()
    result = ' '.join(dict_morse.get(c, '') for c in text)
    output_var.set(result)

def from_morse():
    code = entry.get().split()
    result = ''.join(reverse_morse.get(c, '') if c != '/' else ' ' for c in code)
    output_var.set(result)

def clear_output():
    output_var.set('')

root = Tk()
root.title('Morse Code Converter')
root.geometry('500x200')

Label(root, text='Enter text or morse code:', font=('Arial', 12)).pack(pady=5)
entry = Entry(root, font=('Arial', 14), width=40)
entry.pack(pady=5)

btn_frame = Frame(root)
btn_frame.pack(pady=5)
Button(btn_frame, text='To Morse', command=to_morse, width=12).pack(side=LEFT, padx=5)
Button(btn_frame, text='From Morse', command=from_morse, width=12).pack(side=LEFT, padx=5)
Button(btn_frame, text='Clear', command=clear_output, width=12).pack(side=LEFT, padx=5)    
output_var = StringVar()
output_entry = Entry(root, textvariable=output_var, font=('Courier', 14),
                      width=48, state='readonly', readonlybackground="#ffffff")
output_entry.pack(pady=10)

root.mainloop()
