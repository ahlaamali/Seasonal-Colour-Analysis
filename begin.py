
def rgb_to_hex(num1: int ,num2: int, num3:int):
    num1_result = f"{num1:02x}"
    num2_result = f"{num2:02x}"
    num3_result = f"{num3:02x}"
    return(f"#{num1_result}{num2_result}{num3_result}")
    
    
    
result = (rgb_to_hex(5, 5, 5))
#test = (hex(255))
#print(f"{4:x}")
print(result)