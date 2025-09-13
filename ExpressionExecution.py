
#String & numeric values can operate together with *
A,B=2,3
Txt="@"
print(2*Txt*3)

#String & string can opearte with +(concatination)
b,a="2",3
Txt1="@"
print((b+Txt1)*a)
#Arithmetic expression with integer and float will result in float
a1,b1=10,5.0
c=a1*b1
print(c)

#Numeric values can operate with all arithmetic operator(*,+,-,/)
c1,d1=2,3
d=4
print(c1+d1*d)

#Result of  division with two integer will be float. 
A,B=1,2
c=A/B
print(c)

#Integer division with float and int with give int displayed as float.
a,b=1.5,3
c=a//b
print(c,a/b)
