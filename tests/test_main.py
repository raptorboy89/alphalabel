import unittest
from unittest.mock import patch, MagicMock
import socket
from alphalabel.main import generate_zpl, send_to_printer

class TestFunctions(unittest.TestCase):

    def test_generate_zpl(self):
        data = "Line 1\nLine 2"
        expected_zpl = "^XA\n^FO50,50^A0N,25,25^FDLine 1^FS\n^FO50,80^A0N,25,25^FDLine 2^FS\n^XZ"
        self.assertEqual(generate_zpl(data), expected_zpl)

    @patch('alphalabel.main.socket.socket')
    def test_send_to_printer(self, mock_socket):
        mock_sock_instance = MagicMock()
        mock_socket.return_value.__enter__.return_value = mock_sock_instance

        send_to_printer("127.0.0.1", 9100, "test_zpl")

        mock_socket.assert_called_with(socket.AF_INET, socket.SOCK_STREAM)
        mock_sock_instance.settimeout.assert_called_with(5)
        mock_sock_instance.connect.assert_called_with(("127.0.0.1", 9100))
        mock_sock_instance.sendall.assert_called_with(b'test_zpl')

if __name__ == '__main__':
    unittest.main()
