#Завдання1
class Car:
    def __init__( self ):
        self.name=""
        self.year=0
        self.company=""
        self.engine=0.0
        self.color=""
        self.price=0

    def add_data( self ):
        print( "\n Enter Car Data" )
        self.name=input( "Model- " )
        self.company=input( "Manufacturer- " )
        self.year=int( input( "Year- " ) )
        self.engine=float( input( "Engine volume- ") )
        self.color=input( "Color- " )
        self.price=int( input( "Price- ") )

    def show_data( self ):
        print( "\n Car Info" )
        print( "Model- ",self.name )
        print( "Manufacturer- ",self.company )
        print( "Year- ",self.year )
        print( "Engine- ",self.engine )
        print( "Color- ",self.color )
        print( "Price- ",self.price,"$" )

    def change_price( self ):
        self.price=self.price-1000
        print( "Price reduce by 1000$.New price is- ",self.price )

def start_task1():
    my_car=Car()
    my_car.add_data()
    my_car.show_data()
    my_car.change_price()

#Завдання2
class Book:
    def __init__( self ):
        self.title=""
        self.year=0
        self.publisher=""
        self.genre=""
        self.author=""
        self.price=0

    def add_data( self ):
        print( "\n Enter Book Data" )
        self.title=input( "Title- " )
        self.author=input("Author- ")
        self.genre=input( "Genre- " )
        self.year=int( input( "Year- " ) )
        self.publisher=input( "Publisher- " )
        self.price=int( input( "Price- " ) )

    def show_data( self ):
        print( "\n Book Info" )
        print( "Title- ",self.title )
        print( "Author- ",self.author )
        print( "Genre- ",self.genre )
        print( "Year- ",self.year )
        print( "Publisher- ",self.publisher )
        print( "Price- ",self.price,"UAH" )

    def change_price( self ):
        self.price=self.price+50
        print( "Price increase by 50 UAH.New price is- ",self.price )


def start_task2():
    my_book=Book()
    my_book.add_data()
    my_book.show_data()
    my_book.change_price()

#Завдання3
class Stadium:
    def __init__( self ):
        self.name=""
        self.date=""
        self.country=""
        self.city=""
        self.capacity=0

    def add_data( self ):
        print( "\n Enter Stadium Data" )
        self.name=input( "Name- " )
        self.date=input( "Opening date- " )
        self.country=input( "Country- " )
        self.city=input( "City- " )
        self.capacity=int( input( "Capacity- " ) )

    def show_data( self ):
        print( "\n Stadium Info" )
        print( "Name- ",self.name )
        print( "Date- ",self.date )
        print( "Country- ",self.country )
        print( "City- ",self.city )
        print( "Capacity- ",self.capacity )

    def change_capacity( self ):
        self.capacity=self.capacity + 500
        print( "Stadium expand.New capacity is- ",self.capacity )


def start_task3():
    my_stadium=Stadium()
    my_stadium.add_data()
    my_stadium.show_data()
    my_stadium.change_capacity()

while True:
    print( "\n Main Menu: " )
    print( "1.Task Car" )
    print( "2.Task Book" )
    print( "3.Task Stadium" )
    print( "0.Exit" )
    
    user_choice=input( "Choose your task- " )
    
    if user_choice=="1":
        start_task1()
    elif user_choice=="2":
        start_task2()
    elif user_choice=="3":
        start_task3()
    elif user_choice=="0":
        print( "Goodbye,bro!" )
        break
    else:
        print( "Wrong number,try again!" )