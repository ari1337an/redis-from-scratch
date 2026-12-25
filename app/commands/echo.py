from app.resp import resp_encode


def command_handle_echo(buffer: list[bytes]):
    return resp_encode(buffer[0])
