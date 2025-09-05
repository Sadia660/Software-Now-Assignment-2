def encryption(shift1 , shift2):
    with open('raw_text.txt', 'r') as file:
        content = file.read()
    output_str = ''
    state = ''
    for i in content:
        base_lo = ord('a')
        base_u = ord('A')
        if i>= 'a' and i <= 'm':
            shift_f = shift1*shift2
            value = ord(i)
            value = value-base_lo
            output = value+shift_f%26
            outputz = base_lo+output%26
            output_str = output_str + chr(outputz)
            state = state+'1'
        elif i>='n' and i<='z':
            shift_f = shift1+shift2
            value = ord(i)
            value = value-base_lo
            output = value-shift_f%26
            outputz = base_lo+output%26
            output_str = output_str + chr(outputz)
            state = state+'2'
        elif i>= 'A' and i <= 'M':
            shift_f = shift1
            value = ord(i)
            value = value-base_u
            output = value-shift_f%26
            outputz = base_u+output%26
            output_str = output_str + chr(outputz)
            state = state+'3'
        elif i>='N' and i<='Z':
            shift_f = shift2**2
            value = ord(i)
            value = value-base_u
            output = value+shift_f%26
            outputz = base_u+output%26
            output_str = output_str + chr(outputz)
            state = state+'4'
        else:
            output_str = output_str + i
            state = state+'5'
            continue
    with open("encrypted_text.txt", "w") as file:
        file.write(output_str)
    with open("state.txt", "w") as file:
        file.write(state)
    print('Encryption saved as text file encrypted_text')


def decryption(shift1, shift2):
    with open('encrypted_text.txt', 'r') as file:
        content = file.read()
    with open('state.txt', 'r') as file:
        statent = file.read()
    output_str = ''

    for i,j in zip(content,statent):
        base_lo = ord('a')
        base_u = ord('A')
        if i>= 'a' and i <= 'z':
            shift_f = shift1*shift2
            value = ord(i)
            value = value-base_lo
            output = value-shift_f%26
            outputz = base_lo+output%26
            if j == '1':
                output_str = output_str + chr(outputz)
                
            else:
                shift_f = shift1+shift2
                value = ord(i)
                value = value-base_lo
                output = value+shift_f%26
                outputz = base_lo+output%26
                output_str = output_str + chr(outputz)
        elif i>= 'A' and i <= 'Z':
            shift_f = shift1
            value = ord(i)
            value = value-base_u
            output = value+shift_f%26
            outputz = base_u+output%26
            
            if j == '3':
                output_str = output_str + chr(outputz)
            else:
                shift_f = shift2**2
                value = ord(i)
                value = value-base_u
                output = value-shift_f%26
                outputz = base_u+output%26
                output_str = output_str + chr(outputz)
        else:
            output_str = output_str + i

    with open("decrypted_text.txt", "w") as file:
        file.write(output_str)
    print('Decryption saved as text file decrypted_text')

def validity():
    with open('decrypted_text.txt', 'r') as file:
        content = file.read()
    with open('raw_text.txt', 'r') as file:
        statent = file.read()

    if statent == content:
        print('Decryption was successful. Process is valid')
    else:
        print('Decryption was unsuccessful. Process is invalid')

def main():
    try:
        print("Question 1: \nDecimel Numbers are rounded")
        shift1 = int(input("First shift value: "))
        shift2 = int(input("Second shift value: "))
    except ValueError:
        print("Invalid input.")
        return
    encryption(shift1,shift2)
    decryption(shift1,shift2)
    validity()

if __name__ == "__main__":
    main()