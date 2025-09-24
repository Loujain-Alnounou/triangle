



    
def triangle_validator(A,B,C):
    """
    checks if the length of three sides 
    make up a triangle
    
    param:
    ----
    A,B and C= 3 integers that get checked 
    
    return:
    ----
    boolean= true if the 3 numbers make up a triangle, and false if they dont.
    
    """
    if A+B>C and A+C>B and B+C>A:
        return True 
    else:
        return False 
        
        
def triangle_type_checker(A,B,C):
    """
    checks the type of the triangle
    
    param:
    ----
    A,B and C= the length of 3 sides of the triangle.
    
    retrun:
    -----
    returns the tyep of triangle- equlateral/isosceles or scalene.
    
    """
    if A==B==C:
        return "equilateral"
    elif A==B or B==C or C==A:
        return "Isosceles"
    else:
        return "Scalene" 
        
        
def Main():
    """
    takes 3 user inputs as integers for 3 sides of triangle 
    and runs the previous 
    2 functions based on user input
    
    param:
    ----
    none
    
    return:
    -----
    none 
    """
    
    A= int(input("enter first num:"))
    B= int(input("enter second num:"))
    C= int(input("enter third num:"))
    
    print(triangle_validator(A,B,C))
    print(triangle_type_checker(A,B,C))
    
if __name__ == "__Main__":
    Main()
    
Main()
    
    
    
    
    