import numpy as np
from fastmcp import FastMCP

mcp = FastMCP(name = "calculator")
# use decorator to use tools 
@mcp.tool()

def multiply(a:"float", b:"float")->"float":
       """ 
       multiply two numbers (docstring is created so it can be read by agents)
       arg: a(float)= first  item.
       b(float)= second  item.
       return:float:the product of float items.
       """
       return a*b


@mcp.tool(
    name="add",
    description="add two numbers",
    tags= {"math","arithmatics"}
)

def addition(a:"float",b:"float")->"float":  
      """
      addition two numbers (docstring is created so it can be read by agents)
      arg: a(float)= first  item.
      b(float)= second  item.
      return:float:the sum of two items.
      """
      return a+b

@mcp.tool()
def substract(a:"float",b: "float") ->"float":
      """
      substract two numbers
      arg: a(float)= first  item.
           b(float)= second  item.
      return:float:the difference of two items.  
      """
      return a-b 
@mcp.tool()
def  divide(a:"float",b:"float") ->"float":
      """   
      divide two numbers
      arg: a(float)= first  item.
           b(float)= second  item.
      return:float:the quotient of two items
      """ 
      if b == 0:
          raise ValueError(" a cannot be divide by 0")    
      return a/b 

if __name__== "_main_":   
  mcp.run() #STDIO by default