library=[]
wish_list=[]
book_name=input("enter the book name you own:")
library.append(book_name)
book_name=input("enter the name of another book you own(or press 'enter'to skip):")
if book_name:
    library.append(book_name)
print("\nyour library :", library)
book_name=input("enter the name of another book you wish to have (or press 'enter' to skip):")
if book_name:
    wish_list.append(book_name)
print("your wish list :", wish_list)
acquired_book=input("enter the name of a book you have acquired (or press 'enter' to skip):")
if acquired_book in wish_list:
    wish_list.remove(acquired_book)
    library.append(acquired_book)

print("\nyour library :", library)
print("your wish list :", wish_list)

donated_book=input("enter the name of a book you have donated (or press 'enter' to skip):")
if donated_book in library:
    library.remove(donated_book)
print("\nyour library :", library)
