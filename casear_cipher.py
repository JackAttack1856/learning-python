import string
alphabet_lowercase = list(string.ascii_lowercase)


e_or_d = input("Type 'encode' to encrypt, type 'decode' to decrypt: ").lower() 

message = input("Type your message: ") 

shift_num = int(input("Type the shift number: "))

output_list = list(message)

for i, letter in enumerate(message):
    if e_or_d == "encode":
        if letter in alphabet_lowercase:
            position_in_alpha = int(alphabet_lowercase.index(letter))
            position_in_alpha += shift_num
            position_in_alpha %= 26
            new_letter = alphabet_lowercase[position_in_alpha]
            # # position_in_msg = int(message.index(letter))
            # output_list[position_in_msg] = new_letter
            output_list[i] = new_letter

    elif e_or_d == "decode":
        if letter in alphabet_lowercase:
            position_in_alpha = int(alphabet_lowercase.index(letter))
            position_in_alpha -= shift_num
            position_in_alpha %= 26
            new_letter = alphabet_lowercase[position_in_alpha]
            # position_in_msg = int(message.index(letter))
            # output_list[position_in_msg] = new_letter
            output_list[i] = new_letter
            
output = ''.join(output_list)
print(output)
