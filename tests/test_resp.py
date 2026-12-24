import unittest
from app.resp import resp_parser


class TestStep01(unittest.TestCase):
    """Empty input and array prefix."""

    def test_empty_buffer(self):
        self.assertIsNone(resp_parser(bytearray()))

    def test_incomplete_array_prefix(self):
        self.assertIsNone(resp_parser(bytearray(b'*')))

    def test_invalid_array_prefix(self):
        for raw in (b'+PING\r\n', b'$4\r\nPING\r\n', b'PING'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    resp_parser(bytearray(raw))


class TestStep02(unittest.TestCase):
    """Array length and incomplete array headers."""

    def test_incomplete_array_header(self):
        for raw in (b'*1', b'*1\r', b'*12', b'*12\r'):
            with self.subTest(raw=raw):
                self.assertIsNone(resp_parser(bytearray(raw)))

    def test_invalid_array_length(self):
        for raw in (b'*0\r\n', b'*-1\r\n', b'*-2\r\n', b'*abc\r\n', b'*\r\n'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    resp_parser(bytearray(raw))

    def test_missing_array_elements(self):
        for raw in (b'*1\r\n', b'*2\r\n'):
            with self.subTest(raw=raw):
                self.assertIsNone(resp_parser(bytearray(raw)))


class TestStep03(unittest.TestCase):
    """Element prefixes and string headers."""

    def test_bulk_string(self):
        self.assertEqual(
            resp_parser(bytearray(b'*1\r\n$4\r\nPING\r\n')),
            ([b'PING'], 14),
        )

    def test_simple_string(self):
        self.assertEqual(
            resp_parser(bytearray(b'*1\r\n+PING\r\n')),
            ([b'PING'], 11),
        )

    def test_invalid_element_prefix(self):
        for raw in (b'*1\r\n?PING\r\n', b'*1\r\n:123\r\n', b'*1\r\n*1\r\n'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    resp_parser(bytearray(raw))

    def test_incomplete_bulk_header(self):
        for raw in (b'*1\r\n$', b'*1\r\n$4', b'*1\r\n$4\r'):
            with self.subTest(raw=raw):
                self.assertIsNone(resp_parser(bytearray(raw)))

    def test_invalid_bulk_length(self):
        for raw in (b'*1\r\n$-1\r\n', b'*1\r\n$-2\r\n', b'*1\r\n$abc\r\n', b'*1\r\n$\r\n'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    resp_parser(bytearray(raw))

    def test_incomplete_simple_string(self):
        for raw in (b'*1\r\n+', b'*1\r\n+PING', b'*1\r\n+PING\r'):
            with self.subTest(raw=raw):
                self.assertIsNone(resp_parser(bytearray(raw)))


class TestStep04(unittest.TestCase):
    """Payload lengths, empty strings, binary data and delimiters."""

    def test_incomplete_bulk_payload(self):
        for raw in (b'*1\r\n$4\r\n', b'*1\r\n$4\r\nPI',
                    b'*1\r\n$4\r\nPING', b'*1\r\n$4\r\nPING\r'):
            with self.subTest(raw=raw):
                self.assertIsNone(resp_parser(bytearray(raw)))

    def test_invalid_delimiter(self):
        for raw in (b'*1\r\n$4\r\nPINGxx', b'*1\r\n$4\r\nPING\rX'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    resp_parser(bytearray(raw))

    def test_empty_bulk_string(self):
        self.assertEqual(
            resp_parser(bytearray(b'*1\r\n$0\r\n\r\n')), ([b''], 10)
        )

    def test_empty_simple_string(self):
        self.assertEqual(
            resp_parser(bytearray(b'*1\r\n+\r\n')), ([b''], 7)
        )

    def test_incomplete_empty_bulk_string(self):
        for raw in (b'*1\r\n$0\r\n', b'*1\r\n$0\r\n\r'):
            with self.subTest(raw=raw):
                self.assertIsNone(resp_parser(bytearray(raw)))

    def test_bulk_string_with_embedded_crlf(self):
        raw = b'*1\r\n$6\r\nAB\r\nCD\r\n'
        self.assertEqual(resp_parser(bytearray(raw)), ([b'AB\r\nCD'], 16))

    def test_binary_bulk_string(self):
        raw = b'*1\r\n$4\r\n\x00\xff\x80A\r\n'
        self.assertEqual(resp_parser(bytearray(raw)), ([b'\x00\xff\x80A'], len(raw)))

    def test_multidigit_bulk_length(self):
        raw = b'*1\r\n$12\r\nHELLO\r\nWORLD\r\n'
        self.assertEqual(resp_parser(bytearray(raw)), ([b'HELLO\r\nWORLD'], len(raw)))


class TestStep05(unittest.TestCase):
    """Multiple elements, including mixed simple and bulk strings."""

    def test_multiple_bulk_strings(self):
        raw = b'*3\r\n$3\r\nSET\r\n$4\r\nname\r\n$4\r\nJohn\r\n'
        self.assertEqual(resp_parser(bytearray(raw)), ([b'SET', b'name', b'John'], len(raw)))

    def test_multiple_simple_strings(self):
        raw = b'*2\r\n+ECHO\r\n+hello\r\n'
        self.assertEqual(resp_parser(bytearray(raw)), ([b'ECHO', b'hello'], len(raw)))

    def test_mixed_string_types(self):
        cases = (
            (b'*2\r\n+ECHO\r\n$5\r\nhello\r\n', [b'ECHO', b'hello']),
            (b'*2\r\n$4\r\nECHO\r\n+hello\r\n', [b'ECHO', b'hello']),
            (b'*3\r\n+ECHO\r\n$0\r\n\r\n+\r\n', [b'ECHO', b'', b'']),
        )
        for raw, expected in cases:
            with self.subTest(raw=raw):
                self.assertEqual(resp_parser(bytearray(raw)), (expected, len(raw)))

    def test_multidigit_array_length(self):
        raw = b'*12\r\n' + b'+X\r\n' * 12
        self.assertEqual(resp_parser(bytearray(raw)), ([b'X'] * 12, len(raw)))

    def test_incomplete_second_element(self):
        for raw in (b'*2\r\n+ECHO\r\n', b'*2\r\n+ECHO\r\n$5\r\nhel',
                    b'*2\r\n$4\r\nECHO\r\n+hel'):
            with self.subTest(raw=raw):
                self.assertIsNone(resp_parser(bytearray(raw)))

    def test_invalid_second_element(self):
        for raw in (b'*2\r\n+ECHO\r\n?hello\r\n', b'*2\r\n$4\r\nECHO\r\n$-1\r\n'):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    resp_parser(bytearray(raw))


class TestStep06(unittest.TestCase):
    """TCP fragmentation, pipelining and the parser's return contract."""

    def test_every_fragmentation_point(self):
        cases = (
            (b'*2\r\n$4\r\nECHO\r\n$5\r\nhello\r\n', [b'ECHO', b'hello']),
            (b'*3\r\n+ECHO\r\n$6\r\nAB\r\nCD\r\n+\r\n', [b'ECHO', b'AB\r\nCD', b'']),
            (b'*1\r\n$0\r\n\r\n', [b'']),
        )
        for raw, expected in cases:
            for end in range(len(raw)):
                with self.subTest(raw=raw, end=end):
                    self.assertIsNone(resp_parser(bytearray(raw[:end])))
            with self.subTest(raw=raw, end=len(raw)):
                self.assertEqual(resp_parser(bytearray(raw)), (expected, len(raw)))

    def test_multiple_commands_in_one_buffer(self):
        first = b'*1\r\n+PING\r\n'
        second = b'*2\r\n$4\r\nECHO\r\n+hello\r\n'
        buffer = bytearray(first + second)
        self.assertEqual(resp_parser(buffer), ([b'PING'], len(first)))
        _, consumed = resp_parser(buffer)
        self.assertEqual(resp_parser(buffer[consumed:]), ([b'ECHO', b'hello'], len(second)))

    def test_complete_command_followed_by_partial_command(self):
        first = b'*1\r\n$4\r\nPING\r\n'
        buffer = bytearray(first + b'*1\r\n+PI')
        self.assertEqual(resp_parser(buffer), ([b'PING'], len(first)))
        self.assertIsNone(resp_parser(buffer[len(first):]))

    def test_buffer_immutability(self):
        for raw in (b'*2\r\n+ECHO\r\n$5\r\nhello\r\n', b'*1\r\n$4\r\nPI'):
            with self.subTest(raw=raw):
                buffer = bytearray(raw)
                resp_parser(buffer)
                self.assertEqual(buffer, bytearray(raw))

    def test_return_types(self):
        raw = bytearray(b'*2\r\n+ECHO\r\n$5\r\nhello\r\n')
        result = resp_parser(raw)
        self.assertIsInstance(result, tuple)
        values, consumed = result
        self.assertIsInstance(values, list)
        self.assertIsInstance(consumed, int)
        for value in values:
            self.assertIsInstance(value, bytes)


if __name__ == '__main__':
    unittest.main()
