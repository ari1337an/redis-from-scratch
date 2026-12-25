# Validating the buffer
def validate_buffer(buffer: bytearray):
    return buffer.find(b'\r\n') != -1


# Read the buffer and parses the first integer from it until \r\n
def read_num(buffer: bytearray) -> tuple[int, bytearray, int] | None:
    if not validate_buffer(buffer):
        return None

    till = buffer.find(b'\r\n')
    number = int(buffer[0:till])

    return number, buffer[till+2:], till+2


# Read the buffer and parses the item from it until \r\n
def read_str(buffer: bytearray,decode: bool = True) -> tuple[str|bytes, bytearray, int] | None:
    if not validate_buffer(buffer):
        return None

    till = buffer.find(b'\r\n')
    s = buffer[0:till]

    if decode:
        return s.decode(), buffer[till+2:], till+2
    else: 
        return bytes(s), buffer[till+2:], till+2


# Read the buffer and parses the first item
def read_char(buffer: bytearray, decode=True) -> tuple[str|bytes, bytearray, int] | None:
    if not buffer:
        return None

    if decode:
        return str(buffer[0:1].decode()), buffer[1:], 1
    else: 
        return bytes(buffer[0:1]), buffer[1:], 1


# Read the buffer and parses the first item
def read_exact(buffer: bytearray, count) -> tuple[bytes, bytearray, int] | None:
    if count < 0:
        raise ValueError("Invalid RESP bulk string length")

    if not buffer:
        return None

    if len(buffer) < count+2:
        return None
    
    if buffer[count:count+2] != b'\r\n':
        raise ValueError("Invalid RESP bulk string delimiter")

    return bytes(buffer[0:count]), buffer[count+2:], count+2
    

# The full parser
def resp_parser(buffer: bytearray) -> tuple[list[bytes], int] | None:
    if not buffer:
        return None 

    read = 0

    if (result := read_char(buffer, True)) is None:
        return None
    item, buffer, readed = result
    read += readed
    if item != '*':
        raise ValueError("Invalid RESP array prefix") 

    if (result := read_num(buffer)) is None:
        return None
    cnt, buffer, readed = result
    read += readed 

    if cnt <= 0:
        raise ValueError("Invalid RESP array length")

    answer = []

    for i in range(cnt):
        if (result := read_char(buffer, True)) is None:
            return None
        sign, buffer, readed = result
        read += readed
        if sign == '+':
            # read single 
            if (result := read_str(buffer, False)) is None:
                return None
            s, buffer, readed = result
            read += readed
            answer.append(s)
        elif sign == '$':
            # read a complex type
            if (result := read_num(buffer)) is None:
                return None
            n, buffer, readed = result
            read += readed
            # read exactly x bytes
            if (result := read_exact(buffer, n)) is None:
                return None
            val, buffer, readed = result
            read += readed 
            answer.append(val)
        else:
            raise ValueError("Unsupported RESP element type")

    
    return answer, read


# resp encoder
def resp_encode(message):
    if message is None:
        return b"$-1\r\n"
    
    return b"$" + str(len(message)).encode() + b'\r\n' + message + b'\r\n'

def resp_encode_arr(message: list[bytes]):
    if len(message) == 0:
        return b"*0\r\n"

    answer = b'*' + str(len(message)).encode() + b"\r\n"
    
    for elem in message:
        answer += b"$"
        answer += str(len(elem.decode())).encode()
        answer += b"\r\n"
        answer += elem
        answer += b"\r\n"

    return answer
