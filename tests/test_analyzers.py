"""Дымовые тесты компонентов ЛР №8 после рефакторинга."""

import unittest
from playlistcli import Playlist, create_genre_filter


class TestPlaylist(unittest.TestCase):

    def setUp(self):
        self.tracks = [
            {"genre": "Rock"},
            {"genre": "Pop"}
        ]
        self.playlist = Playlist(self.tracks)

    def test_len(self):
        self.assertEqual(len(self.playlist), 2)

    def test_filter(self):
        self.playlist(create_genre_filter("Rock"))
        self.assertEqual(len(self.playlist), 1)

    def test_history(self):
        self.playlist(create_genre_filter("Rock"))
        self.assertEqual(self.playlist.history(), ["filter_genre"])

    def test_str(self):
        self.assertEqual(str(self.playlist), str(self.tracks))
