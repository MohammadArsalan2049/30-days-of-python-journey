age = 19
height = 5.8
complex_num = 1+2j

base = float(input("Base of triangle :"))
triangle_height = float(input("Height of triangle :"))
print("Area of triangle is : ",0.5*base*triangle_height)

side1=float(input("Enter first side of triangle :"))
side2=float(input("Enter second side of triangle :"))
side3=float(input("Enter third side of triangle :"))
print("Perimeter of triangle is : ",side1+side2+side3)

length = float(input("Enter length of rectangle :"))
width = float(input("Enter width of rectangle :"))
area = length * width
perimeter = 2 * (length + width)
print("Area of rectangle is : ",area," and perimeter of rectangle is : ",perimeter)

pi=3.14
r=float(input("Enter radius of circle :"))
area = pi * r * r
circumference = 2 * pi * r
print("Area of circle is : ",area," and circumference of circle is : ",circumference)

number=int(input("enter the number : "))
print("the number is even :",number%2==0)

hours_worked=int(input("the number of hours worked per week : "))
per_hour_pay=int(input("your per hour pay : "))
print("your weekly earning are :",hours_worked*per_hour_pay)

years_lived=int(input("enter years you have lived : "))
print("you have lived for ",years_lived*365*24*60*60," seconds")

x1=int(input("enter a value for x1 : "))
y1 =2*x1-2
print("the value of y1 is : ",y1)
x2=int(input("enter a value for x2 : "))
y2 =2*x2-2
print("the value of y2 is : ",y2)
slope_for_line1 = (y2-y1)/(x2-x1)
print("the slope of the line is : ",slope_for_line1)
y_intercept = -2        
x_intercept = 2/2       
print("x-intercept:", x_intercept)
print("y-intercept:", y_intercept)

(a,b)=(2,2)
(x,y)=(6,10)
print("the A,B coordinates are : ",a,b," and the X,Y coordinates are : ",x,y)
slope_for_line2 = (y-b)/(x-a)
print("the slope of the line is : ",slope_for_line2)
print("the Euclidean distance between the points is :",((x-a)**2+(y-b)**2)**0.5)

print("the slope of line1 is equal to the slope of line2 : ",slope_for_line1==slope_for_line2)
print("the slope of line1 greater than the slope of line2 : ",slope_for_line1>slope_for_line2)
print("the slope of line1 less than the slope of line2 : ",slope_for_line1<slope_for_line2)
print("the slope of line1 greater than or equal to the slope of line2 : ",slope_for_line1>=slope_for_line2)
print("the slope of line1 less than or equal to the slope of line2 : ",slope_for_line1<=slope_for_line2)
print("the slope of line1 not equal to the slope of line2 : ",slope_for_line1!=slope_for_line2)

def find_x():
    x=int(input("Enter a value for x : "))
    y=(x**2)+(6*x)+9
    print("the value of y is : ",y)

    if y==0:
        print("the value of y is zero for x=",x)
        return x
    else:
        print("the value of y is not zero for x=",x)
        find_x()

find_x()

length_of_python = len("python")
length_of_dragon = len("dragon")
print(length_of_python != length_of_dragon)
print('on' in 'python' and 'on' in 'dragon')

sentence = ('I hope this course is not full of jargon')
print('jargon' in sentence)

print('on' not in 'python' and 'on' not in 'dragon')

py_in_float = float(length_of_python)
print("the length of python in float is :",py_in_float)
py_in_str = str(py_in_float)
print("the length of python in string is :",py_in_str)

print(7//3==int(2.7))

print(type('10')== type(10))
print(int(float(9.8))==10)

for i in range(1, 6):
    print(i,1,i,i**2,i**3)

