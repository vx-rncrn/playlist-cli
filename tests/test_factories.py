"""Дымовые тесты компонентов ЛР №8 после рефакторинга."""

import unittest
from playlistcli import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter,
    create_pipeline
)


class TestFactories(unittest.TestCase):

    def setUp(self):
        self.tracks = [
            {"genre": "Rock", "duration": 180, "bpm": 120},
            {"genre": "Pop", "duration": 220, "bpm": 100}
        ]

    def test_genre(self):
        f = create_genre_filter("Rock")
        self.assertEqual(f(self.tracks), self.tracks[:1])

    def test_duration(self):
        f = create_duration_filter(200)
        self.assertEqual(f(self.tracks), self.tracks[:1])

    def test_bpm(self):
        f = create_bpm_filter(110, 130)
        self.assertEqual(f(self.tracks), self.tracks[:1])

    def test_pipeline(self):
        f = create_pipeline([
            create_genre_filter("Rock"),
            create_duration_filter(200)
        ])
        self.assertEqual(f(self.tracks), self.tracks[:1])
