"""Дымовые тесты компонентов ЛР №8 после рефакторинга."""

import unittest
from playlistcli import MusicPipeline, create_genre_filter


class TestPipeline(unittest.TestCase):

    def setUp(self):
        self.tracks = [
            {"genre": "Rock"},
            {"genre": "Pop"}
        ]
        self.filters = [create_genre_filter("Rock")]
        self.pipeline = MusicPipeline(self.filters)

    def test_process(self):
        result = self.pipeline.process(self.tracks)
        self.assertEqual(result, self.tracks[:1])

    def test_len(self):
        self.assertEqual(len(self.pipeline), 1)

    def test_iter(self):
        self.assertEqual(list(self.pipeline), self.filters)
