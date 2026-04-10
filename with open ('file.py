try:
    with open ('file.txt','r') as file:
        line_number = 1
    print(f"line{line_number}: {line.strip()}")
    line_number += 1
except FileNotFoundError:
    print("error:the file:'file.txt' was not found.")
except EOFError:
    print("error:unexpected end of file.")
except Exception as e:fgjk
    print(f"an error occurred: {e}")
        
