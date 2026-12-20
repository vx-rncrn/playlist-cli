"""Дымовые тесты компонентов ЛР №8 после рефакторинга."""

import unittest
from playlistcli import log_calls, count_calls, retry


class TestDecorators(unittest.TestCase):

    def test_log(self):
        @log_calls
        def double(x):
            return x * 2

        self.assertEqual(double(5), 10)

    def test_count(self):
        @count_calls
        def func():
            return 1

        func()
        func()
        self.assertEqual(func.call_count, 2)

    def test_retry(self):
        attempts = []

        @retry(3)
        def func():
            attempts.append(1)
            if len(attempts) < 3:
                raise ValueError()
            return "OK"

        self.assertEqual(func(), "OK")
        self.assertEqual(len(attempts), 3)
