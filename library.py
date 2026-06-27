
import csv 
import os
import tkinter as tk
from tkinter import messagebox
class Book:
    def __init__(self,title,author,is_available=True):
        self.title=title
        self.author=author
        self.is_available=str(is_available)=="True"

    def __str__(self):
        status="available" if self.is_available else "borrowed"
        return f"{self.title} by {self.author} -- {status}"
    

    def to_row(self):
        return [self.title,self.author,self.is_available]
    
bookfile="books.csv"

def savebooks(books):
    with open(bookfile,"w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["title","author","Available"])
        for b in books:
            writer.writerow(b.to_row())

def loadbooks():
    books=[]
    if not os.path.exists(bookfile):
        return books
    with open(bookfile,"r") as f:
        reader=csv.DictReader(f)
        for row in reader:
            books.append(Book(row["title"],row["author"],row["Available"]))
    return books

def addbook(books):
    title=input("enter book title").strip()
    author=input("enter author name").strip()
    if title and author:
        books.append(Book(title,author))
        savebooks(books)
        print("book added!")
    else:
        print("invalid entry")


def viewbooks(books):
    if not books:
        print("no books added")
        return
    print("---Books---")
    for i,b in enumerate(books,1):
        print(f"{i}.{b}")





class Member:
    def __init__(self,name,member_id,borrowed_books=None):
        self.name=name
        self.member_id=member_id
        self.borrowed_books=borrowed_books if borrowed_books else []
    
    def __str__(self):
        books=",".join(self.borrowed_books) if self.borrowed_books else "None"
        return f"{self.name}| {self.member_id} | Borrowed: {books}"
   
    def to_row(self):
        books_str="|".join(self.borrowed_books)
        return [self.member_id,self.name,books_str]
membersfile="members.csv"


def load_members():
    members=[]
    if not os.path.exists(membersfile):
        return members
    with open(membersfile,"r") as f:
        reader=csv.DictReader(f)
        for row in reader:
            book_list=row["BorrowedBooks"].split("|") if row["BorrowedBooks"] else []
            members.append(Member(row["Name"],row["MemberID"],book_list))
    return members 
def save_members(members):
    with open(membersfile,"w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["MemberID","Name","BorrowedBooks"])
        for m in members:
            writer.writerow(m.to_row())
    
def register_members(members):
    name=input("enter member name").strip()
    id=input("enter member id").strip()
    if name and id:
        members.append(Member(name,id))
        save_members(members)
        print(f"{name} registered")
    else:
        print(f"not be empty")

def view_members(members):
    if not members:
        print("no memebers here")
        return 
    print("--members--")
    for i,m in enumerate(members,1):
        print(f"{i}.{m}")

def borrow(books,members):
    member_id=input("enter member id")
    member=None
    for m in members:
        if m.member_id==member_id:
            member=m
            break
    if not member:
        print("mmeber not there ")
        return


    title=input("enter boook title").strip()
    found_book=None
    for b in books:
        if b.title.lower()==title.lower():
            found_book=b
            break

    if not found_book:
        print("books not found")
        return
    

    if not found_book:
        print("sorry already borrowed")
        return
    found_book.is_available=False
    member.borrowed_books.append(found_book.title)
    savebooks(books)
    save_members(members)
    print(f"{member.name} successfully borrowed'{found_book.title}'")


def return_books(books,members):
    id=input("enter id")
    member=None
    for m in members:
        if m.member_id==id:
            member=m
            break

    if not member:
        print("member not found")
        return
    
    title=input("enter title").strip()
    if title not in member.borrowed_books:
        print("you haveney borrowed this book")
        return
    
    for b in books:
        if b.title.lower()==title.lower():
            b.is_available=True
            break

    member.borrowed_books.remove(title)
    savebooks(books)
    save_members(members)
    print(f"{member.name} returned '{title}'")

# def main():
#     books=loadbooks()
#     members=load_members()
#     while(True):
#         print("choose 1.add 2.view 3.registermember 4.view members 5.borrow book 6.return book 7.exit")
#         choice=input("enter choice").strip()
        
#         if choice=="1":
#             addbook(books)
#         elif choice=="2":
#             viewbooks(books)
#         elif choice=="3":
#            register_members(members)
#         elif choice=="4":
#             view_members(members)
#         elif choice=="5":
#             borrow(books,members)
#         elif choice=="6":
#             return_books(books,members)
#         elif choice=="7":
#             break
#         else:
#             print("invalid choice")







# main()
def launch_gui():
    window=tk.Tk()
    window.title("Library management system")
    window.geometry("1366x780")
    window.resizable(False,False)

    books=loadbooks()
    members=load_members()

    tk.Label(
        window,
        text="library management",
        font=("Roboto",16,"bold")
    ).pack(pady=20)

    
    def add_book_window(books):
        win=tk.Toplevel()
        win.title("add book")
        win.geometry("300x200")
        tk.Label(win,text="title").pack(pady=5)
        title_entry=tk.Entry(win,width=30)
        title_entry.pack()
        tk.Label(win,text="author").pack(pady=5)
        author_entry=tk.Entry(win,width=30)
        author_entry.pack()

        def submit():
            title=title_entry.get().strip()
            author=author_entry.get().strip()
            if title and author:
                books.append(Book(title,author))
                savebooks(books)
                messagebox.showinfo("success",f"{title} added")
                win.destroy()
            else:
                messagebox.showerror("rerror")
        tk.Button(win,text="add book",command=submit).pack(pady=5)

    def view_books_window(books):
            win=tk.Toplevel()
            win.title("view book")
            win.geometry("300x200")
            tk.Label(win,text="All Books").pack(pady=5)
            if not books:
                tk.Label(win,text="no books yet").pack()
                return
            for i,b in enumerate(books,1):
                tk.Label(win,text=f"{i}.{b}").pack(anchor="w",padx=20)
            
    def register_members_window(members):
        win=tk.Toplevel()
        win.title("members")
        win.geometry("300x200")
        tk.Label(win,text="Name").pack(pady=5)
        name_entry=tk.Entry(win,width=30)
        name_entry.pack()
        tk.Label(win,text="enter id").pack(pady=5)
        id_entry=tk.Entry(win,width=30)
        id_entry.pack()
        def submit():
            name=name_entry.get().strip()
            member_id=id_entry.get().strip()
            if name and member_id:
                members.append(Member(name,member_id))
                save_members(members)
                messagebox.showinfo("succes",f"{name} registered!")
                win.destroy()
            else:
                messagebox.showerror("error","all fields must be filled")
        tk.Button(win,text="register",command=submit).pack(pady=10)
    
    def view_members_window(members):
        win=tk.Toplevel()
        win.title("all members")
        win.geometry("300x200")
        tk.Label(win,text="member list",font=("Roboto",13,"bold")).pack(pady=10)
        if not members:
            tk.Label(win,text="no members").pack()
            return
        for i,m in enumerate(members,1):
            tk.Label(win,text=f"{i}.{m}").pack(anchor="w",padx=20)

    def borrow_book_window(books,members):
        win = tk.Toplevel()
        win.title("Borrow Book")
        win.geometry("300x220")
        tk.Label(win, text="Member ID:").pack(pady=5)
        id_entry = tk.Entry(win, width=30)
        id_entry.pack()
        tk.Label(win, text="Book Title:").pack(pady=5)
        title_entry = tk.Entry(win, width=30)
        title_entry.pack()
        def submit():
            member_id=id_entry.get().strip()
            title=title_entry.get().strip()
            member=next((m for m in members if m.member_id==member_id),None)
            if not member:
                messagebox.showerror("error","member not found")
                return
            book=next((b for b in books if b.title.lower()==title.lower()),None)
            if not book:
                messagebox.showerror("Error", "Book not found.")
                return
            if not book.is_available:
                messagebox.showerror("Error", "Book already borrowed.")
                return
            book.is_available=False
            member.borrowed_books.append(book.title)
            savebooks(books)
            save_members(members)
            messagebox.showinfo("Success", f"{member.name} borrowed '{book.title}'")
            win.destroy()

        tk.Button(win, text="Borrow", command=submit).pack(pady=10)
    def return_book_window(books,members):
        win = tk.Toplevel()
        win.title("Return Book")
        win.geometry("300x220")
        tk.Label(win, text="Member ID:").pack(pady=5)
        id_entry = tk.Entry(win, width=30)
        id_entry.pack()
        tk.Label(win, text="Book Title:").pack(pady=5)
        title_entry = tk.Entry(win, width=30)
        title_entry.pack()
        
        def submit():
            member_id = id_entry.get().strip()
            title = title_entry.get().strip()
            member = next((m for m in members if m.member_id == member_id), None)
            if not member:
                messagebox.showerror("Error", "Member not found.")
                return
            if title not in member.borrowed_books:
                messagebox.showerror("error","this book was not borrowed")
                return
            for b in books:
                if b.title.lower()==title.lower():
                    b.is_available=True
                    break
            member.borrowed_books.remove(title)
            savebooks(books)
            save_members(members)
            messagebox.showinfo("Success!", f"{member.name} returned '{title}'")
            win.destroy()
        tk.Button(win, text="Return", command=submit).pack(pady=10)
    
    
    tk.Button(window,text="Add book",width=20,command=lambda:add_book_window(books)).pack(pady=5)
    tk.Button(window,text="View book",width=20,command=lambda:view_books_window(books)).pack(pady=5)
    tk.Button(window,text="Get an library card",width=20,command=lambda:register_members_window(members)).pack(pady=5)
    tk.Button(window,text="view card",width=20,command=lambda:view_members_window(members)).pack(pady=5)
    tk.Button(window,text="borrow book",width=20,command=lambda:borrow_book_window(books,members)).pack(pady=5)
    tk.Button(window,text="return book",width=20,command=lambda:return_book_window(books,members)).pack(pady=5)
    window.mainloop()
launch_gui()